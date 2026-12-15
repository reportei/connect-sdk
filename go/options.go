package connect

import (
	"net/http"
	"time"
)

type config struct {
	apiKey         string
	customerToken  string
	baseURL        string
	locale         string
	idempotencyKey string
	timeout        time.Duration
	maxRetries     int
	httpClient     *http.Client
	headers        http.Header
	responseInto   *Response
	sleep          func(time.Duration)
}

func (c config) clone() config {
	c.headers = c.headers.Clone()
	c.idempotencyKey = ""
	c.responseInto = nil
	return c
}

// Option configures the client (in NewClient or WithOptions) or a single call (as the
// last arguments of any method).
type Option func(*config)

// WithAPIKey sets the merchant's API key.
func WithAPIKey(key string) Option { return func(c *config) { c.apiKey = key } }

// WithCustomerToken sets the x-customer-token sent on the operations scoped to one customer.
func WithCustomerToken(token string) Option { return func(c *config) { c.customerToken = token } }

// WithBaseURL replaces https://connect.reportei.com/api.
func WithBaseURL(url string) Option { return func(c *config) { c.baseURL = url } }

// WithHTTPClient replaces http.DefaultClient.
func WithHTTPClient(client *http.Client) Option { return func(c *config) { c.httpClient = client } }

// WithTimeout limits each attempt. Defaults to 60 seconds; the context limits the whole call.
func WithTimeout(d time.Duration) Option { return func(c *config) { c.timeout = d } }

// WithMaxRetries sets the retries on a network failure, 429, 502, 503 or 504. Defaults to 2.
func WithMaxRetries(n int) Option { return func(c *config) { c.maxRetries = n } }

// WithLocale sends Accept-Language, such as "pt-BR".
func WithLocale(locale string) Option { return func(c *config) { c.locale = locale } }

// WithHeader adds a header.
func WithHeader(key, value string) Option { return func(c *config) { c.headers.Set(key, value) } }

// WithIdempotencyKey sends Idempotency-Key on this call. Operations that accept one get a
// random key otherwise, reused on every retry of the call.
func WithIdempotencyKey(key string) Option { return func(c *config) { c.idempotencyKey = key } }

// WithResponseInto stores the status and headers of the call's response in r.
func WithResponseInto(r *Response) Option { return func(c *config) { c.responseInto = r } }

// Response describes the HTTP answer of a call, through WithResponseInto.
type Response struct {
	StatusCode int
	Header     http.Header
	// IdempotentReplay is true when Connect answered with the stored result of an earlier
	// call with the same Idempotency-Key.
	IdempotentReplay bool
}
