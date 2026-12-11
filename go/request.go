package connect

import (
	"bytes"
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math"
	mathrand "math/rand/v2"
	"mime/multipart"
	"net/http"
	"net/url"
	"reflect"
	"strconv"
	"strings"
	"time"
)

// operation is what the generated services pass for each endpoint.
type operation struct {
	method        string
	path          string
	body          string // "json", "multipart", "binary" or ""
	idempotency   string // "required", "optional" or ""
	auth          bool
	customerToken bool
}

// File is the contents of a multipart file field.
type File struct {
	Name   string
	Reader io.Reader
}

const maxRetryAfter = 60 * time.Second

func (c *Client) do(ctx context.Context, op *operation, pathParams map[string]string, params any, data io.Reader, extraQuery url.Values, out any, opts []Option) error {
	cfg := c.config.clone()
	for _, opt := range opts {
		opt(&cfg)
	}
	if op.customerToken && cfg.customerToken == "" {
		return fmt.Errorf("connect: %s %s needs the customer's token: use client.WithCustomerToken(token) or connect.WithCustomerToken in the call", op.method, op.path)
	}

	path, err := buildPath(op.path, pathParams)
	if err != nil {
		return err
	}
	u, err := url.Parse(cfg.baseURL + path)
	if err != nil {
		return err
	}
	query := u.Query()
	if err := encodeQuery(params, query); err != nil {
		return err
	}
	for k, v := range extraQuery {
		query[k] = v
	}
	u.RawQuery = query.Encode()

	var payload []byte
	contentType := ""
	switch op.body {
	case "json":
		if params == nil {
			payload = []byte("{}")
		} else if payload, err = json.Marshal(params); err != nil {
			return err
		}
		if string(payload) == "null" {
			payload = []byte("{}")
		}
		contentType = "application/json"
	case "multipart":
		if payload, contentType, err = encodeMultipart(params); err != nil {
			return err
		}
	case "binary":
		if data == nil {
			return fmt.Errorf("connect: %s %s needs the file contents", op.method, op.path)
		}
		// Read once so every retry can send the same bytes.
		if payload, err = io.ReadAll(data); err != nil {
			return err
		}
		contentType = "application/octet-stream"
	}

	header := cfg.headers.Clone()
	header.Set("Accept", "application/json")
	header.Set("User-Agent", "reportei-connect-go/"+Version)
	if op.auth {
		header.Set("Authorization", "Bearer "+cfg.apiKey)
	}
	if op.customerToken {
		header.Set("x-customer-token", cfg.customerToken)
	}
	if cfg.locale != "" {
		header.Set("Accept-Language", cfg.locale)
	}
	idempotencyKey := cfg.idempotencyKey
	if idempotencyKey == "" && op.idempotency != "" {
		idempotencyKey = newUUID()
	}
	if idempotencyKey != "" {
		header.Set("Idempotency-Key", idempotencyKey)
	}
	if contentType != "" {
		header.Set("Content-Type", contentType)
	}

	retries := 0
	// A key on a route that ignores it would not stop the write from running twice.
	if op.method == http.MethodGet || op.method == http.MethodDelete || (op.idempotency != "" && idempotencyKey != "") {
		retries = cfg.maxRetries
	}
	sleep := cfg.sleep
	if sleep == nil {
		sleep = func(d time.Duration) { sleepContext(ctx, d) }
	}

	for attempt := 0; ; attempt++ {
		res, body, err := c.attempt(ctx, cfg, op.method, u.String(), header, payload)
		if err != nil {
			if ctx.Err() != nil {
				return ctx.Err()
			}
			if attempt < retries {
				sleep(backoff(attempt))
				continue
			}
			return err
		}

		if res.StatusCode >= 200 && res.StatusCode < 300 {
			if cfg.responseInto != nil {
				*cfg.responseInto = Response{StatusCode: res.StatusCode, Header: res.Header, IdempotentReplay: res.Header.Get("Idempotent-Replay") == "true"}
			}
			if out == nil || len(body) == 0 {
				return nil
			}
			if err := json.Unmarshal(body, out); err != nil {
				return fmt.Errorf("connect: decoding the response of %s %s: %w", op.method, op.path, err)
			}
			return nil
		}

		if wait, ok := retryDelay(res, attempt); ok && attempt < retries && retryable(res.StatusCode) {
			sleep(wait)
			continue
		}
		if cfg.responseInto != nil {
			*cfg.responseInto = Response{StatusCode: res.StatusCode, Header: res.Header}
		}
		return newAPIError(res.StatusCode, body, res.Header)
	}
}

func (c *Client) attempt(ctx context.Context, cfg config, method, target string, header http.Header, payload []byte) (*http.Response, []byte, error) {
	attemptCtx, cancel := context.WithTimeout(ctx, cfg.timeout)
	defer cancel()
	var body io.Reader
	if payload != nil {
		body = bytes.NewReader(payload)
	}
	req, err := http.NewRequestWithContext(attemptCtx, method, target, body)
	if err != nil {
		return nil, nil, err
	}
	req.Header = header.Clone()
	res, err := cfg.httpClient.Do(req)
	if err != nil {
		return nil, nil, &ConnectionError{Err: err, Timeout: errors.Is(attemptCtx.Err(), context.DeadlineExceeded) && ctx.Err() == nil}
	}
	defer res.Body.Close()
	data, err := io.ReadAll(res.Body)
	if err != nil {
		return nil, nil, &ConnectionError{Err: err}
	}
	return res, data, nil
}

func retryable(status int) bool {
	return status == 429 || status == 502 || status == 503 || status == 504
}

// retryDelay reads Retry-After; ok is false when it asks for more than a minute, since
// failing is better than hanging.
func retryDelay(res *http.Response, attempt int) (time.Duration, bool) {
	if value := res.Header.Get("Retry-After"); value != "" {
		if seconds, err := strconv.ParseFloat(value, 64); err == nil {
			d := time.Duration(seconds * float64(time.Second))
			return d, d <= maxRetryAfter
		}
		if at, err := http.ParseTime(value); err == nil {
			d := max(time.Until(at), 0)
			return d, d <= maxRetryAfter
		}
	}
	return backoff(attempt), true
}

func backoff(attempt int) time.Duration {
	base := math.Min(500*math.Pow(2, float64(attempt)), 8000)
	return time.Duration(base*(0.75+mathrand.Float64()*0.25)) * time.Millisecond
}

func sleepContext(ctx context.Context, d time.Duration) {
	t := time.NewTimer(d)
	defer t.Stop()
	select {
	case <-ctx.Done():
	case <-t.C:
	}
}

func buildPath(template string, values map[string]string) (string, error) {
	var b strings.Builder
	for {
		start := strings.IndexByte(template, '{')
		if start < 0 {
			b.WriteString(template)
			return b.String(), nil
		}
		end := strings.IndexByte(template[start:], '}') + start
		name := template[start+1 : end]
		value := values[name]
		if value == "" {
			return "", fmt.Errorf("connect: missing path parameter %s", name)
		}
		b.WriteString(template[:start])
		b.WriteString(url.PathEscape(value))
		template = template[end+1:]
	}
}

// encodeQuery writes the fields tagged `query` into q: booleans as 1/0 (what Laravel's
// boolean rule accepts) and slices as key[].
func encodeQuery(params any, q url.Values) error {
	v := reflect.ValueOf(params)
	for v.Kind() == reflect.Pointer || v.Kind() == reflect.Interface {
		if v.IsNil() {
			return nil
		}
		v = v.Elem()
	}
	if v.Kind() != reflect.Struct {
		return nil
	}
	t := v.Type()
	for i := 0; i < t.NumField(); i++ {
		name := t.Field(i).Tag.Get("query")
		if name == "" {
			continue
		}
		f := v.Field(i)
		for f.Kind() == reflect.Pointer || f.Kind() == reflect.Interface {
			if f.IsNil() {
				break
			}
			f = f.Elem()
		}
		if (f.Kind() == reflect.Pointer || f.Kind() == reflect.Interface) && f.IsNil() {
			continue
		}
		switch f.Kind() {
		case reflect.Slice:
			if f.IsNil() {
				continue
			}
			for j := 0; j < f.Len(); j++ {
				q.Add(name+"[]", scalar(f.Index(j).Interface()))
			}
		case reflect.Bool:
			if f.Bool() {
				q.Set(name, "1")
			} else {
				q.Set(name, "0")
			}
		case reflect.Map, reflect.Struct:
			data, err := json.Marshal(f.Interface())
			if err != nil {
				return err
			}
			q.Set(name, string(data))
		default:
			if f.IsZero() && t.Field(i).Type.Kind() != reflect.Pointer {
				continue
			}
			q.Set(name, fmt.Sprint(f.Interface()))
		}
	}
	return nil
}

func encodeMultipart(params any) ([]byte, string, error) {
	var buf bytes.Buffer
	w := multipart.NewWriter(&buf)
	v := reflect.ValueOf(params)
	for v.Kind() == reflect.Pointer {
		if v.IsNil() {
			return nil, "", errors.New("connect: missing params for a file upload")
		}
		v = v.Elem()
	}
	t := v.Type()
	for i := 0; i < t.NumField(); i++ {
		name := t.Field(i).Tag.Get("form")
		if name == "" {
			continue
		}
		f := v.Field(i)
		if file, ok := f.Interface().(File); ok {
			if file.Reader == nil {
				continue
			}
			filename := file.Name
			if filename == "" {
				filename = name
			}
			part, err := w.CreateFormFile(name, filename)
			if err != nil {
				return nil, "", err
			}
			if _, err := io.Copy(part, file.Reader); err != nil {
				return nil, "", err
			}
			continue
		}
		if f.Kind() == reflect.Pointer && f.IsNil() {
			continue
		}
		if err := w.WriteField(name, scalar(reflect.Indirect(f).Interface())); err != nil {
			return nil, "", err
		}
	}
	if err := w.Close(); err != nil {
		return nil, "", err
	}
	return buf.Bytes(), w.FormDataContentType(), nil
}

// scalar encodes a form or query value; booleans go as 1/0, since Laravel's boolean rule
// refuses "true" and "false" outside JSON.
func scalar(v any) string {
	if b, ok := v.(bool); ok {
		if b {
			return "1"
		}
		return "0"
	}
	return fmt.Sprint(v)
}

func newUUID() string {
	var b [16]byte
	_, _ = rand.Read(b[:])
	b[6] = (b[6] & 0x0f) | 0x40
	b[8] = (b[8] & 0x3f) | 0x80
	return fmt.Sprintf("%x-%x-%x-%x-%x", b[0:4], b[4:6], b[6:8], b[8:10], b[10:16])
}
