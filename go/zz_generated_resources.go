// Generated from spec/openapi.json by codegen. Do not edit.

package connect

import (
	"context"
	"io"
	"iter"
	"strconv"
)

var (
	_ io.Reader
	_ iter.Seq2[int, error]
	_ = strconv.Itoa
)

// resources holds one service per tag of the API reference.
type resources struct {
	// The account that integrates
	Merchant *MerchantService
	// Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to…
	MerchantCredentials *MerchantCredentialsService
	// The merchant's customers
	Customers *CustomersService
	// A customer's connections to the platforms
	CustomerIntegrations *CustomerIntegrationsService
	// Reading a connection's metrics
	Metrics *MetricsService
	// Ad management in your customers' ad accounts.
	Ads *AdsService
	// Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok.
	Posts *PostsService
	// Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish…
	Media *MediaService
	// Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`.
	Webhooks *WebhooksService
	// Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode ha…
	Toolkits *ToolkitsService
}

func newResources(c *Client) resources {
	return resources{
		Merchant:             &MerchantService{client: c},
		MerchantCredentials:  &MerchantCredentialsService{client: c},
		Customers:            &CustomersService{client: c},
		CustomerIntegrations: &CustomerIntegrationsService{client: c},
		Metrics:              &MetricsService{client: c},
		Ads:                  &AdsService{client: c},
		Posts:                &PostsService{client: c},
		Media:                &MediaService{client: c},
		Webhooks:             &WebhooksService{client: c},
		Toolkits:             &ToolkitsService{client: c},
	}
}

// MerchantService groups the operations of the Merchant tag.
type MerchantService struct {
	client *Client
}

// GetMerchantSettings: The account, its limits and the enabled platforms
//
// The smoke test of a new integration: 200 here means the key is valid, the account is active and the API is responding.
//
// GET /merchants/settings
func (s *MerchantService) GetMerchantSettings(ctx context.Context, opts ...Option) (*GetMerchantSettingsResponse, error) {
	var out GetMerchantSettingsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/settings", body: "", idempotency: "", auth: true, customerToken: false}, nil, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetMerchantStats: Account totals
//
// How many customers, connections (and how many of them expired), posts, ads and tool executions your account has in Connect, counted at request time. There is no period: these are all-time totals.
//
// GET /merchants/stats
func (s *MerchantService) GetMerchantStats(ctx context.Context, opts ...Option) (*GetMerchantStatsResponse, error) {
	var out GetMerchantStatsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/stats", body: "", idempotency: "", auth: true, customerToken: false}, nil, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListIntegrations: The Connect platform catalog
//
// Everything Connect can collect, enabled for this account or not. What the merchant's plan enables is in `available_integrations` of `/merchants/settings`, and that subset is what they can offer their customers.
//
// GET /integrations
func (s *MerchantService) ListIntegrations(ctx context.Context, opts ...Option) (*ListIntegrationsResponse, error) {
	var out ListIntegrationsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/integrations", body: "", idempotency: "", auth: true, customerToken: false}, nil, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// MerchantCredentialsService groups the operations of the Merchant credentials tag.
type MerchantCredentialsService struct {
	client *Client
}

// GetMerchantCredential: Shows the credential of an integration or toolkit
//
// The app registered for this integration or toolkit, without the `client_secret`. Includes the `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active connections it has issued.
//
// GET /merchants/credentials/{integration_slug}
func (s *MerchantCredentialsService) GetMerchantCredential(ctx context.Context, integrationSlug string, opts ...Option) (*GetMerchantCredentialResponse, error) {
	var out GetMerchantCredentialResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/credentials/{integration_slug}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"integration_slug": integrationSlug}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreateMerchantCredential: Registers your app for a native integration or an OAuth toolkit
//
// From here on, every new connection your customers make in this integration goes through your app: the consent screen shows your brand and API usage counts against your quota. Existing connections stay on the Reportei app until they are redone. Before registering, add the `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business login settings"). Your app must already be approved by the provider for the permissions the integration asks for, or send your own list…
//
// POST /merchants/credentials/{integration_slug}
func (s *MerchantCredentialsService) CreateMerchantCredential(ctx context.Context, integrationSlug string, params any, opts ...Option) (*CreateMerchantCredentialResponse, error) {
	var out CreateMerchantCredentialResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/merchants/credentials/{integration_slug}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"integration_slug": integrationSlug}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ReplaceMerchantCredential: Replaces the credential of an integration or toolkit
//
// Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the `client_id` means changing apps**, so every active connection issued by the previous app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces the API key; there is no connection to invalidate.
//
// PUT /merchants/credentials/{integration_slug}
func (s *MerchantCredentialsService) ReplaceMerchantCredential(ctx context.Context, integrationSlug string, params any, opts ...Option) (*ReplaceMerchantCredentialResponse, error) {
	var out ReplaceMerchantCredentialResponse
	if err := s.client.do(ctx, &operation{method: "PUT", path: "/merchants/credentials/{integration_slug}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"integration_slug": integrationSlug}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteMerchantCredential: Removes the credential of an integration or toolkit
//
// For a native integration, new connections go back to using the Reportei app. A toolkit has no Reportei app: a toolkit that only connects via OAuth stops connecting until you register another app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by key. Every active connection issued by your app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`, removes the API key, and LLM gate…
//
// DELETE /merchants/credentials/{integration_slug}
func (s *MerchantCredentialsService) DeleteMerchantCredential(ctx context.Context, integrationSlug string, opts ...Option) (*DeleteMerchantCredentialResponse, error) {
	var out DeleteMerchantCredentialResponse
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/merchants/credentials/{integration_slug}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"integration_slug": integrationSlug}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CustomersService groups the operations of the Customers tag.
type CustomersService struct {
	client *Client
}

// ListCustomers: Lists the merchant's customers
//
// Always restricted to the authenticated account's customers.
//
// GET /customers
func (s *CustomersService) ListCustomers(ctx context.Context, params *ListCustomersParams, opts ...Option) (*ListCustomersResponse, error) {
	var out ListCustomersResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customers", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListCustomersAll iterates over every item of ListCustomers, fetching the next page as the loop advances.
func (s *CustomersService) ListCustomersAll(ctx context.Context, params *ListCustomersParams, opts ...Option) iter.Seq2[Customer, error] {
	return paginate[Customer](ctx, s.client, &operation{method: "GET", path: "/customers", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// CreateCustomer: Creates a customer
//
// **The response carries `api_token`, and this is the only time it appears.** It is the value of that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to recover it. Persist it alongside the customer record, in the same transaction in which you create it.
//
// POST /customers
func (s *CustomersService) CreateCustomer(ctx context.Context, params *CreateCustomerParams, opts ...Option) (*CreateCustomerResponse, error) {
	var out CreateCustomerResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customers", body: "json", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetCustomerSettings: The token's customer, with their connections
//
// Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover what the customer connected and the `uuid` of each connection, which is what the metrics endpoints ask for.
//
// GET /customers/settings
func (s *CustomersService) GetCustomerSettings(ctx context.Context, opts ...Option) (*GetCustomerSettingsResponse, error) {
	var out GetCustomerSettingsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customers/settings", body: "", idempotency: "", auth: true, customerToken: true}, nil, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetCustomer: A customer
//
// The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all of them at once.
//
// GET /customers/{uuid}
func (s *CustomersService) GetCustomer(ctx context.Context, uuid string, opts ...Option) (*GetCustomerResponse, error) {
	var out GetCustomerResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customers/{uuid}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateCustomer: Renames a customer
//
// `name` is required on `PATCH` too: there is no partial update.
//
// PUT /customers/{uuid}
func (s *CustomersService) UpdateCustomer(ctx context.Context, uuid string, params *UpdateCustomerParams, opts ...Option) (*UpdateCustomerResponse, error) {
	var out UpdateCustomerResponse
	if err := s.client.do(ctx, &operation{method: "PUT", path: "/customers/{uuid}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// PatchCustomer: Renames a customer
//
// Identical to `PUT` on this same route: the application registers both verbs on the same handler.
//
// PATCH /customers/{uuid}
func (s *CustomersService) PatchCustomer(ctx context.Context, uuid string, params *PatchCustomerParams, opts ...Option) (*PatchCustomerResponse, error) {
	var out PatchCustomerResponse
	if err := s.client.do(ctx, &operation{method: "PATCH", path: "/customers/{uuid}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteCustomer: Removes a customer and their connections
//
// Irreversible, and cascades to the connections. That customer's token stops working. A customer with posts, media or ads is not removed.
//
// DELETE /customers/{uuid}
func (s *CustomersService) DeleteCustomer(ctx context.Context, uuid string, opts ...Option) (*SuccessMessage, error) {
	var out SuccessMessage
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/customers/{uuid}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateCustomerPaymentStatus: Marks the customer as paying, or unmarks them
//
// **Legacy:** only for merchants still billed per paying customer. For every other merchant the customer is created as paying.
//
// POST /customers/{uuid}/update-payment-status
//
// @deprecated
func (s *CustomersService) UpdateCustomerPaymentStatus(ctx context.Context, uuid string, params *UpdateCustomerPaymentStatusParams, opts ...Option) (*SuccessMessage, error) {
	var out SuccessMessage
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customers/{uuid}/update-payment-status", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListCustomersWithIntegrations: Lists your customers with each one's connections
//
// The same list as `GET /customers`, with connections embedded: each customer's `integrations` and the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per customer when you just want an overview.
//
// GET /customers/integrations
func (s *CustomersService) ListCustomersWithIntegrations(ctx context.Context, params *ListCustomersWithIntegrationsParams, opts ...Option) (*ListCustomersWithIntegrationsResponse, error) {
	var out ListCustomersWithIntegrationsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customers/integrations", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CustomerIntegrationsService groups the operations of the Customer Integrations tag.
type CustomerIntegrationsService struct {
	client *Client
}

// CreateIntegrationSession: Opens the screen where the customer authorizes their accounts
//
// Returns `session_link`. Send the customer to that URL: that's where they log in to the platform and choose the accounts, without you implementing OAuth.
//
// POST /customer-integrations/session
func (s *CustomerIntegrationsService) CreateIntegrationSession(ctx context.Context, params *CreateIntegrationSessionParams, opts ...Option) (*CreateIntegrationSessionResponse, error) {
	var out CreateIntegrationSessionResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customer-integrations/session", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListIntegrationSessionAccounts: Lists the accounts the customer just authorized
//
// For a session created with `skip_session_screen: true`, after the customer returns to your `redirect_url`. Lists every account the customer's login reaches on that platform, and only the ones of the authorization this session started. Show them in your own picker and send the chosen ones to `POST` on this same path.
//
// GET /customer-integrations/session/{uuid}/accounts
func (s *CustomerIntegrationsService) ListIntegrationSessionAccounts(ctx context.Context, uuid string, opts ...Option) (*IntegrationSessionAccounts, error) {
	var out IntegrationSessionAccounts
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customer-integrations/session/{uuid}/accounts", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ConnectIntegrationSessionAccounts: Connects the accounts chosen from the authorization
//
// Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session. Each id must be one that `GET` on this same path listed: an account outside the authorization is refused.
//
// POST /customer-integrations/session/{uuid}/accounts
func (s *CustomerIntegrationsService) ConnectIntegrationSessionAccounts(ctx context.Context, uuid string, params *ConnectIntegrationSessionAccountsParams, opts ...Option) (*ConnectIntegrationSessionAccountsResponse, error) {
	var out ConnectIntegrationSessionAccountsResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customer-integrations/session/{uuid}/accounts", body: "json", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListCustomerIntegrations: Lists the customer's connections
//
// The connections of the `x-customer-token`'s customer, and the only way to discover each one's `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer returns from the authorization session.
//
// GET /customer-integrations
func (s *CustomerIntegrationsService) ListCustomerIntegrations(ctx context.Context, params *ListCustomerIntegrationsParams, opts ...Option) (*ListCustomerIntegrationsResponse, error) {
	var out ListCustomerIntegrationsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customer-integrations", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListCustomerIntegrationsAll iterates over every item of ListCustomerIntegrations, fetching the next page as the loop advances.
func (s *CustomerIntegrationsService) ListCustomerIntegrationsAll(ctx context.Context, params *ListCustomerIntegrationsParams, opts ...Option) iter.Seq2[CustomerIntegration, error] {
	return paginate[CustomerIntegration](ctx, s.client, &operation{method: "GET", path: "/customer-integrations", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "page"}, opts)
}

// GetCustomerIntegration: A customer connection
//
// The connection must belong to the `x-customer-token`'s customer.
//
// GET /customer-integrations/{uuid}
func (s *CustomerIntegrationsService) GetCustomerIntegration(ctx context.Context, uuid string, opts ...Option) (*GetCustomerIntegrationResponse, error) {
	var out GetCustomerIntegrationResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customer-integrations/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteCustomerIntegration: Removes a customer connection
//
// **This endpoint authenticates differently from all the others.** It doesn't use `Authorization: Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id` in the query string. It's the endpoint the authorization screen itself calls, and the connection must belong to that session's customer.
//
// DELETE /customer-integrations/{uuid}
func (s *CustomerIntegrationsService) DeleteCustomerIntegration(ctx context.Context, uuid string, params *DeleteCustomerIntegrationParams, opts ...Option) (*SuccessMessage, error) {
	var out SuccessMessage
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/customer-integrations/{uuid}", body: "", idempotency: "", auth: false, customerToken: false}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// RemoveCustomerIntegration: Removes a customer connection from your server
//
// Removes the connection for good, with the merchant key and the customer token, without an integration session. The connection must belong to the `x-customer-token`'s customer. Revoking or removing a connection doesn't take it off billing automatically: the period it was used is charged, and the lower price applies from the next renewal.
//
// DELETE /customers/integrations/{uuid}
func (s *CustomerIntegrationsService) RemoveCustomerIntegration(ctx context.Context, uuid string, opts ...Option) (*SuccessMessage, error) {
	var out SuccessMessage
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/customers/integrations/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateCustomerIntegrationStatus: Changes a connection's status
//
// Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you already know, for example, that your customer revoked access on the network side, or to pause a connection you don't want to use for now.
//
// POST /customer-integrations/{uuid}/update-status
func (s *CustomerIntegrationsService) UpdateCustomerIntegrationStatus(ctx context.Context, uuid string, params *UpdateCustomerIntegrationStatusParams, opts ...Option) (*UpdateCustomerIntegrationStatusResponse, error) {
	var out UpdateCustomerIntegrationStatusResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customer-integrations/{uuid}/update-status", body: "json", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreateSharedIntegrationSession: Creates a shared integration session
//
// Variant of `POST /customer-integrations/session` for when **the same source account** will be linked to several of your customers at once. Instead of one session per customer, you list the customer + source id pairs and get a single link.
//
// POST /customer-integrations/session-shared
func (s *CustomerIntegrationsService) CreateSharedIntegrationSession(ctx context.Context, params *CreateSharedIntegrationSessionParams, opts ...Option) (*CreateSharedIntegrationSessionResponse, error) {
	var out CreateSharedIntegrationSessionResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customer-integrations/session-shared", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// MetricsService groups the operations of the Metrics tag.
type MetricsService struct {
	client *Client
}

// ListMetricDefinitions: The metrics a platform offers
//
// A platform's catalog: every available `reference_key`, with its default `component`, `metrics`, and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items: start with `recommended=true`, which returns only the main ones, in the order of Reportei's default report for that platform. To request a different value or breakdown, swap `metrics`/`dimensions` for keys from `meta.setup`.
//
// GET /metrics/{integration_slug}
func (s *MetricsService) ListMetricDefinitions(ctx context.Context, integrationSlug string, params *ListMetricDefinitionsParams, opts ...Option) (*ListMetricDefinitionsResponse, error) {
	var out ListMetricDefinitionsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/metrics/{integration_slug}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"integration_slug": integrationSlug}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetMetrics: Reads metrics from a connection
//
// Synchronous. For long periods or many metrics, prefer the async version: here the request stays open while collection happens.
//
// POST /metrics/get-data
func (s *MetricsService) GetMetrics(ctx context.Context, params *GetMetricsParams, opts ...Option) (*GetMetricsResponse, error) {
	var out GetMetricsResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/metrics/get-data", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetMetricsAsync: Requests metrics and receives them by webhook
//
// Responds immediately with a `request_id` and delivers the metrics later, as a webhook event. This is the recommended path for long periods.
//
// POST /metrics/get-data-async
func (s *MetricsService) GetMetricsAsync(ctx context.Context, params *GetMetricsAsyncParams, opts ...Option) (*GetMetricsAsyncResponse, error) {
	var out GetMetricsAsyncResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/metrics/get-data-async", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// AdsService groups the operations of the Ads tag.
type AdsService struct {
	client *Client
}

// ListMerchantAdsCampaigns: Lists the campaigns of all your customers
//
// Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`, across all your customers and with just the API key, no `x-customer-token`.
//
// GET /merchants/ads/campaigns
func (s *AdsService) ListMerchantAdsCampaigns(ctx context.Context, params *ListMerchantAdsCampaignsParams, opts ...Option) (*ListMerchantAdsCampaignsResponse, error) {
	var out ListMerchantAdsCampaignsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/ads/campaigns", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantAdsCampaignsAll iterates over every item of ListMerchantAdsCampaigns, fetching the next page as the loop advances.
func (s *AdsService) ListMerchantAdsCampaignsAll(ctx context.Context, params *ListMerchantAdsCampaignsParams, opts ...Option) iter.Seq2[AdsCampaign, error] {
	return paginate[AdsCampaign](ctx, s.client, &operation{method: "GET", path: "/merchants/ads/campaigns", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// ListMerchantAdsAdsets: Lists the ad sets of all your customers
//
// Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across all your customers and with just the API key, no `x-customer-token`.
//
// GET /merchants/ads/adsets
func (s *AdsService) ListMerchantAdsAdsets(ctx context.Context, params *ListMerchantAdsAdsetsParams, opts ...Option) (*ListMerchantAdsAdsetsResponse, error) {
	var out ListMerchantAdsAdsetsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/ads/adsets", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantAdsAdsetsAll iterates over every item of ListMerchantAdsAdsets, fetching the next page as the loop advances.
func (s *AdsService) ListMerchantAdsAdsetsAll(ctx context.Context, params *ListMerchantAdsAdsetsParams, opts ...Option) iter.Seq2[AdsAdset, error] {
	return paginate[AdsAdset](ctx, s.client, &operation{method: "GET", path: "/merchants/ads/adsets", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// ListMerchantAds: Lists the ads of all your customers
//
// Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your customers and with just the API key, no `x-customer-token`.
//
// GET /merchants/ads
func (s *AdsService) ListMerchantAds(ctx context.Context, params *ListMerchantAdsParams, opts ...Option) (*ListMerchantAdsResponse, error) {
	var out ListMerchantAdsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/ads", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantAdsAll iterates over every item of ListMerchantAds, fetching the next page as the loop advances.
func (s *AdsService) ListMerchantAdsAll(ctx context.Context, params *ListMerchantAdsParams, opts ...Option) iter.Seq2[AdsAd, error] {
	return paginate[AdsAd](ctx, s.client, &operation{method: "GET", path: "/merchants/ads", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// GetAdsOptions: The vocabulary of an ads integration
//
// What the integration accepts, level by level: the values of the common fields and the block only it knows. Does not depend on a connection.
//
// GET /ads/options
func (s *AdsService) GetAdsOptions(ctx context.Context, params *GetAdsOptionsParams, opts ...Option) (*AdsOptions, error) {
	var out AdsOptions
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/options", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsCampaigns: Lists campaigns
//
// Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.
//
// GET /ads/campaigns
func (s *AdsService) ListAdsCampaigns(ctx context.Context, params *ListAdsCampaignsParams, opts ...Option) (*ListAdsCampaignsResponse, error) {
	var out ListAdsCampaignsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/campaigns", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsCampaignsAll iterates over every item of ListAdsCampaigns, fetching the next page as the loop advances.
func (s *AdsService) ListAdsCampaignsAll(ctx context.Context, params *ListAdsCampaignsParams, opts ...Option) iter.Seq2[AdsCampaign, error] {
	return paginate[AdsCampaign](ctx, s.client, &operation{method: "GET", path: "/ads/campaigns", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "page"}, opts)
}

// CreateAdsCampaign: Creates a campaign
//
// Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO); without it, on each ad set (ABO).
//
// POST /ads/campaigns
func (s *AdsService) CreateAdsCampaign(ctx context.Context, params *CreateAdsCampaignParams, opts ...Option) (*CreateAdsCampaignResponse, error) {
	var out CreateAdsCampaignResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/campaigns", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetAdsCampaign: A campaign
//
// From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.
//
// GET /ads/campaigns/{id}
func (s *AdsService) GetAdsCampaign(ctx context.Context, id string, params *GetAdsCampaignParams, opts ...Option) (*GetAdsCampaignResponse, error) {
	var out GetAdsCampaignResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/campaigns/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateAdsCampaign: Updates a campaign
//
// Works for any campaign in the account. One created outside Connect enters the database on this write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.
//
// PATCH /ads/campaigns/{id}
func (s *AdsService) UpdateAdsCampaign(ctx context.Context, id string, params *UpdateAdsCampaignParams, opts ...Option) (*UpdateAdsCampaignResponse, error) {
	var out UpdateAdsCampaignResponse
	if err := s.client.do(ctx, &operation{method: "PATCH", path: "/ads/campaigns/{id}", body: "json", idempotency: "optional", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteAdsCampaign: Deletes a campaign
//
// Takes its ad sets and ads with it, in the integration and in the Connect database.
//
// DELETE /ads/campaigns/{id}
func (s *AdsService) DeleteAdsCampaign(ctx context.Context, id string, params *DeleteAdsCampaignParams, opts ...Option) (*AdsDeleted, error) {
	var out AdsDeleted
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/ads/campaigns/{id}", body: "", idempotency: "optional", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DuplicateCampaign: Duplicates a campaign
//
// Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status: active` activates it once it exists.
//
// POST /ads/campaigns/{id}/duplicate
func (s *AdsService) DuplicateCampaign(ctx context.Context, id string, params *DuplicateCampaignParams, opts ...Option) (*DuplicateCampaignResponse, error) {
	var out DuplicateCampaignResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/campaigns/{id}/duplicate", body: "json", idempotency: "required", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DuplicateAdset: Duplicates an ad set
//
// Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own campaign, without it). Audience, placements, optimization and promoted object come from the source; name, budget and schedule can change. It is created paused; `status: active` activates it once it exists.
//
// POST /ads/adsets/{id}/duplicate
func (s *AdsService) DuplicateAdset(ctx context.Context, id string, params *DuplicateAdsetParams, opts ...Option) (*DuplicateAdsetResponse, error) {
	var out DuplicateAdsetResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/adsets/{id}/duplicate", body: "json", idempotency: "required", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsAdsets: Lists ad sets
//
// Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.
//
// GET /ads/adsets
func (s *AdsService) ListAdsAdsets(ctx context.Context, params *ListAdsAdsetsParams, opts ...Option) (*ListAdsAdsetsResponse, error) {
	var out ListAdsAdsetsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/adsets", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsAdsetsAll iterates over every item of ListAdsAdsets, fetching the next page as the loop advances.
func (s *AdsService) ListAdsAdsetsAll(ctx context.Context, params *ListAdsAdsetsParams, opts ...Option) iter.Seq2[AdsAdset, error] {
	return paginate[AdsAdset](ctx, s.client, &operation{method: "GET", path: "/ads/adsets", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "page"}, opts)
}

// CreateAdsAdset: Creates an ad set
//
// In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.
//
// POST /ads/adsets
func (s *AdsService) CreateAdsAdset(ctx context.Context, params *CreateAdsAdsetParams, opts ...Option) (*CreateAdsAdsetResponse, error) {
	var out CreateAdsAdsetResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/adsets", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetAdsAdset: An ad set
//
// From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.
//
// GET /ads/adsets/{id}
func (s *AdsService) GetAdsAdset(ctx context.Context, id string, params *GetAdsAdsetParams, opts ...Option) (*GetAdsAdsetResponse, error) {
	var out GetAdsAdsetResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/adsets/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateAdsAdset: Updates an ad set
//
// Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.
//
// PATCH /ads/adsets/{id}
func (s *AdsService) UpdateAdsAdset(ctx context.Context, id string, params *UpdateAdsAdsetParams, opts ...Option) (*UpdateAdsAdsetResponse, error) {
	var out UpdateAdsAdsetResponse
	if err := s.client.do(ctx, &operation{method: "PATCH", path: "/ads/adsets/{id}", body: "json", idempotency: "optional", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteAdsAdset: Deletes an ad set
//
// Takes its ads with it.
//
// DELETE /ads/adsets/{id}
func (s *AdsService) DeleteAdsAdset(ctx context.Context, id string, params *DeleteAdsAdsetParams, opts ...Option) (*AdsDeleted, error) {
	var out AdsDeleted
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/ads/adsets/{id}", body: "", idempotency: "optional", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAds: Lists ads
//
// Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.
//
// GET /ads
func (s *AdsService) ListAds(ctx context.Context, params *ListAdsParams, opts ...Option) (*ListAdsResponse, error) {
	var out ListAdsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsAll iterates over every item of ListAds, fetching the next page as the loop advances.
func (s *AdsService) ListAdsAll(ctx context.Context, params *ListAdsParams, opts ...Option) iter.Seq2[AdsAd, error] {
	return paginate[AdsAd](ctx, s.client, &operation{method: "GET", path: "/ads", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "page"}, opts)
}

// CreateAds: Creates an ad and the tree above it
//
// A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.
//
// POST /ads
func (s *AdsService) CreateAds(ctx context.Context, params *CreateAdsParams, opts ...Option) (*CreateAdsResponse, error) {
	var out CreateAdsResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// BoostAdsPost: Boosts a post
//
// The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from the post.
//
// POST /ads/boost
func (s *AdsService) BoostAdsPost(ctx context.Context, params *BoostAdsPostParams, opts ...Option) (*BoostAdsPostResponse, error) {
	var out BoostAdsPostResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/boost", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ValidateAds: Validates the tree without creating anything
//
// The same body as `POST /ads`. The integration validates each level; those that depend on a parent that doesn't exist yet come back `skipped`. Does not record an operation and does not need an `Idempotency-Key`.
//
// POST /ads/validate
func (s *AdsService) ValidateAds(ctx context.Context, params *ValidateAdsParams, opts ...Option) (*AdsValidation, error) {
	var out AdsValidation
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/validate", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetAd: An ad
//
// From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.
//
// GET /ads/{id}
func (s *AdsService) GetAd(ctx context.Context, id string, params *GetAdParams, opts ...Option) (*GetAdResponse, error) {
	var out GetAdResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateAd: Updates an ad
//
// Name, status, and texts. A boosted ad cannot swap its creative (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story version (`asset_feed_creative_not_replaceable`).
//
// PATCH /ads/{id}
func (s *AdsService) UpdateAd(ctx context.Context, id string, params *UpdateAdParams, opts ...Option) (*UpdateAdResponse, error) {
	var out UpdateAdResponse
	if err := s.client.do(ctx, &operation{method: "PATCH", path: "/ads/{id}", body: "json", idempotency: "optional", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteAd: Deletes an ad
//
// The ad set and campaign remain.
//
// DELETE /ads/{id}
func (s *AdsService) DeleteAd(ctx context.Context, id string, params *DeleteAdParams, opts ...Option) (*AdsDeleted, error) {
	var out AdsDeleted
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/ads/{id}", body: "", idempotency: "optional", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DuplicateAd: Duplicates an ad
//
// The copy is always created paused, in the same ad set.
//
// POST /ads/{id}/duplicate
func (s *AdsService) DuplicateAd(ctx context.Context, id string, params *DuplicateAdParams, opts ...Option) (*DuplicateAdResponse, error) {
	var out DuplicateAdResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/{id}/duplicate", body: "json", idempotency: "required", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsPages: The pages the connection manages
//
// Each page includes the Instagram account linked to it, which is what an ad needs to publish through both.
//
// GET /ads/facebook_ads/pages
func (s *AdsService) ListAdsPages(ctx context.Context, params *ListAdsPagesParams, opts ...Option) (*ListAdsPagesResponse, error) {
	var out ListAdsPagesResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/pages", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsInstagramAccounts: The ad account's Instagram accounts
//
// The accounts this ad account can use to publish.
//
// GET /ads/facebook_ads/instagram-accounts
func (s *AdsService) ListAdsInstagramAccounts(ctx context.Context, params *ListAdsInstagramAccountsParams, opts ...Option) (*ListAdsInstagramAccountsResponse, error) {
	var out ListAdsInstagramAccountsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/instagram-accounts", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsPosts: The organic content that can be boosted
//
// Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts. With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.
//
// GET /ads/facebook_ads/posts
func (s *AdsService) ListAdsPosts(ctx context.Context, params *ListAdsPostsParams, opts ...Option) (*ListAdsPostsResponse, error) {
	var out ListAdsPostsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/posts", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsCreativeLibrary: The ad account's image or video library
//
// The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or `id`). Deleted images are left out.
//
// GET /ads/facebook_ads/library
func (s *AdsService) ListAdsCreativeLibrary(ctx context.Context, params *ListAdsCreativeLibraryParams, opts ...Option) (*ListAdsCreativeLibraryResponse, error) {
	var out ListAdsCreativeLibraryResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsCreativeLibraryAll iterates over every item of ListAdsCreativeLibrary, fetching the next page as the loop advances.
func (s *AdsService) ListAdsCreativeLibraryAll(ctx context.Context, params *ListAdsCreativeLibraryParams, opts ...Option) iter.Seq2[CreativeLibraryItem, error] {
	return paginate[CreativeLibraryItem](ctx, s.client, &operation{method: "GET", path: "/ads/facebook_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "cursor", param: "after", items: "data", next: []string{"paging", "after"}}, opts)
}

// ListAdsPixels: The ad account's pixels
//
// A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for conversion.
//
// GET /ads/facebook_ads/pixels
func (s *AdsService) ListAdsPixels(ctx context.Context, params *ListAdsPixelsParams, opts ...Option) (*ListAdsPixelsResponse, error) {
	var out ListAdsPixelsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/pixels", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsPixelEvents: The events a pixel has recorded
//
// Count over the last **90 days**, the window the integration uses so rare events don't disappear.
//
// GET /ads/facebook_ads/pixels/{id}/events
func (s *AdsService) ListAdsPixelEvents(ctx context.Context, id string, params *ListAdsPixelEventsParams, opts ...Option) (*ListAdsPixelEventsResponse, error) {
	var out ListAdsPixelEventsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/pixels/{id}/events", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeliverAdsMedia: Delivers a file to the ad account
//
// Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per account and reuse it in as many ads as you want: that's how a creative with a feed version and a story version references each file. The image is ready immediately; the video starts as `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect stores nothing: store the `hash` or the `id` yourself.
//
// POST /ads/facebook_ads/media
func (s *AdsService) DeliverAdsMedia(ctx context.Context, params *DeliverAdsMediaParams, opts ...Option) (*DeliverAdsMediaResponse, error) {
	var out DeliverAdsMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/facebook_ads/media", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowAdsVideo: The processing of a delivered video
//
// Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id` is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame chosen by the network, used as the ad's thumbnail.
//
// GET /ads/facebook_ads/videos/{id}
func (s *AdsService) ShowAdsVideo(ctx context.Context, id string, params *ShowAdsVideoParams, opts ...Option) (*ShowAdsVideoResponse, error) {
	var out ShowAdsVideoResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/videos/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeliverGoogleAdsMedia: Delivers a file to the Google Ads account
//
// Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`, `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}` says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and has to finish within 60 seconds; for a large file, put it on YouTube and send its address.
//
// POST /ads/google_adwords/media
func (s *AdsService) DeliverGoogleAdsMedia(ctx context.Context, params *DeliverGoogleAdsMediaParams, opts ...Option) (*DeliverGoogleAdsMediaResponse, error) {
	var out DeliverGoogleAdsMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/google_adwords/media", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowGoogleAdsVideo: The processing of a video uploaded to Google Ads
//
// Only answers for videos this account received via `POST /ads/google_adwords/media`; any other `id` is `404`. Once `ready`, name the video in ads by `asset_id`.
//
// GET /ads/google_adwords/videos/{id}
func (s *AdsService) ShowGoogleAdsVideo(ctx context.Context, id string, params *ShowGoogleAdsVideoParams, opts ...Option) (*ShowGoogleAdsVideoResponse, error) {
	var out ShowGoogleAdsVideoResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/google_adwords/videos/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsCustomConversions: The account's custom conversions
//
// A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.
//
// GET /ads/facebook_ads/custom-conversions
func (s *AdsService) ListAdsCustomConversions(ctx context.Context, params *ListAdsCustomConversionsParams, opts ...Option) (*ListAdsCustomConversionsResponse, error) {
	var out ListAdsCustomConversionsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/facebook_ads/custom-conversions", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreateAdsCustomConversion: Creates a custom conversion
//
// Defines a custom conversion by the rule that triggers it. The created conversion appears in the next listing without `refresh`.
//
// POST /ads/facebook_ads/custom-conversions
func (s *AdsService) CreateAdsCustomConversion(ctx context.Context, params *CreateAdsCustomConversionParams, opts ...Option) (*CreateAdsCustomConversionResponse, error) {
	var out CreateAdsCustomConversionResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/facebook_ads/custom-conversions", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListAdsAudiences: The account's custom audiences
//
// Read-only. Creating audiences and uploading user lists are not part of this version.
//
// GET /ads/audiences
func (s *AdsService) ListAdsAudiences(ctx context.Context, params *ListAdsAudiencesParams, opts ...Option) (*ListAdsAudiencesResponse, error) {
	var out ListAdsAudiencesResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/audiences", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// SearchAdsTargeting: Searches interests, places, and behaviors
//
// Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out of "the merchant has to already know the id".**
//
// GET /ads/targeting/search
func (s *AdsService) SearchAdsTargeting(ctx context.Context, params *SearchAdsTargetingParams, opts ...Option) (*SearchAdsTargetingResponse, error) {
	var out SearchAdsTargetingResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/targeting/search", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListGoogleAdsCreativeLibrary: The Google Ads account's image or YouTube video library
//
// The images or YouTube videos already in the Google Ads account, newest first, with the `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).
//
// GET /ads/google_adwords/library
func (s *AdsService) ListGoogleAdsCreativeLibrary(ctx context.Context, params *ListGoogleAdsCreativeLibraryParams, opts ...Option) (*ListGoogleAdsCreativeLibraryResponse, error) {
	var out ListGoogleAdsCreativeLibraryResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/google_adwords/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListGoogleAdsCreativeLibraryAll iterates over every item of ListGoogleAdsCreativeLibrary, fetching the next page as the loop advances.
func (s *AdsService) ListGoogleAdsCreativeLibraryAll(ctx context.Context, params *ListGoogleAdsCreativeLibraryParams, opts ...Option) iter.Seq2[CreativeLibraryItem, error] {
	return paginate[CreativeLibraryItem](ctx, s.client, &operation{method: "GET", path: "/ads/google_adwords/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "cursor", param: "after", items: "data", next: []string{"paging", "after"}}, opts)
}

// ListGoogleAdsConversionActions: The Google Ads account's conversion actions
//
// The enabled conversion actions of the account. Only on a Google Ads connection; any other answers `422 ads_unsupported_operation`.
//
// GET /ads/google_adwords/conversion-actions
func (s *AdsService) ListGoogleAdsConversionActions(ctx context.Context, params *ListGoogleAdsConversionActionsParams, opts ...Option) (*ListGoogleAdsConversionActionsResponse, error) {
	var out ListGoogleAdsConversionActionsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/google_adwords/conversion-actions", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeliverPinterestAdsMedia: Delivers an image or a video to the Pinterest Ads account
//
// Pinterest ads promote a Pin.
//
// POST /ads/pinterest_ads/media
func (s *AdsService) DeliverPinterestAdsMedia(ctx context.Context, params *DeliverPinterestAdsMediaParams, opts ...Option) (*DeliverPinterestAdsMediaResponse, error) {
	var out DeliverPinterestAdsMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/pinterest_ads/media", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListPinterestAdsCreativeLibrary: The Pins of the Pinterest Ads account
//
// The standard image or video Pins of the account's owner (`type`), which ads promote, with the `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in seconds, and no `url`.
//
// GET /ads/pinterest_ads/library
func (s *AdsService) ListPinterestAdsCreativeLibrary(ctx context.Context, params *ListPinterestAdsCreativeLibraryParams, opts ...Option) (*ListPinterestAdsCreativeLibraryResponse, error) {
	var out ListPinterestAdsCreativeLibraryResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/pinterest_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListPinterestAdsCreativeLibraryAll iterates over every item of ListPinterestAdsCreativeLibrary, fetching the next page as the loop advances.
func (s *AdsService) ListPinterestAdsCreativeLibraryAll(ctx context.Context, params *ListPinterestAdsCreativeLibraryParams, opts ...Option) iter.Seq2[CreativeLibraryItem, error] {
	return paginate[CreativeLibraryItem](ctx, s.client, &operation{method: "GET", path: "/ads/pinterest_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "cursor", param: "after", items: "data", next: []string{"paging", "after"}}, opts)
}

// ShowPinterestAdsVideo: The processing of a video delivered to Pinterest Ads
//
// Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so `thumbnail_url` is `null`.
//
// GET /ads/pinterest_ads/videos/{id}
func (s *AdsService) ShowPinterestAdsVideo(ctx context.Context, id string, params *ShowPinterestAdsVideoParams, opts ...Option) (*ShowPinterestAdsVideoResponse, error) {
	var out ShowPinterestAdsVideoResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/pinterest_ads/videos/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeliverLinkedInAdsMedia: Delivers an image or a video to the LinkedIn Ads account
//
// Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library, owned by the organization the account advertises for. The connected member needs a role on that page (Administrator or Sponsored Content Poster), or it answers `422 organization_role_required`.
//
// POST /ads/linkedin_ads/media
func (s *AdsService) DeliverLinkedInAdsMedia(ctx context.Context, params *DeliverLinkedInAdsMediaParams, opts ...Option) (*DeliverLinkedInAdsMediaResponse, error) {
	var out DeliverLinkedInAdsMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/linkedin_ads/media", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowLinkedInAdsVideo: The processing of a video delivered to LinkedIn Ads
//
// Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id` is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.
//
// GET /ads/linkedin_ads/videos/{id}
func (s *AdsService) ShowLinkedInAdsVideo(ctx context.Context, id string, params *ShowLinkedInAdsVideoParams, opts ...Option) (*ShowLinkedInAdsVideoResponse, error) {
	var out ShowLinkedInAdsVideoResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/linkedin_ads/videos/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListLinkedInAdsCreativeLibrary: The LinkedIn Ads account's image or video library
//
// The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn` or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).
//
// GET /ads/linkedin_ads/library
func (s *AdsService) ListLinkedInAdsCreativeLibrary(ctx context.Context, params *ListLinkedInAdsCreativeLibraryParams, opts ...Option) (*ListLinkedInAdsCreativeLibraryResponse, error) {
	var out ListLinkedInAdsCreativeLibraryResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/linkedin_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListLinkedInAdsCreativeLibraryAll iterates over every item of ListLinkedInAdsCreativeLibrary, fetching the next page as the loop advances.
func (s *AdsService) ListLinkedInAdsCreativeLibraryAll(ctx context.Context, params *ListLinkedInAdsCreativeLibraryParams, opts ...Option) iter.Seq2[CreativeLibraryItem, error] {
	return paginate[CreativeLibraryItem](ctx, s.client, &operation{method: "GET", path: "/ads/linkedin_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "cursor", param: "after", items: "data", next: []string{"paging", "after"}}, opts)
}

// ListLinkedInAdsOrganizations: The organizations the LinkedIn Ads connection can publish ads as
//
// The LinkedIn organizations (company pages) the connected member administers or posts sponsored content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the page, so the member needs one of these roles on it: the page the ad account advertises for is left out when the member has none, and using it answers `422 organization_role_required`. Only on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.
//
// GET /ads/linkedin_ads/organizations
func (s *AdsService) ListLinkedInAdsOrganizations(ctx context.Context, params *ListLinkedInAdsOrganizationsParams, opts ...Option) (*ListLinkedInAdsOrganizationsResponse, error) {
	var out ListLinkedInAdsOrganizationsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/linkedin_ads/organizations", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeliverTikTokAdsMedia: Delivers a file to the TikTok Ads account
//
// Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says `ready`; TikTok usually takes from 30 seconds to 5 minutes.
//
// POST /ads/tiktok_ads/media
func (s *AdsService) DeliverTikTokAdsMedia(ctx context.Context, params *DeliverTikTokAdsMediaParams, opts ...Option) (*DeliverTikTokAdsMediaResponse, error) {
	var out DeliverTikTokAdsMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/tiktok_ads/media", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowTikTokAdsVideo: The processing of a video delivered to TikTok Ads
//
// Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id` is `404`. Once `ready`, name the video in ads by this `id`.
//
// GET /ads/tiktok_ads/videos/{id}
func (s *AdsService) ShowTikTokAdsVideo(ctx context.Context, id string, params *ShowTikTokAdsVideoParams, opts ...Option) (*ShowTikTokAdsVideoResponse, error) {
	var out ShowTikTokAdsVideoResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/tiktok_ads/videos/{id}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"id": id}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListTikTokAdsCreativeLibrary: The TikTok Ads account's image or video library
//
// The images or videos already in the TikTok Ads account, newest first, with the `image_id` or `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).
//
// GET /ads/tiktok_ads/library
func (s *AdsService) ListTikTokAdsCreativeLibrary(ctx context.Context, params *ListTikTokAdsCreativeLibraryParams, opts ...Option) (*ListTikTokAdsCreativeLibraryResponse, error) {
	var out ListTikTokAdsCreativeLibraryResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/tiktok_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListTikTokAdsCreativeLibraryAll iterates over every item of ListTikTokAdsCreativeLibrary, fetching the next page as the loop advances.
func (s *AdsService) ListTikTokAdsCreativeLibraryAll(ctx context.Context, params *ListTikTokAdsCreativeLibraryParams, opts ...Option) iter.Seq2[CreativeLibraryItem, error] {
	return paginate[CreativeLibraryItem](ctx, s.client, &operation{method: "GET", path: "/ads/tiktok_ads/library", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "cursor", param: "after", items: "data", next: []string{"paging", "after"}}, opts)
}

// ListTikTokAdsIdentities: The TikTok Ads account's identities
//
// The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.
//
// GET /ads/tiktok_ads/identities
func (s *AdsService) ListTikTokAdsIdentities(ctx context.Context, params *ListTikTokAdsIdentitiesParams, opts ...Option) (*ListTikTokAdsIdentitiesResponse, error) {
	var out ListTikTokAdsIdentitiesResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/tiktok_ads/identities", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeliverChatgptAdsMedia: Delivers an image to the ChatGPT Ads account
//
// Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422 ads_unsupported_operation`.
//
// POST /ads/chatgpt_ads/media
func (s *AdsService) DeliverChatgptAdsMedia(ctx context.Context, params *DeliverChatgptAdsMediaParams, opts ...Option) (*AdsChatgptMediaResponse, error) {
	var out AdsChatgptMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/ads/chatgpt_ads/media", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetChatgptAdsAccount: The ChatGPT Ads ad account
//
// The account the connection's key belongs to: its currency, time zone, status and the review of its brand. **Check `review.status` before activating anything:** an account whose brand is still `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while it is `rejected` or the account is suspended.
//
// GET /ads/chatgpt_ads/account
func (s *AdsService) GetChatgptAdsAccount(ctx context.Context, params *GetChatgptAdsAccountParams, opts ...Option) (*GetChatgptAdsAccountResponse, error) {
	var out GetChatgptAdsAccountResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/ads/chatgpt_ads/account", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// PostsService groups the operations of the Posts tag.
type PostsService struct {
	client *Client
}

// ListMerchantPosts: Lists the posts of all your customers
//
// Your account overview: the posts of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters combine.
//
// GET /merchants/posts
func (s *PostsService) ListMerchantPosts(ctx context.Context, params *ListMerchantPostsParams, opts ...Option) (*ListMerchantPostsResponse, error) {
	var out ListMerchantPostsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/posts", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantPostsAll iterates over every item of ListMerchantPosts, fetching the next page as the loop advances.
func (s *PostsService) ListMerchantPostsAll(ctx context.Context, params *ListMerchantPostsParams, opts ...Option) iter.Seq2[PostsPost, error] {
	return paginate[PostsPost](ctx, s.client, &operation{method: "GET", path: "/merchants/posts", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// ListPosts: Lists the customer's posts
//
// All of the customer's posts, most recent first. Filters are optional and combine.
//
// GET /posts
func (s *PostsService) ListPosts(ctx context.Context, params *ListPostsParams, opts ...Option) (*ListPostsResponse, error) {
	var out ListPostsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListPostsAll iterates over every item of ListPosts, fetching the next page as the loop advances.
func (s *PostsService) ListPostsAll(ctx context.Context, params *ListPostsParams, opts ...Option) iter.Seq2[PostsPost, error] {
	return paginate[PostsPost](ctx, s.client, &operation{method: "GET", path: "/posts", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "page"}, opts)
}

// CreatePost: Publishes a post
//
// Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it via `GET /posts/{uuid}`.
//
// POST /posts
func (s *PostsService) CreatePost(ctx context.Context, params *CreatePostParams, opts ...Option) (*CreatePostResponse, error) {
	var out CreatePostResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/posts", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowPost: A post and its publishing status
//
// `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or `failed` (with `publishing.error`).
//
// GET /posts/{uuid}
func (s *PostsService) ShowPost(ctx context.Context, uuid string, opts ...Option) (*ShowPostResponse, error) {
	var out ShowPostResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListPinterestBoards: The Pinterest account's boards
//
// Read live from the network, all pages.
//
// GET /posts/pinterest/boards
func (s *PostsService) ListPinterestBoards(ctx context.Context, params *ListPinterestBoardsParams, opts ...Option) (*ListPinterestBoardsResponse, error) {
	var out ListPinterestBoardsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/pinterest/boards", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreatePinterestBoard: Creates a board in the Pinterest account
//
// Creates it on the network and returns the board, without storing anything in Connect.
//
// POST /posts/pinterest/boards
func (s *PostsService) CreatePinterestBoard(ctx context.Context, params *CreatePinterestBoardParams, opts ...Option) (*CreatePinterestBoardResponse, error) {
	var out CreatePinterestBoardResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/posts/pinterest/boards", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListPinterestBoardSections: A board's sections
//
// Read live from the network.
//
// GET /posts/pinterest/boards/{board_id}/sections
func (s *PostsService) ListPinterestBoardSections(ctx context.Context, boardId string, params *ListPinterestBoardSectionsParams, opts ...Option) (*ListPinterestBoardSectionsResponse, error) {
	var out ListPinterestBoardSectionsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/pinterest/boards/{board_id}/sections", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"board_id": boardId}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreatePinterestBoardSection: Creates a section in a board
//
// Creates it on the network and returns the section, without storing anything in Connect.
//
// POST /posts/pinterest/boards/{board_id}/sections
func (s *PostsService) CreatePinterestBoardSection(ctx context.Context, boardId string, params *CreatePinterestBoardSectionParams, opts ...Option) (*CreatePinterestBoardSectionResponse, error) {
	var out CreatePinterestBoardSectionResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/posts/pinterest/boards/{board_id}/sections", body: "json", idempotency: "", auth: true, customerToken: true}, map[string]string{"board_id": boardId}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListInstagramAudios: Licensed music for an Instagram Reel
//
// Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of `POST /posts`. Only licensed music, never original sounds, which Instagram drops when publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.
//
// GET /posts/instagram/audios
func (s *PostsService) ListInstagramAudios(ctx context.Context, params *ListInstagramAudiosParams, opts ...Option) (*ListInstagramAudiosResponse, error) {
	var out ListInstagramAudiosResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/instagram/audios", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListInstagramAudiosAll iterates over every item of ListInstagramAudios, fetching the next page as the loop advances.
func (s *PostsService) ListInstagramAudiosAll(ctx context.Context, params *ListInstagramAudiosParams, opts ...Option) iter.Seq2[ListInstagramAudiosResponseAudiosItem, error] {
	return paginate[ListInstagramAudiosResponseAudiosItem](ctx, s.client, &operation{method: "GET", path: "/posts/instagram/audios", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "cursor", param: "after", items: "audios", next: []string{"next_cursor"}}, opts)
}

// ListYouTubeCategories: The categories a YouTube video accepts
//
// Only assignable categories. Cached by region and language.
//
// GET /posts/youtube/categories
func (s *PostsService) ListYouTubeCategories(ctx context.Context, params *ListYouTubeCategoriesParams, opts ...Option) (*ListYouTubeCategoriesResponse, error) {
	var out ListYouTubeCategoriesResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/youtube/categories", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetTikTokCreatorInfo: What a TikTok account allows to post
//
// Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when publishing. With `customer_integration`, the connection must be of the `integration_slug` in the path.
//
// GET /posts/{integration_slug}/creator-info
func (s *PostsService) GetTikTokCreatorInfo(ctx context.Context, integrationSlug string, params *GetTikTokCreatorInfoParams, opts ...Option) (*GetTikTokCreatorInfoResponse, error) {
	var out GetTikTokCreatorInfoResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/{integration_slug}/creator-info", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"integration_slug": integrationSlug}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListTikTokBusinessMusic: The music a TikTok Business video can use
//
// The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists them. The `music_sound_id` of `POST /posts` is the track's `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.
//
// GET /posts/tiktok_business/music
func (s *PostsService) ListTikTokBusinessMusic(ctx context.Context, params *ListTikTokBusinessMusicParams, opts ...Option) (*ListTikTokBusinessMusicResponse, error) {
	var out ListTikTokBusinessMusicResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/posts/tiktok_business/music", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// MediaService groups the operations of the Media tag.
type MediaService struct {
	client *Client
}

// ListMedia: Lists the customer's media
//
// Media still valid, most recent first.
//
// GET /media
func (s *MediaService) ListMedia(ctx context.Context, params *ListMediaParams, opts ...Option) (*ListMediaResponse, error) {
	var out ListMediaResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/media", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMediaAll iterates over every item of ListMedia, fetching the next page as the loop advances.
func (s *MediaService) ListMediaAll(ctx context.Context, params *ListMediaParams, opts ...Option) iter.Seq2[MediaMedia, error] {
	return paginate[MediaMedia](ctx, s.client, &operation{method: "GET", path: "/media", body: "", idempotency: "", auth: true, customerToken: true}, nil, params, pagination{style: "page"}, opts)
}

// CreateMedia: Uploads a file of up to 8 MB
//
// The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds `201` with the ready media and the `url`.
//
// POST /media
func (s *MediaService) CreateMedia(ctx context.Context, params *CreateMediaParams, opts ...Option) (*CreateMediaResponse, error) {
	var out CreateMediaResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/media", body: "multipart", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// OpenMediaUpload: Opens an upload of a file in parts
//
// For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the size of each part and how many there are. Send each part via `PUT /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before `upload.expires_at`.
//
// POST /media/uploads
func (s *MediaService) OpenMediaUpload(ctx context.Context, params *OpenMediaUploadParams, opts ...Option) (*OpenMediaUploadResponse, error) {
	var out OpenMediaUploadResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/media/uploads", body: "json", idempotency: "required", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowMediaUpload: The status of an upload in parts
//
// `received_parts` says which parts have already arrived, so you can resume an interrupted upload without sending everything again.
//
// GET /media/uploads/{uuid}
func (s *MediaService) ShowMediaUpload(ctx context.Context, uuid string, opts ...Option) (*ShowMediaUploadResponse, error) {
	var out ShowMediaUploadResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/media/uploads/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// PutMediaUploadPart: Uploads one part of the file
//
// The body is the raw content of the part (`application/octet-stream`), with exactly `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is read from it, and an unaccepted type is refused before anything is stored. After part 1, the others can go in any order and concurrently. Resending a part replaces the previous one. `Content-Length` is required and must be the exact part size: it is checked before the body is read. An image is at most 30 MB.
//
// PUT /media/uploads/{uuid}/parts/{part}
func (s *MediaService) PutMediaUploadPart(ctx context.Context, uuid string, part int, data io.Reader, opts ...Option) error {
	return s.client.do(ctx, &operation{method: "PUT", path: "/media/uploads/{uuid}/parts/{part}", body: "binary", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid, "part": strconv.Itoa(part)}, nil, data, nil, nil, opts)
}

// CompleteMediaUpload: Assembles the parts and makes the media ready
//
// Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`: completing again responds `200` with the same media. Before it becomes ready, the whole file is checked: an image must end where its format says, and a video must be a sequence of MP4/MOV boxes from the first to the last byte. A file that fails is deleted and responds `422 media_content_invalid`.
//
// POST /media/uploads/{uuid}/complete
func (s *MediaService) CompleteMediaUpload(ctx context.Context, uuid string, opts ...Option) (*CompleteMediaUploadResponse, error) {
	var out CompleteMediaUploadResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/media/uploads/{uuid}/complete", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ShowMedia: A media item and its URL
//
// One of the customer's media items. The `url` is the same on every read, until `expires_at`. Media that has already expired responds `404`.
//
// GET /media/{uuid}
func (s *MediaService) ShowMedia(ctx context.Context, uuid string, opts ...Option) (*ShowMediaResponse, error) {
	var out ShowMediaResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/media/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantMedia: Lists the media of all your customers
//
// Your account overview: the still-valid media of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` narrows the list.
//
// GET /merchants/media
func (s *MediaService) ListMerchantMedia(ctx context.Context, params *ListMerchantMediaParams, opts ...Option) (*ListMerchantMediaResponse, error) {
	var out ListMerchantMediaResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/media", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantMediaAll iterates over every item of ListMerchantMedia, fetching the next page as the loop advances.
func (s *MediaService) ListMerchantMediaAll(ctx context.Context, params *ListMerchantMediaParams, opts ...Option) iter.Seq2[MediaMedia, error] {
	return paginate[MediaMedia](ctx, s.client, &operation{method: "GET", path: "/merchants/media", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// WebhooksService groups the operations of the Webhooks tag.
type WebhooksService struct {
	client *Client
}

// ListWebhookEndpoints: Lists your webhook endpoints
//
// The addresses your account has registered, with the health status of each. An endpoint belongs to the account, not the customer: it receives events from all your customers. Also included: the events your account can subscribe to and the endpoint limit.
//
// GET /webhooks/endpoints
func (s *WebhooksService) ListWebhookEndpoints(ctx context.Context, opts ...Option) (*ListWebhookEndpointsResponse, error) {
	var out ListWebhookEndpointsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/webhooks/endpoints", body: "", idempotency: "", auth: true, customerToken: false}, nil, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreateWebhookEndpoint: Registers a webhook endpoint
//
// Starts delivering the chosen events to the given address. The response includes the `secret` that signs deliveries, and this is the only time it appears: store it. If you lose it, generate another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is refused with 422 and `error_code: validation_error`.
//
// POST /webhooks/endpoints
func (s *WebhooksService) CreateWebhookEndpoint(ctx context.Context, params *CreateWebhookEndpointParams, opts ...Option) (*CreateWebhookEndpointResponse, error) {
	var out CreateWebhookEndpointResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/webhooks/endpoints", body: "json", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetWebhookEndpoint: Shows a webhook endpoint
//
// The endpoint and its health status. This is where you see whether it was disabled due to failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes back in this response.
//
// GET /webhooks/endpoints/{uuid}
func (s *WebhooksService) GetWebhookEndpoint(ctx context.Context, uuid string, opts ...Option) (*GetWebhookEndpointResponse, error) {
	var out GetWebhookEndpointResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/webhooks/endpoints/{uuid}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateWebhookEndpoint: Changes a webhook endpoint
//
// Changes the address, events, or description, or turns the endpoint on and off. `active: false` stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure count, but does not resend what was lost while it was off.
//
// PUT /webhooks/endpoints/{uuid}
func (s *WebhooksService) UpdateWebhookEndpoint(ctx context.Context, uuid string, params *UpdateWebhookEndpointParams, opts ...Option) (*UpdateWebhookEndpointResponse, error) {
	var out UpdateWebhookEndpointResponse
	if err := s.client.do(ctx, &operation{method: "PUT", path: "/webhooks/endpoints/{uuid}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteWebhookEndpoint: Removes a webhook endpoint
//
// Stops delivering to this address immediately, including scheduled attempts.
//
// DELETE /webhooks/endpoints/{uuid}
func (s *WebhooksService) DeleteWebhookEndpoint(ctx context.Context, uuid string, opts ...Option) (*DeleteWebhookEndpointResponse, error) {
	var out DeleteWebhookEndpointResponse
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/webhooks/endpoints/{uuid}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// RotateWebhookEndpointSecret: Generates a new secret
//
// Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period each delivery carries two `v1` signatures in the header, one per secret, so you can switch without losing events. The response is the only one that includes the new secret.
//
// POST /webhooks/endpoints/{uuid}/rotate-secret
func (s *WebhooksService) RotateWebhookEndpointSecret(ctx context.Context, uuid string, opts ...Option) (*RotateWebhookEndpointSecretResponse, error) {
	var out RotateWebhookEndpointSecretResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/webhooks/endpoints/{uuid}/rotate-secret", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// TestWebhookEndpoint: Sends a test event
//
// Sends now, and waits for the response, the most recent event in your account of the first type the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The response shows what your address returned. Limit of 10 tests per minute.
//
// POST /webhooks/endpoints/{uuid}/test
func (s *WebhooksService) TestWebhookEndpoint(ctx context.Context, uuid string, opts ...Option) (*TestWebhookEndpointResponse, error) {
	var out TestWebhookEndpointResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/webhooks/endpoints/{uuid}/test", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListWebhookDeliveries: Lists the latest deliveries
//
// The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with increasing `attempt`. History is kept for 30 days.
//
// GET /webhooks/endpoints/{uuid}/deliveries
func (s *WebhooksService) ListWebhookDeliveries(ctx context.Context, uuid string, opts ...Option) (*ListWebhookDeliveriesResponse, error) {
	var out ListWebhookDeliveriesResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/webhooks/endpoints/{uuid}/deliveries", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// RedeliverWebhookDelivery: Resends a delivery that exhausted its attempts
//
// Restarts the full attempt cycle for an event. Only the event's most recent attempt can be resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422, including when the event already has a cycle in progress. Sending happens in the background: track it through the deliveries list.
//
// POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
func (s *WebhooksService) RedeliverWebhookDelivery(ctx context.Context, uuid string, delivery string, opts ...Option) (*RedeliverWebhookDeliveryResponse, error) {
	var out RedeliverWebhookDeliveryResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid, "delivery": delivery}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListWebhookSubscriptions: Lists your webhooks
//
// The addresses your account has registered to receive events. A webhook belongs to the account, not the customer: a single address receives events from all your customers.
//
// GET /webhook-subscriptions
//
// @deprecated
func (s *WebhooksService) ListWebhookSubscriptions(ctx context.Context, params *ListWebhookSubscriptionsParams, opts ...Option) (*ListWebhookSubscriptionsResponse, error) {
	var out ListWebhookSubscriptionsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/webhook-subscriptions", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreateWebhookSubscription: Registers a webhook
//
// Starts delivering the chosen events to the given address. Deliveries are signed: verify the signature before trusting the body.
//
// POST /webhook-subscriptions
//
// @deprecated
func (s *WebhooksService) CreateWebhookSubscription(ctx context.Context, params *CreateWebhookSubscriptionParams, opts ...Option) (*CreateWebhookSubscriptionResponse, error) {
	var out CreateWebhookSubscriptionResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/webhook-subscriptions", body: "json", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetWebhookSubscription: Shows a webhook
//
// A registration in your account.
//
// GET /webhook-subscriptions/{id}
//
// @deprecated
func (s *WebhooksService) GetWebhookSubscription(ctx context.Context, id int, opts ...Option) (*GetWebhookSubscriptionResponse, error) {
	var out GetWebhookSubscriptionResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/webhook-subscriptions/{id}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"id": strconv.Itoa(id)}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateWebhookSubscription: Updates a webhook
//
// Send only what changes. `PATCH` does the same.
//
// PUT /webhook-subscriptions/{id}
//
// @deprecated
func (s *WebhooksService) UpdateWebhookSubscription(ctx context.Context, id int, params *UpdateWebhookSubscriptionParams, opts ...Option) (*UpdateWebhookSubscriptionResponse, error) {
	var out UpdateWebhookSubscriptionResponse
	if err := s.client.do(ctx, &operation{method: "PUT", path: "/webhook-subscriptions/{id}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"id": strconv.Itoa(id)}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// PatchWebhookSubscription: Updates a webhook
//
// Identical to `PUT` on this same route.
//
// PATCH /webhook-subscriptions/{id}
//
// @deprecated
func (s *WebhooksService) PatchWebhookSubscription(ctx context.Context, id int, params *PatchWebhookSubscriptionParams, opts ...Option) (*PatchWebhookSubscriptionResponse, error) {
	var out PatchWebhookSubscriptionResponse
	if err := s.client.do(ctx, &operation{method: "PATCH", path: "/webhook-subscriptions/{id}", body: "json", idempotency: "", auth: true, customerToken: false}, map[string]string{"id": strconv.Itoa(id)}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteWebhookSubscription: Removes a webhook
//
// Stops delivering to this address. Events already delivered are not affected.
//
// DELETE /webhook-subscriptions/{id}
//
// @deprecated
func (s *WebhooksService) DeleteWebhookSubscription(ctx context.Context, id int, opts ...Option) (*SuccessMessage, error) {
	var out SuccessMessage
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/webhook-subscriptions/{id}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"id": strconv.Itoa(id)}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ToolkitsService groups the operations of the Toolkits tag.
type ToolkitsService struct {
	client *Client
}

// ListToolkits: The toolkit catalog
//
// The apps Connect reaches via toolkit: each is described by a spec and executed by a generic engine, without the depth of a `GET /integrations` platform. The apps are the same for every merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say what your account can connect right now.
//
// GET /toolkits
func (s *ToolkitsService) ListToolkits(ctx context.Context, params *ListToolkitsParams, opts ...Option) (*ListToolkitsResponse, error) {
	var out ListToolkitsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/toolkits", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetToolkit: A toolkit
//
// The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the customer, and the host variables (`base_url_params`) the customer fills in when connecting, such as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app and the `callback_url` to register in it.
//
// GET /toolkits/{toolkit_slug}
func (s *ToolkitsService) GetToolkit(ctx context.Context, toolkitSlug string, opts ...Option) (*GetToolkitResponse, error) {
	var out GetToolkitResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/toolkits/{toolkit_slug}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"toolkit_slug": toolkitSlug}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListToolkitTools: A toolkit's tools
//
// What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution receives and `output` the JSON Schema of what the app answers: they are what you hand to an agent so it can pick the tool, fill in the call and read the result. `access` says what the tool does to the account, whatever its `method`; `recommended` marks the ones to start with and `deprecated` the ones the app is retiring.
//
// GET /toolkits/{toolkit_slug}/tools
func (s *ToolkitsService) ListToolkitTools(ctx context.Context, toolkitSlug string, params *ListToolkitToolsParams, opts ...Option) (*ListToolkitToolsResponse, error) {
	var out ListToolkitToolsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/toolkits/{toolkit_slug}/tools", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"toolkit_slug": toolkitSlug}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetTool: A tool
//
// A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of its `arguments` and of what the app answers, and the essentials of that answer. The texts come in the language of `Accept-Language`.
//
// GET /tools/{tool_slug}
func (s *ToolkitsService) GetTool(ctx context.Context, toolSlug string, opts ...Option) (*GetToolResponse, error) {
	var out GetToolResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/tools/{tool_slug}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"tool_slug": toolSlug}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListCustomerToolkits: The customer's toolkit connections
//
// Each connection is an account of an app the customer linked through a toolkit, via the session or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in `customer_toolkit`. No secret leaves here.
//
// GET /customer-toolkits
func (s *ToolkitsService) ListCustomerToolkits(ctx context.Context, opts ...Option) (*ListCustomerToolkitsResponse, error) {
	var out ListCustomerToolkitsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customer-toolkits", body: "", idempotency: "", auth: true, customerToken: true}, nil, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// CreateCustomerToolkit: Connects with a key, no UI
//
// For the merchant that already has the customer's key: the same connection the session makes, without the form. Connect sends the credential to the app once, to identify the account, and only then stores it.
//
// POST /customer-toolkits
func (s *ToolkitsService) CreateCustomerToolkit(ctx context.Context, params *CreateCustomerToolkitParams, opts ...Option) (*CreateCustomerToolkitResponse, error) {
	var out CreateCustomerToolkitResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/customer-toolkits", body: "json", idempotency: "", auth: true, customerToken: true}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetCustomerToolkit: A toolkit connection
//
// The connection by `uuid`. A connection of another customer, from the same merchant or not, responds 404.
//
// GET /customer-toolkits/{uuid}
func (s *ToolkitsService) GetCustomerToolkit(ctx context.Context, uuid string, opts ...Option) (*GetCustomerToolkitResponse, error) {
	var out GetCustomerToolkitResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/customer-toolkits/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// UpdateCustomerToolkit: Changes what a toolkit connection allows
//
// Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of what was there, nothing is merged, and the credential, the account and the `status` stay as they are: it works on an `expired` connection too.
//
// PATCH /customer-toolkits/{uuid}
func (s *ToolkitsService) UpdateCustomerToolkit(ctx context.Context, uuid string, params *UpdateCustomerToolkitParams, opts ...Option) (*UpdateCustomerToolkitResponse, error) {
	var out UpdateCustomerToolkitResponse
	if err := s.client.do(ctx, &operation{method: "PATCH", path: "/customer-toolkits/{uuid}", body: "json", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// DeleteCustomerToolkit: Removes a toolkit connection
//
// Deletes the connection and the credential stored with it. The app is not notified: the key or consent remain valid there, and the customer revokes them in the app itself if they want.
//
// DELETE /customer-toolkits/{uuid}
func (s *ToolkitsService) DeleteCustomerToolkit(ctx context.Context, uuid string, opts ...Option) (*SuccessMessage, error) {
	var out SuccessMessage
	if err := s.client.do(ctx, &operation{method: "DELETE", path: "/customer-toolkits/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ExecuteTool: Executes a tool
//
// Calls the app on the customer's account, once, without retry and without idempotency: Connect is a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app accepts is up to the app.
//
// POST /tools/{tool_slug}/execute
func (s *ToolkitsService) ExecuteTool(ctx context.Context, toolSlug string, params *ExecuteToolParams, opts ...Option) (*ExecuteToolResponse, error) {
	var out ExecuteToolResponse
	if err := s.client.do(ctx, &operation{method: "POST", path: "/tools/{tool_slug}/execute", body: "json", idempotency: "", auth: true, customerToken: true}, map[string]string{"tool_slug": toolSlug}, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// GetToolkitExecution: An execution
//
// The record of one of the customer's executions: what was asked of the app, what it responded and how long it took. Without the headers sent. Another customer's execution responds 404.
//
// GET /tools/executions/{uuid}
func (s *ToolkitsService) GetToolkitExecution(ctx context.Context, uuid string, opts ...Option) (*GetToolkitExecutionResponse, error) {
	var out GetToolkitExecutionResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/tools/executions/{uuid}", body: "", idempotency: "", auth: true, customerToken: true}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantToolExecutions: Lists tool executions across all your customers
//
// The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never credentials: one that isn't yours responds 403. It's the same row as `GET /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET /merchants/tools/executions/{uuid}`.
//
// GET /merchants/tools/executions
func (s *ToolkitsService) ListMerchantToolExecutions(ctx context.Context, params *ListMerchantToolExecutionsParams, opts ...Option) (*ListMerchantToolExecutionsResponse, error) {
	var out ListMerchantToolExecutionsResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/tools/executions", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}

// ListMerchantToolExecutionsAll iterates over every item of ListMerchantToolExecutions, fetching the next page as the loop advances.
func (s *ToolkitsService) ListMerchantToolExecutionsAll(ctx context.Context, params *ListMerchantToolExecutionsParams, opts ...Option) iter.Seq2[ToolkitExecution, error] {
	return paginate[ToolkitExecution](ctx, s.client, &operation{method: "GET", path: "/merchants/tools/executions", body: "", idempotency: "", auth: true, customerToken: false}, nil, params, pagination{style: "page"}, opts)
}

// GetMerchantToolExecution: A tool execution of any of your customers
//
// One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another merchant, or of a customer you removed, responds 404.
//
// GET /merchants/tools/executions/{uuid}
func (s *ToolkitsService) GetMerchantToolExecution(ctx context.Context, uuid string, opts ...Option) (*GetMerchantToolExecutionResponse, error) {
	var out GetMerchantToolExecutionResponse
	if err := s.client.do(ctx, &operation{method: "GET", path: "/merchants/tools/executions/{uuid}", body: "", idempotency: "", auth: true, customerToken: false}, map[string]string{"uuid": uuid}, nil, nil, nil, &out, opts); err != nil {
		return nil, err
	}
	return &out, nil
}
