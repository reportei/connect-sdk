package connect

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"regexp"
	"strings"
	"sync"
	"testing"
	"time"
)

type reply struct {
	status  int
	body    any
	headers map[string]string
	drop    bool
}

type sentRequest struct {
	method string
	path   string
	query  map[string][]string
	header http.Header
	body   []byte
}

type fakeAPI struct {
	mu      sync.Mutex
	replies []reply
	sent    []sentRequest
	server  *httptest.Server
}

func newFakeAPI(t *testing.T, replies ...reply) *fakeAPI {
	t.Helper()
	f := &fakeAPI{replies: replies}
	f.server = httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		body, _ := io.ReadAll(r.Body)
		f.mu.Lock()
		f.sent = append(f.sent, sentRequest{method: r.Method, path: r.URL.Path, query: r.URL.Query(), header: r.Header.Clone(), body: body})
		if len(f.replies) == 0 {
			f.mu.Unlock()
			t.Errorf("unexpected request %s %s", r.Method, r.URL)
			w.WriteHeader(500)
			return
		}
		next := f.replies[0]
		f.replies = f.replies[1:]
		f.mu.Unlock()

		if next.drop {
			hj, _ := w.(http.Hijacker)
			conn, _, _ := hj.Hijack()
			conn.Close()
			return
		}
		for k, v := range next.headers {
			w.Header().Set(k, v)
		}
		status := next.status
		if status == 0 {
			status = 200
		}
		if next.body == nil {
			w.WriteHeader(status)
			return
		}
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(status)
		_ = json.NewEncoder(w).Encode(next.body)
	}))
	t.Cleanup(f.server.Close)
	return f
}

func (f *fakeAPI) client(t *testing.T, opts ...Option) *Client {
	t.Helper()
	base := []Option{
		WithAPIKey("sk_test"),
		WithBaseURL(f.server.URL + "/api"),
		func(c *config) { c.sleep = func(time.Duration) {} },
	}
	c, err := NewClient(append(base, opts...)...)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func loadFixture(t *testing.T, name string, v any) {
	t.Helper()
	data, err := os.ReadFile("../fixtures/" + name)
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(data, v); err != nil {
		t.Fatal(err)
	}
}

var ctx = context.Background()

func TestSendsAPIKeyAsBearer(t *testing.T) {
	api := newFakeAPI(t, reply{body: map[string]any{"data": []any{}}})
	if _, err := api.client(t).Customers.ListCustomers(ctx, nil); err != nil {
		t.Fatal(err)
	}
	if got := api.sent[0].header.Get("Authorization"); got != "Bearer sk_test" {
		t.Fatalf("Authorization = %q", got)
	}
	if got := api.sent[0].header.Get("User-Agent"); got != "reportei-connect-go/"+Version {
		t.Fatalf("User-Agent = %q", got)
	}
}

func TestReadsKeyFromEnvironment(t *testing.T) {
	t.Setenv("REPORTEI_CONNECT_API_KEY", "sk_env")
	c, err := NewClient()
	if err != nil || c.config.apiKey != "sk_env" {
		t.Fatalf("got %v, %v", c, err)
	}
	t.Setenv("REPORTEI_CONNECT_API_KEY", "")
	if _, err := NewClient(); err == nil {
		t.Fatal("expected an error without a key")
	}
}

func TestPrintingTheClientHidesCredentials(t *testing.T) {
	c, err := NewClient(WithAPIKey("sk_secret"), WithCustomerToken("ct_secret"))
	if err != nil {
		t.Fatal(err)
	}
	out := fmt.Sprintf("%v %+v %#v %v %+v %#v %+v", c, c, c, *c, *c, *c, c.Customers)
	if strings.Contains(out, "sk_secret") || strings.Contains(out, "ct_secret") {
		t.Fatalf("credentials in %s", out)
	}
}

func TestDoesNotFollowRedirects(t *testing.T) {
	var elsewhere int
	other := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { elsewhere++ }))
	t.Cleanup(other.Close)
	api := newFakeAPI(t, reply{status: 302, headers: map[string]string{"Location": other.URL + "/steal"}})
	_, err := api.client(t, WithCustomerToken("ct_secret")).Customers.ListCustomers(ctx, nil)
	var apiErr *APIError
	if !errors.As(err, &apiErr) || apiErr.StatusCode != 302 || elsewhere != 0 {
		t.Fatalf("err = %v, requests elsewhere = %d", err, elsewhere)
	}
}

func TestCustomerTokenOnlyOnCustomerOperations(t *testing.T) {
	api := newFakeAPI(t, reply{body: map[string]any{"data": []any{}}}, reply{body: map[string]any{"data": []any{}}})
	c := api.client(t).WithCustomerToken("ct_1")
	if _, err := c.Customers.ListCustomers(ctx, nil); err != nil {
		t.Fatal(err)
	}
	if _, err := c.CustomerIntegrations.ListCustomerIntegrations(ctx, nil); err != nil {
		t.Fatal(err)
	}
	if api.sent[0].header.Get("x-customer-token") != "" {
		t.Fatal("customer token sent on a merchant operation")
	}
	if api.sent[1].header.Get("x-customer-token") != "ct_1" {
		t.Fatal("customer token missing")
	}
}

func TestRefusesCustomerOperationWithoutToken(t *testing.T) {
	api := newFakeAPI(t)
	_, err := api.client(t).CustomerIntegrations.ListCustomerIntegrations(ctx, nil)
	if err == nil || !strings.Contains(err.Error(), "WithCustomerToken") {
		t.Fatalf("err = %v", err)
	}
	if len(api.sent) != 0 {
		t.Fatal("the API was called")
	}
}

func TestCustomerTokenPerCall(t *testing.T) {
	api := newFakeAPI(t, reply{body: map[string]any{"data": []any{}}})
	if _, err := api.client(t).CustomerIntegrations.ListCustomerIntegrations(ctx, nil, WithCustomerToken("ct_call")); err != nil {
		t.Fatal(err)
	}
	if api.sent[0].header.Get("x-customer-token") != "ct_call" {
		t.Fatal("per-call token missing")
	}
}

func TestPathQueryAndBody(t *testing.T) {
	api := newFakeAPI(t, reply{body: map[string]any{"data": []any{}}}, reply{status: 200, body: map[string]any{}})
	c := api.client(t)
	if _, err := c.Customers.ListCustomers(ctx, &ListCustomersParams{Page: Ptr(2), PerPage: Ptr(50), Descending: Ptr(true), Name: Ptr("Ana")}); err != nil {
		t.Fatal(err)
	}
	if _, err := c.Customers.UpdateCustomer(ctx, "c-1", &UpdateCustomerParams{Name: "Novo nome"}); err != nil {
		t.Fatal(err)
	}
	q := api.sent[0].query
	if q["page"][0] != "2" || q["descending"][0] != "1" || q["name"][0] != "Ana" || len(api.sent[0].body) != 0 {
		t.Fatalf("first request: %v %q", q, api.sent[0].body)
	}
	if api.sent[1].method != "PUT" || api.sent[1].path != "/api/customers/c-1" {
		t.Fatalf("second request: %s %s", api.sent[1].method, api.sent[1].path)
	}
	var body map[string]any
	_ = json.Unmarshal(api.sent[1].body, &body)
	if body["name"] != "Novo nome" || len(body) != 1 || api.sent[1].header.Get("Content-Type") != "application/json" {
		t.Fatalf("second body: %s", api.sent[1].body)
	}
}

func TestAcceptLanguage(t *testing.T) {
	api := newFakeAPI(t, reply{body: map[string]any{"data": []any{}}}, reply{body: map[string]any{"data": []any{}}})
	c := api.client(t, WithLocale("pt-BR"))
	_, _ = c.Toolkits.ListToolkits(ctx, nil)
	_, _ = c.Toolkits.ListToolkits(ctx, nil, WithLocale("es"))
	if api.sent[0].header.Get("Accept-Language") != "pt-BR" || api.sent[1].header.Get("Accept-Language") != "es" {
		t.Fatal("Accept-Language not sent")
	}
}

var uuidPattern = regexp.MustCompile(`^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$`)

func TestMultipartUpload(t *testing.T) {
	api := newFakeAPI(t, reply{status: 201, body: map[string]any{}})
	_, err := api.client(t).WithCustomerToken("ct").Media.CreateMedia(ctx, &CreateMediaParams{File: File{Name: "a.png", Reader: bytes.NewReader([]byte{1, 2, 3})}})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.HasPrefix(api.sent[0].header.Get("Content-Type"), "multipart/form-data; boundary=") {
		t.Fatalf("Content-Type = %q", api.sent[0].header.Get("Content-Type"))
	}
	if !bytes.Contains(api.sent[0].body, []byte(`name="file"; filename="a.png"`)) {
		t.Fatalf("body = %q", api.sent[0].body)
	}
	if !uuidPattern.MatchString(api.sent[0].header.Get("Idempotency-Key")) {
		t.Fatal("no Idempotency-Key")
	}
}

func TestBinaryUploadPart(t *testing.T) {
	api := newFakeAPI(t, reply{status: 204})
	err := api.client(t).WithCustomerToken("ct").Media.PutMediaUploadPart(ctx, "u-1", 1, bytes.NewReader([]byte{9, 9}))
	if err != nil {
		t.Fatal(err)
	}
	s := api.sent[0]
	if s.path != "/api/media/uploads/u-1/parts/1" || s.header.Get("Content-Type") != "application/octet-stream" || !bytes.Equal(s.body, []byte{9, 9}) {
		t.Fatalf("%s %q %v", s.path, s.header.Get("Content-Type"), s.body)
	}
}

func postParams() *CreatePostParams {
	var p CreatePostParams
	_ = json.Unmarshal([]byte(`{"external_reference":"r-1","format":"feed"}`), &p)
	return &p
}

func TestIdempotencyKeyReusedOnRetries(t *testing.T) {
	api := newFakeAPI(t, reply{status: 503, body: map[string]any{}}, reply{status: 503, body: map[string]any{}}, reply{status: 202, body: map[string]any{"post": map[string]any{}}})
	if _, err := api.client(t).WithCustomerToken("ct").Posts.CreatePost(ctx, postParams()); err != nil {
		t.Fatal(err)
	}
	if len(api.sent) != 3 {
		t.Fatalf("sent %d requests", len(api.sent))
	}
	key := api.sent[0].header.Get("Idempotency-Key")
	if !uuidPattern.MatchString(key) || api.sent[1].header.Get("Idempotency-Key") != key || api.sent[2].header.Get("Idempotency-Key") != key {
		t.Fatal("the key changed between attempts")
	}
}

func TestIdempotencyKeyFromCaller(t *testing.T) {
	api := newFakeAPI(t, reply{status: 202, body: map[string]any{"post": map[string]any{}}})
	_, _ = api.client(t).WithCustomerToken("ct").Posts.CreatePost(ctx, postParams(), WithIdempotencyKey("mine"))
	if api.sent[0].header.Get("Idempotency-Key") != "mine" {
		t.Fatal("the caller's key was not sent")
	}
}

func TestIdempotentReplay(t *testing.T) {
	api := newFakeAPI(t, reply{status: 202, body: map[string]any{"post": map[string]any{}}, headers: map[string]string{"Idempotent-Replay": "true"}})
	var res Response
	if _, err := api.client(t).WithCustomerToken("ct").Posts.CreatePost(ctx, postParams(), WithResponseInto(&res)); err != nil {
		t.Fatal(err)
	}
	if !res.IdempotentReplay || res.StatusCode != 202 {
		t.Fatalf("%+v", res)
	}
}

func TestNoRetryForWriteWithoutIdempotency(t *testing.T) {
	api := newFakeAPI(t, reply{status: 503, body: map[string]any{}})
	_, err := api.client(t).Customers.CreateCustomer(ctx, &CreateCustomerParams{Name: "A"})
	var apiErr *APIError
	if !errors.As(err, &apiErr) || apiErr.StatusCode != 503 || len(api.sent) != 1 {
		t.Fatalf("err = %v, sent %d", err, len(api.sent))
	}
}

func TestNoRetryForWriteOnRouteThatIgnoresTheKey(t *testing.T) {
	api := newFakeAPI(t, reply{status: 503, body: map[string]any{}}, reply{status: 201, body: map[string]any{}})
	_, err := api.client(t).Customers.CreateCustomer(ctx, &CreateCustomerParams{Name: "A"}, WithIdempotencyKey("k-1"))
	var apiErr *APIError
	if !errors.As(err, &apiErr) || apiErr.StatusCode != 503 || len(api.sent) != 1 {
		t.Fatalf("err = %v, sent %d", err, len(api.sent))
	}
}

func TestRetriesGetAfterNetworkFailure(t *testing.T) {
	api := newFakeAPI(t, reply{drop: true}, reply{body: map[string]any{"data": []any{}}})
	if _, err := api.client(t).Customers.ListCustomers(ctx, nil); err != nil {
		t.Fatal(err)
	}
	if len(api.sent) != 2 {
		t.Fatalf("sent %d requests", len(api.sent))
	}
}

func TestGivesUpAfterMaxRetries(t *testing.T) {
	api := newFakeAPI(t, reply{drop: true}, reply{drop: true})
	_, err := api.client(t, WithMaxRetries(1)).Customers.ListCustomers(ctx, nil)
	var connErr *ConnectionError
	if !errors.As(err, &connErr) || len(api.sent) != 2 {
		t.Fatalf("err = %v, sent %d", err, len(api.sent))
	}
}

func TestDoesNotWaitForLongRetryAfter(t *testing.T) {
	api := newFakeAPI(t, reply{status: 429, body: map[string]any{"message": "slow down", "error_code": "too_many_requests"}, headers: map[string]string{"Retry-After": "120"}})
	_, err := api.client(t).Customers.ListCustomers(ctx, nil)
	var apiErr *APIError
	if !errors.As(err, &apiErr) || !apiErr.IsRateLimited() || len(api.sent) != 1 {
		t.Fatalf("err = %v, sent %d", err, len(api.sent))
	}
}

func TestHonoursShortRetryAfter(t *testing.T) {
	api := newFakeAPI(t, reply{status: 429, body: map[string]any{}, headers: map[string]string{"Retry-After": "0"}}, reply{body: map[string]any{"data": []any{}}})
	if _, err := api.client(t).Customers.ListCustomers(ctx, nil); err != nil {
		t.Fatal(err)
	}
	if len(api.sent) != 2 {
		t.Fatalf("sent %d requests", len(api.sent))
	}
}

func TestErrorMapping(t *testing.T) {
	var fixtures struct {
		Errors map[string]struct {
			Status  int               `json:"status"`
			Body    map[string]any    `json:"body"`
			Headers map[string]string `json:"headers"`
		} `json:"errors"`
	}
	loadFixture(t, "responses.json", &fixtures)
	for name, fx := range fixtures.Errors {
		t.Run(name, func(t *testing.T) {
			headers := map[string]string{"Retry-After": "120"}
			api := newFakeAPI(t, reply{status: fx.Status, body: fx.Body, headers: headers})
			_, err := api.client(t).Customers.ListCustomers(ctx, nil)
			var apiErr *APIError
			if !errors.As(err, &apiErr) {
				t.Fatalf("err = %v", err)
			}
			if apiErr.StatusCode != fx.Status || apiErr.ErrorCode != fx.Body["error_code"] || apiErr.Message != fx.Body["message"] {
				t.Fatalf("%+v", apiErr)
			}
			if name == "validation" && apiErr.Errors["name"][0] != "The name field is required." {
				t.Fatalf("errors = %v", apiErr.Errors)
			}
			if name == "rate_limited" && (apiErr.RetryAfter != 42 || apiErr.Window != "minute" || apiErr.Limit != 60) {
				t.Fatalf("%+v", apiErr)
			}
		})
	}
}

func TestPagination(t *testing.T) {
	var fixtures struct {
		Pagination map[string]struct {
			Pages    []any    `json:"pages"`
			Items    []string `json:"items"`
			Requests []string `json:"requests"`
		} `json:"pagination"`
	}
	loadFixture(t, "responses.json", &fixtures)

	collect := func(seq func(func(string, error) bool)) ([]string, error) {
		var ids []string
		var failure error
		seq(func(id string, err error) bool {
			if err != nil {
				failure = err
				return false
			}
			ids = append(ids, id)
			return true
		})
		return ids, failure
	}
	cases := map[string]func(c *Client) ([]string, error){
		"page": func(c *Client) ([]string, error) {
			return collect(func(yield func(string, error) bool) {
				for item, err := range c.Customers.ListCustomersAll(ctx, &ListCustomersParams{PerPage: Ptr(2)}) {
					if !yield(item.UUID, err) {
						return
					}
				}
			})
		},
		"ads_page": func(c *Client) ([]string, error) {
			return collect(func(yield func(string, error) bool) {
				for item, err := range c.WithCustomerToken("ct").Ads.ListAdsCampaignsAll(ctx, &ListAdsCampaignsParams{CustomerIntegration: "ci-1"}) {
					if !yield(deref(item.ID), err) {
						return
					}
				}
			})
		},
		"cursor_paging": func(c *Client) ([]string, error) {
			return collect(func(yield func(string, error) bool) {
				for item, err := range c.WithCustomerToken("ct").Ads.ListAdsCreativeLibraryAll(ctx, &ListAdsCreativeLibraryParams{CustomerIntegration: "ci-1"}) {
					if !yield(deref(item.ID), err) {
						return
					}
				}
			})
		},
		"cursor_next": func(c *Client) ([]string, error) {
			return collect(func(yield func(string, error) bool) {
				for item, err := range c.WithCustomerToken("ct").Posts.ListInstagramAudiosAll(ctx, &ListInstagramAudiosParams{CustomerIntegration: Ptr("ci-1")}) {
					if !yield(item.ID, err) {
						return
					}
				}
			})
		},
	}

	for style, list := range cases {
		t.Run(style, func(t *testing.T) {
			fx := fixtures.Pagination[style]
			replies := make([]reply, len(fx.Pages))
			for i, page := range fx.Pages {
				replies[i] = reply{body: page}
			}
			api := newFakeAPI(t, replies...)
			ids, err := list(api.client(t))
			if err != nil {
				t.Fatal(err)
			}
			if strings.Join(ids, ",") != strings.Join(fx.Items, ",") || len(api.sent) != len(fx.Pages) {
				t.Fatalf("ids %v, sent %d", ids, len(api.sent))
			}
			for i, expected := range fx.Requests {
				key, value, _ := strings.Cut(expected, "=")
				if key == "" {
					if _, ok := api.sent[i].query["after"]; ok {
						t.Fatalf("request %d sent after", i)
					}
				} else if got := api.sent[i].query[key]; len(got) == 0 || got[0] != value {
					t.Fatalf("request %d: %s = %v", i, key, got)
				}
			}
		})
	}
}

func deref[T any](p *T) T {
	var zero T
	if p == nil {
		return zero
	}
	return *p
}

func TestWebhookSignatures(t *testing.T) {
	var fixtures struct {
		Cases []struct {
			Name    string `json:"name"`
			Payload string `json:"payload"`
			Header  string `json:"header"`
			Secret  string `json:"secret"`
			Now     int64  `json:"now"`
			Valid   bool   `json:"valid"`
		} `json:"cases"`
	}
	loadFixture(t, "webhook-signatures.json", &fixtures)
	for _, tc := range fixtures.Cases {
		t.Run(tc.Name, func(t *testing.T) {
			event, err := VerifyWebhook([]byte(tc.Payload), tc.Header, tc.Secret, WithNow(time.Unix(tc.Now, 0)))
			if tc.Valid {
				if err != nil || !strings.HasPrefix(event.ID, "evt_") {
					t.Fatalf("event %v, err %v", event, err)
				}
				return
			}
			var verr *WebhookVerificationError
			if !errors.As(err, &verr) {
				t.Fatalf("err = %v", err)
			}
		})
	}

	valid := fixtures.Cases[0]
	c, _ := NewClient(WithAPIKey("sk_test"))
	event, err := c.Webhooks.Verify([]byte(valid.Payload), valid.Header, valid.Secret, WithNow(time.Unix(valid.Now, 0)))
	if err != nil || event.Type != "post.published" {
		t.Fatalf("client.Webhooks.Verify: %v %v", event, err)
	}
}

func TestNullableFieldOmitsSendsValueOrNull(t *testing.T) {
	cases := []struct {
		name  string
		value *Nullable[string]
		want  string
	}{
		{"omitted", nil, `{}`},
		{"value", Value("Production"), `{"description":"Production"}`},
		{"null", Null[string](), `{"description":null}`},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			api := newFakeAPI(t, reply{status: 200, body: map[string]any{}})
			if _, err := api.client(t).Webhooks.UpdateWebhookEndpoint(ctx, "w-1", &UpdateWebhookEndpointParams{Description: tc.value}); err != nil {
				t.Fatal(err)
			}
			if got := string(api.sent[0].body); got != tc.want {
				t.Fatalf("body = %s, want %s", got, tc.want)
			}
		})
	}

	var decoded struct {
		Description Nullable[string] `json:"description"`
	}
	if err := json.Unmarshal([]byte(`{"description":null}`), &decoded); err != nil {
		t.Fatal(err)
	}
	if _, ok := decoded.Description.Get(); ok {
		t.Fatal("null should read as not set")
	}
}
