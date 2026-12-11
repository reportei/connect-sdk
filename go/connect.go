// Package connect is the official Go client for the Reportei Connect API.
//
//	client, err := connect.NewClient() // reads REPORTEI_CONNECT_API_KEY
//	customers, err := client.Customers.ListCustomers(ctx, &connect.ListCustomersParams{PerPage: connect.Ptr(50)})
package connect

import (
	"errors"
	"net/http"
	"os"
	"strings"
	"time"
)

// Version of this SDK, sent in the User-Agent.
const Version = "0.1.0"

// DefaultBaseURL is where the API lives.
const DefaultBaseURL = "https://connect.reportei.com/api"

// Client calls the Connect API. Create it with NewClient; it is safe for concurrent use.
type Client struct {
	resources
	config config
}

// NewClient builds a client. Without WithAPIKey, the key comes from REPORTEI_CONNECT_API_KEY.
func NewClient(opts ...Option) (*Client, error) {
	cfg := config{
		apiKey:     os.Getenv("REPORTEI_CONNECT_API_KEY"),
		baseURL:    os.Getenv("REPORTEI_CONNECT_BASE_URL"),
		timeout:    60 * time.Second,
		maxRetries: 2,
		headers:    http.Header{},
	}
	for _, opt := range opts {
		opt(&cfg)
	}
	if cfg.apiKey == "" {
		return nil, errors.New("connect: missing API key: use connect.WithAPIKey or set REPORTEI_CONNECT_API_KEY")
	}
	if cfg.baseURL == "" {
		cfg.baseURL = DefaultBaseURL
	}
	cfg.baseURL = strings.TrimRight(cfg.baseURL, "/")
	if cfg.httpClient == nil {
		cfg.httpClient = http.DefaultClient
	}
	return newClient(cfg), nil
}

func newClient(cfg config) *Client {
	c := &Client{config: cfg}
	c.resources = newResources(c)
	return c
}

// WithCustomerToken returns a copy of the client that sends x-customer-token on the
// operations scoped to one customer.
func (c *Client) WithCustomerToken(token string) *Client {
	return c.WithOptions(WithCustomerToken(token))
}

// WithOptions returns a copy of the client with more options applied.
func (c *Client) WithOptions(opts ...Option) *Client {
	cfg := c.config.clone()
	for _, opt := range opts {
		opt(&cfg)
	}
	return newClient(cfg)
}

// Ptr returns a pointer to v, for the optional fields of params.
func Ptr[T any](v T) *T { return &v }
