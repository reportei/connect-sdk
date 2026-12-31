// Generated from spec/openapi.json by codegen. Do not edit.
/* eslint-disable */
import { APIResource, BaseClient } from "../core/client.js";
import type { APIPromise } from "../core/api-promise.js";
import type { RequestOptions } from "../core/request-options.js";
import { paginate } from "../core/pagination.js";
import type { Uploadable } from "../core/uploads.js";
import { WebhookHelpers } from "../core/webhooks.js";
import type {
  AdsAd,
  AdsAdset,
  AdsCampaign,
  AdsChatgptMediaResponse,
  AdsDeleted,
  AdsOptions,
  AdsValidation,
  BoostAdsPostParams,
  BoostAdsPostResponse,
  CompleteMediaUploadResponse,
  ConnectIntegrationSessionAccountsParams,
  ConnectIntegrationSessionAccountsResponse,
  CreateAdsAdsetParams,
  CreateAdsAdsetResponse,
  CreateAdsCampaignParams,
  CreateAdsCampaignResponse,
  CreateAdsCustomConversionParams,
  CreateAdsCustomConversionResponse,
  CreateAdsParams,
  CreateAdsResponse,
  CreateCustomerParams,
  CreateCustomerResponse,
  CreateCustomerToolkitParams,
  CreateCustomerToolkitResponse,
  CreateIntegrationSessionParams,
  CreateIntegrationSessionResponse,
  CreateMediaParams,
  CreateMediaResponse,
  CreateMerchantCredentialParams,
  CreateMerchantCredentialResponse,
  CreatePinterestBoardParams,
  CreatePinterestBoardResponse,
  CreatePinterestBoardSectionParams,
  CreatePinterestBoardSectionResponse,
  CreatePostParams,
  CreatePostResponse,
  CreateSharedIntegrationSessionParams,
  CreateSharedIntegrationSessionResponse,
  CreateWebhookEndpointParams,
  CreateWebhookEndpointResponse,
  CreateWebhookSubscriptionParams,
  CreateWebhookSubscriptionResponse,
  CreativeLibraryItem,
  Customer,
  CustomerIntegration,
  DeleteAdParams,
  DeleteAdsAdsetParams,
  DeleteAdsCampaignParams,
  DeleteCustomerIntegrationParams,
  DeleteMerchantCredentialResponse,
  DeleteWebhookEndpointResponse,
  DeliverAdsMediaParams,
  DeliverAdsMediaResponse,
  DeliverChatgptAdsMediaParams,
  DeliverGoogleAdsMediaParams,
  DeliverGoogleAdsMediaResponse,
  DeliverLinkedInAdsMediaParams,
  DeliverLinkedInAdsMediaResponse,
  DeliverPinterestAdsMediaParams,
  DeliverPinterestAdsMediaResponse,
  DeliverTikTokAdsMediaParams,
  DeliverTikTokAdsMediaResponse,
  DuplicateAdParams,
  DuplicateAdResponse,
  DuplicateAdsetParams,
  DuplicateAdsetResponse,
  DuplicateCampaignParams,
  DuplicateCampaignResponse,
  ExecuteToolParams,
  ExecuteToolResponse,
  GetAdParams,
  GetAdResponse,
  GetAdsAdsetParams,
  GetAdsAdsetResponse,
  GetAdsCampaignParams,
  GetAdsCampaignResponse,
  GetAdsOptionsParams,
  GetChatgptAdsAccountParams,
  GetChatgptAdsAccountResponse,
  GetCustomerIntegrationResponse,
  GetCustomerResponse,
  GetCustomerSettingsResponse,
  GetCustomerToolkitResponse,
  GetMerchantCredentialResponse,
  GetMerchantSettingsResponse,
  GetMerchantStatsResponse,
  GetMerchantToolExecutionResponse,
  GetMetricsAsyncParams,
  GetMetricsAsyncResponse,
  GetMetricsParams,
  GetMetricsResponse,
  GetTikTokCreatorInfoParams,
  GetTikTokCreatorInfoResponse,
  GetToolResponse,
  GetToolkitExecutionResponse,
  GetToolkitResponse,
  GetWebhookEndpointResponse,
  GetWebhookSubscriptionResponse,
  IntegrationSessionAccounts,
  ListAdsAdsetsParams,
  ListAdsAdsetsResponse,
  ListAdsAudiencesParams,
  ListAdsAudiencesResponse,
  ListAdsCampaignsParams,
  ListAdsCampaignsResponse,
  ListAdsCreativeLibraryParams,
  ListAdsCreativeLibraryResponse,
  ListAdsCustomConversionsParams,
  ListAdsCustomConversionsResponse,
  ListAdsInstagramAccountsParams,
  ListAdsInstagramAccountsResponse,
  ListAdsPagesParams,
  ListAdsPagesResponse,
  ListAdsParams,
  ListAdsPixelEventsParams,
  ListAdsPixelEventsResponse,
  ListAdsPixelsParams,
  ListAdsPixelsResponse,
  ListAdsPostsParams,
  ListAdsPostsResponse,
  ListAdsResponse,
  ListCustomerIntegrationsParams,
  ListCustomerIntegrationsResponse,
  ListCustomerToolkitsResponse,
  ListCustomersParams,
  ListCustomersResponse,
  ListCustomersWithIntegrationsParams,
  ListCustomersWithIntegrationsResponse,
  ListGoogleAdsConversionActionsParams,
  ListGoogleAdsConversionActionsResponse,
  ListGoogleAdsCreativeLibraryParams,
  ListGoogleAdsCreativeLibraryResponse,
  ListInstagramAudiosParams,
  ListInstagramAudiosResponse,
  ListInstagramAudiosResponseAudiosItem,
  ListIntegrationsResponse,
  ListLinkedInAdsCreativeLibraryParams,
  ListLinkedInAdsCreativeLibraryResponse,
  ListLinkedInAdsOrganizationsParams,
  ListLinkedInAdsOrganizationsResponse,
  ListMediaParams,
  ListMediaResponse,
  ListMerchantAdsAdsetsParams,
  ListMerchantAdsAdsetsResponse,
  ListMerchantAdsCampaignsParams,
  ListMerchantAdsCampaignsResponse,
  ListMerchantAdsParams,
  ListMerchantAdsResponse,
  ListMerchantMediaParams,
  ListMerchantMediaResponse,
  ListMerchantPostsParams,
  ListMerchantPostsResponse,
  ListMerchantToolExecutionsParams,
  ListMerchantToolExecutionsResponse,
  ListMetricDefinitionsParams,
  ListMetricDefinitionsResponse,
  ListPinterestAdsCreativeLibraryParams,
  ListPinterestAdsCreativeLibraryResponse,
  ListPinterestBoardSectionsParams,
  ListPinterestBoardSectionsResponse,
  ListPinterestBoardsParams,
  ListPinterestBoardsResponse,
  ListPostsParams,
  ListPostsResponse,
  ListTikTokAdsCreativeLibraryParams,
  ListTikTokAdsCreativeLibraryResponse,
  ListTikTokAdsIdentitiesParams,
  ListTikTokAdsIdentitiesResponse,
  ListTikTokBusinessMusicParams,
  ListTikTokBusinessMusicResponse,
  ListToolkitToolsParams,
  ListToolkitToolsResponse,
  ListToolkitsParams,
  ListToolkitsResponse,
  ListWebhookDeliveriesResponse,
  ListWebhookEndpointsResponse,
  ListWebhookSubscriptionsParams,
  ListWebhookSubscriptionsResponse,
  ListYouTubeCategoriesParams,
  ListYouTubeCategoriesResponse,
  MediaMedia,
  OpenMediaUploadParams,
  OpenMediaUploadResponse,
  PatchCustomerParams,
  PatchCustomerResponse,
  PatchWebhookSubscriptionParams,
  PatchWebhookSubscriptionResponse,
  PostsPost,
  RedeliverWebhookDeliveryResponse,
  ReplaceMerchantCredentialParams,
  ReplaceMerchantCredentialResponse,
  RotateWebhookEndpointSecretResponse,
  SearchAdsTargetingParams,
  SearchAdsTargetingResponse,
  ShowAdsVideoParams,
  ShowAdsVideoResponse,
  ShowGoogleAdsVideoParams,
  ShowGoogleAdsVideoResponse,
  ShowLinkedInAdsVideoParams,
  ShowLinkedInAdsVideoResponse,
  ShowMediaResponse,
  ShowMediaUploadResponse,
  ShowPinterestAdsVideoParams,
  ShowPinterestAdsVideoResponse,
  ShowPostResponse,
  ShowTikTokAdsVideoParams,
  ShowTikTokAdsVideoResponse,
  SuccessMessage,
  TestWebhookEndpointResponse,
  ToolkitExecution,
  UpdateAdParams,
  UpdateAdResponse,
  UpdateAdsAdsetParams,
  UpdateAdsAdsetResponse,
  UpdateAdsCampaignParams,
  UpdateAdsCampaignResponse,
  UpdateCustomerIntegrationStatusParams,
  UpdateCustomerIntegrationStatusResponse,
  UpdateCustomerParams,
  UpdateCustomerPaymentStatusParams,
  UpdateCustomerResponse,
  UpdateCustomerToolkitParams,
  UpdateCustomerToolkitResponse,
  UpdateWebhookEndpointParams,
  UpdateWebhookEndpointResponse,
  UpdateWebhookSubscriptionParams,
  UpdateWebhookSubscriptionResponse,
  ValidateAdsParams,
} from "./types.js";

/** The account that integrates */
export class Merchant extends APIResource {
  /**
   * The account, its limits and the enabled platforms
   *
   * The smoke test of a new integration: 200 here means the key is valid, the account is active and the API is responding.
   *
   * GET /merchants/settings
   */
  getMerchantSettings(options?: RequestOptions): APIPromise<GetMerchantSettingsResponse> {
    return this._client.request<GetMerchantSettingsResponse>({ method: "GET", path: "/merchants/settings", query: [], body: null, idempotency: null, auth: true, customerToken: false }, {}, undefined, options);
  }

  /**
   * Account totals
   *
   * How many customers, connections (and how many of them expired), posts, ads and tool executions your account has in Connect, counted at request time. There is no period: these are all-time totals.
   *
   * GET /merchants/stats
   */
  getMerchantStats(options?: RequestOptions): APIPromise<GetMerchantStatsResponse> {
    return this._client.request<GetMerchantStatsResponse>({ method: "GET", path: "/merchants/stats", query: [], body: null, idempotency: null, auth: true, customerToken: false }, {}, undefined, options);
  }

  /**
   * The Connect platform catalog
   *
   * Everything Connect can collect, enabled for this account or not. What the merchant's plan enables is in `available_integrations` of `/merchants/settings`, and that subset is what they can offer their customers.
   *
   * GET /integrations
   */
  listIntegrations(options?: RequestOptions): APIPromise<ListIntegrationsResponse> {
    return this._client.request<ListIntegrationsResponse>({ method: "GET", path: "/integrations", query: [], body: null, idempotency: null, auth: true, customerToken: false }, {}, undefined, options);
  }
}

/** Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to the Meta integrations (`facebook_ads`, `facebook` and `instagram_business` with Facebook Login and the Meta app's App ID and App Secret; `instagram` with Instagram Login and the Instagram app's), to the other native integrations whose login is OAuth with a client id and secret (LinkedIn, Google, Ti… */
export class MerchantCredentials extends APIResource {
  /**
   * Shows the credential of an integration or toolkit
   *
   * The app registered for this integration or toolkit, without the `client_secret`. Includes the `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active connections it has issued.
   *
   * GET /merchants/credentials/{integration_slug}
   */
  getMerchantCredential(integrationSlug: string | number, options?: RequestOptions): APIPromise<GetMerchantCredentialResponse> {
    return this._client.request<GetMerchantCredentialResponse>({ method: "GET", path: "/merchants/credentials/{integration_slug}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "integration_slug": integrationSlug }, undefined, options);
  }

  /**
   * Registers your app for a native integration or an OAuth toolkit
   *
   * From here on, every new connection your customers make in this integration goes through your app: the consent screen shows your brand and API usage counts against your quota. Existing connections stay on the Reportei app until they are redone. Before registering, add the `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business login settings"). Your app must already be approved by the provider for the permissions the integration asks for, or send your own list…
   *
   * POST /merchants/credentials/{integration_slug}
   */
  createMerchantCredential(integrationSlug: string | number, params: CreateMerchantCredentialParams, options?: RequestOptions): APIPromise<CreateMerchantCredentialResponse> {
    return this._client.request<CreateMerchantCredentialResponse>({ method: "POST", path: "/merchants/credentials/{integration_slug}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "integration_slug": integrationSlug }, params, options);
  }

  /**
   * Replaces the credential of an integration or toolkit
   *
   * Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the `client_id` means changing apps**, so every active connection issued by the previous app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces the API key; there is no connection to invalidate.
   *
   * PUT /merchants/credentials/{integration_slug}
   */
  replaceMerchantCredential(integrationSlug: string | number, params: ReplaceMerchantCredentialParams, options?: RequestOptions): APIPromise<ReplaceMerchantCredentialResponse> {
    return this._client.request<ReplaceMerchantCredentialResponse>({ method: "PUT", path: "/merchants/credentials/{integration_slug}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "integration_slug": integrationSlug }, params, options);
  }

  /**
   * Removes the credential of an integration or toolkit
   *
   * For a native integration, new connections go back to using the Reportei app. A toolkit has no Reportei app: a toolkit that only connects via OAuth stops connecting until you register another app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by key. Every active connection issued by your app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`, removes the API key, and LLM gate…
   *
   * DELETE /merchants/credentials/{integration_slug}
   */
  deleteMerchantCredential(integrationSlug: string | number, options?: RequestOptions): APIPromise<DeleteMerchantCredentialResponse> {
    return this._client.request<DeleteMerchantCredentialResponse>({ method: "DELETE", path: "/merchants/credentials/{integration_slug}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "integration_slug": integrationSlug }, undefined, options);
  }
}

/** The merchant's customers */
export class Customers extends APIResource {
  /**
   * Lists the merchant's customers
   *
   * Always restricted to the authenticated account's customers.
   *
   * GET /customers
   */
  listCustomers(params?: ListCustomersParams, options?: RequestOptions): APIPromise<ListCustomersResponse> {
    return this._client.request<ListCustomersResponse>({ method: "GET", path: "/customers", query: ["page", "per_page", "sortBy", "descending", "name"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listCustomers}, fetching the next page as you iterate. */
  listCustomersAll(params?: ListCustomersParams, options?: RequestOptions): AsyncIterable<Customer> {
    return paginate<Customer>({"style":"page"}, (page) => this.listCustomers({ ...params, ...page } as ListCustomersParams, options), params);
  }

  /**
   * Creates a customer
   *
   * **The response carries `api_token`, and this is the only time it appears.** It is the value of that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to recover it. Persist it alongside the customer record, in the same transaction in which you create it.
   *
   * POST /customers
   */
  createCustomer(params: CreateCustomerParams, options?: RequestOptions): APIPromise<CreateCustomerResponse> {
    return this._client.request<CreateCustomerResponse>({ method: "POST", path: "/customers", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /**
   * The token's customer, with their connections
   *
   * Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover what the customer connected and the `uuid` of each connection, which is what the metrics endpoints ask for.
   *
   * GET /customers/settings
   */
  getCustomerSettings(options?: RequestOptions): APIPromise<GetCustomerSettingsResponse> {
    return this._client.request<GetCustomerSettingsResponse>({ method: "GET", path: "/customers/settings", query: [], body: null, idempotency: null, auth: true, customerToken: true }, {}, undefined, options);
  }

  /**
   * A customer
   *
   * The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all of them at once.
   *
   * GET /customers/{uuid}
   */
  getCustomer(uuid: string | number, options?: RequestOptions): APIPromise<GetCustomerResponse> {
    return this._client.request<GetCustomerResponse>({ method: "GET", path: "/customers/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Renames a customer
   *
   * `name` is required on `PATCH` too: there is no partial update.
   *
   * PUT /customers/{uuid}
   */
  updateCustomer(uuid: string | number, params: UpdateCustomerParams, options?: RequestOptions): APIPromise<UpdateCustomerResponse> {
    return this._client.request<UpdateCustomerResponse>({ method: "PUT", path: "/customers/{uuid}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, params, options);
  }

  /**
   * Renames a customer
   *
   * Identical to `PUT` on this same route: the application registers both verbs on the same handler.
   *
   * PATCH /customers/{uuid}
   */
  patchCustomer(uuid: string | number, params: PatchCustomerParams, options?: RequestOptions): APIPromise<PatchCustomerResponse> {
    return this._client.request<PatchCustomerResponse>({ method: "PATCH", path: "/customers/{uuid}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, params, options);
  }

  /**
   * Removes a customer and their connections
   *
   * Irreversible, and cascades to the connections. That customer's token stops working. A customer with posts, media or ads is not removed.
   *
   * DELETE /customers/{uuid}
   */
  deleteCustomer(uuid: string | number, options?: RequestOptions): APIPromise<SuccessMessage> {
    return this._client.request<SuccessMessage>({ method: "DELETE", path: "/customers/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Marks the customer as paying, or unmarks them
   *
   * **Legacy:** only for merchants still billed per paying customer. For every other merchant the customer is created as paying.
   *
   * POST /customers/{uuid}/update-payment-status
   *
   * @deprecated
   */
  updateCustomerPaymentStatus(uuid: string | number, params: UpdateCustomerPaymentStatusParams, options?: RequestOptions): APIPromise<SuccessMessage> {
    return this._client.request<SuccessMessage>({ method: "POST", path: "/customers/{uuid}/update-payment-status", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, params, options);
  }

  /**
   * Lists your customers with each one's connections
   *
   * The same list as `GET /customers`, with connections embedded: each customer's `integrations` and the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per customer when you just want an overview.
   *
   * GET /customers/integrations
   */
  listCustomersWithIntegrations(params?: ListCustomersWithIntegrationsParams, options?: RequestOptions): APIPromise<ListCustomersWithIntegrationsResponse> {
    return this._client.request<ListCustomersWithIntegrationsResponse>({ method: "GET", path: "/customers/integrations", query: ["name", "integrations"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }
}

/** A customer's connections to the platforms */
export class CustomerIntegrations extends APIResource {
  /**
   * Opens the screen where the customer authorizes their accounts
   *
   * Returns `session_link`. Send the customer to that URL: that's where they log in to the platform and choose the accounts, without you implementing OAuth.
   *
   * POST /customer-integrations/session
   */
  createIntegrationSession(params?: CreateIntegrationSessionParams, options?: RequestOptions): APIPromise<CreateIntegrationSessionResponse> {
    return this._client.request<CreateIntegrationSessionResponse>({ method: "POST", path: "/customer-integrations/session", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Lists the accounts the customer just authorized
   *
   * For a session created with `skip_session_screen: true`, after the customer returns to your `redirect_url`. Lists every account the customer's login reaches on that platform, and only the ones of the authorization this session started. Show them in your own picker and send the chosen ones to `POST` on this same path.
   *
   * GET /customer-integrations/session/{uuid}/accounts
   */
  listIntegrationSessionAccounts(uuid: string | number, options?: RequestOptions): APIPromise<IntegrationSessionAccounts> {
    return this._client.request<IntegrationSessionAccounts>({ method: "GET", path: "/customer-integrations/session/{uuid}/accounts", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Connects the accounts chosen from the authorization
   *
   * Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session. Each id must be one that `GET` on this same path listed: an account outside the authorization is refused.
   *
   * POST /customer-integrations/session/{uuid}/accounts
   */
  connectIntegrationSessionAccounts(uuid: string | number, params: ConnectIntegrationSessionAccountsParams, options?: RequestOptions): APIPromise<ConnectIntegrationSessionAccountsResponse> {
    return this._client.request<ConnectIntegrationSessionAccountsResponse>({ method: "POST", path: "/customer-integrations/session/{uuid}/accounts", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, params, options);
  }

  /**
   * Lists the customer's connections
   *
   * The connections of the `x-customer-token`'s customer, and the only way to discover each one's `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer returns from the authorization session.
   *
   * GET /customer-integrations
   */
  listCustomerIntegrations(params?: ListCustomerIntegrationsParams, options?: RequestOptions): APIPromise<ListCustomerIntegrationsResponse> {
    return this._client.request<ListCustomerIntegrationsResponse>({ method: "GET", path: "/customer-integrations", query: ["page", "per_page", "sortBy", "descending", "source_name", "status"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listCustomerIntegrations}, fetching the next page as you iterate. */
  listCustomerIntegrationsAll(params?: ListCustomerIntegrationsParams, options?: RequestOptions): AsyncIterable<CustomerIntegration> {
    return paginate<CustomerIntegration>({"style":"page"}, (page) => this.listCustomerIntegrations({ ...params, ...page } as ListCustomerIntegrationsParams, options), params);
  }

  /**
   * A customer connection
   *
   * The connection must belong to the `x-customer-token`'s customer.
   *
   * GET /customer-integrations/{uuid}
   */
  getCustomerIntegration(uuid: string | number, options?: RequestOptions): APIPromise<GetCustomerIntegrationResponse> {
    return this._client.request<GetCustomerIntegrationResponse>({ method: "GET", path: "/customer-integrations/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Removes a customer connection
   *
   * **This endpoint authenticates differently from all the others.** It doesn't use `Authorization: Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id` in the query string. It's the endpoint the authorization screen itself calls, and the connection must belong to that session's customer.
   *
   * DELETE /customer-integrations/{uuid}
   */
  deleteCustomerIntegration(uuid: string | number, params: DeleteCustomerIntegrationParams, options?: RequestOptions): APIPromise<SuccessMessage> {
    return this._client.request<SuccessMessage>({ method: "DELETE", path: "/customer-integrations/{uuid}", query: ["session_id"], body: null, idempotency: null, auth: false, customerToken: false }, { "uuid": uuid }, params, options);
  }

  /**
   * Removes a customer connection from your server
   *
   * Removes the connection for good, with the merchant key and the customer token, without an integration session. The connection must belong to the `x-customer-token`'s customer. Revoking or removing a connection doesn't take it off billing automatically: the period it was used is charged, and the lower price applies from the next renewal.
   *
   * DELETE /customers/integrations/{uuid}
   */
  removeCustomerIntegration(uuid: string | number, options?: RequestOptions): APIPromise<SuccessMessage> {
    return this._client.request<SuccessMessage>({ method: "DELETE", path: "/customers/integrations/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Changes a connection's status
   *
   * Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you already know, for example, that your customer revoked access on the network side, or to pause a connection you don't want to use for now.
   *
   * POST /customer-integrations/{uuid}/update-status
   */
  updateCustomerIntegrationStatus(uuid: string | number, params: UpdateCustomerIntegrationStatusParams, options?: RequestOptions): APIPromise<UpdateCustomerIntegrationStatusResponse> {
    return this._client.request<UpdateCustomerIntegrationStatusResponse>({ method: "POST", path: "/customer-integrations/{uuid}/update-status", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, params, options);
  }

  /**
   * Creates a shared integration session
   *
   * Variant of `POST /customer-integrations/session` for when **the same source account** will be linked to several of your customers at once. Instead of one session per customer, you list the customer + source id pairs and get a single link.
   *
   * POST /customer-integrations/session-shared
   */
  createSharedIntegrationSession(params: CreateSharedIntegrationSessionParams, options?: RequestOptions): APIPromise<CreateSharedIntegrationSessionResponse> {
    return this._client.request<CreateSharedIntegrationSessionResponse>({ method: "POST", path: "/customer-integrations/session-shared", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }
}

/** Reading a connection's metrics */
export class Metrics extends APIResource {
  /**
   * The metrics a platform offers
   *
   * A platform's catalog: every available `reference_key`, with its default `component`, `metrics`, and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items: start with `recommended=true`, which returns only the main ones, in the order of Reportei's default report for that platform. To request a different value or breakdown, swap `metrics`/`dimensions` for keys from `meta.setup`.
   *
   * GET /metrics/{integration_slug}
   */
  listMetricDefinitions(integrationSlug: string | number, params?: ListMetricDefinitionsParams, options?: RequestOptions): APIPromise<ListMetricDefinitionsResponse> {
    return this._client.request<ListMetricDefinitionsResponse>({ method: "GET", path: "/metrics/{integration_slug}", query: ["language", "recommended"], body: null, idempotency: null, auth: true, customerToken: false }, { "integration_slug": integrationSlug }, params, options);
  }

  /**
   * Reads metrics from a connection
   *
   * Synchronous. For long periods or many metrics, prefer the async version: here the request stays open while collection happens.
   *
   * POST /metrics/get-data
   */
  getMetrics(params: GetMetricsParams, options?: RequestOptions): APIPromise<GetMetricsResponse> {
    return this._client.request<GetMetricsResponse>({ method: "POST", path: "/metrics/get-data", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Requests metrics and receives them by webhook
   *
   * Responds immediately with a `request_id` and delivers the metrics later, as a webhook event. This is the recommended path for long periods.
   *
   * POST /metrics/get-data-async
   */
  getMetricsAsync(params: GetMetricsAsyncParams, options?: RequestOptions): APIPromise<GetMetricsAsyncResponse> {
    return this._client.request<GetMetricsAsyncResponse>({ method: "POST", path: "/metrics/get-data-async", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }
}

/** Ad management in your customers' ad accounts. */
export class Ads extends APIResource {
  /**
   * Lists the campaigns of all your customers
   *
   * Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`, across all your customers and with just the API key, no `x-customer-token`.
   *
   * GET /merchants/ads/campaigns
   */
  listMerchantAdsCampaigns(params?: ListMerchantAdsCampaignsParams, options?: RequestOptions): APIPromise<ListMerchantAdsCampaignsResponse> {
    return this._client.request<ListMerchantAdsCampaignsResponse>({ method: "GET", path: "/merchants/ads/campaigns", query: ["customer", "customer_integration", "status", "effective_status", "include_deleted", "page", "per_page", "refresh"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listMerchantAdsCampaigns}, fetching the next page as you iterate. */
  listMerchantAdsCampaignsAll(params?: ListMerchantAdsCampaignsParams, options?: RequestOptions): AsyncIterable<AdsCampaign> {
    return paginate<AdsCampaign>({"style":"page"}, (page) => this.listMerchantAdsCampaigns({ ...params, ...page } as ListMerchantAdsCampaignsParams, options), params);
  }

  /**
   * Lists the ad sets of all your customers
   *
   * Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across all your customers and with just the API key, no `x-customer-token`.
   *
   * GET /merchants/ads/adsets
   */
  listMerchantAdsAdsets(params?: ListMerchantAdsAdsetsParams, options?: RequestOptions): APIPromise<ListMerchantAdsAdsetsResponse> {
    return this._client.request<ListMerchantAdsAdsetsResponse>({ method: "GET", path: "/merchants/ads/adsets", query: ["customer", "customer_integration", "status", "effective_status", "campaign_id", "include_deleted", "page", "per_page", "refresh"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listMerchantAdsAdsets}, fetching the next page as you iterate. */
  listMerchantAdsAdsetsAll(params?: ListMerchantAdsAdsetsParams, options?: RequestOptions): AsyncIterable<AdsAdset> {
    return paginate<AdsAdset>({"style":"page"}, (page) => this.listMerchantAdsAdsets({ ...params, ...page } as ListMerchantAdsAdsetsParams, options), params);
  }

  /**
   * Lists the ads of all your customers
   *
   * Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your customers and with just the API key, no `x-customer-token`.
   *
   * GET /merchants/ads
   */
  listMerchantAds(params?: ListMerchantAdsParams, options?: RequestOptions): APIPromise<ListMerchantAdsResponse> {
    return this._client.request<ListMerchantAdsResponse>({ method: "GET", path: "/merchants/ads", query: ["customer", "customer_integration", "status", "effective_status", "campaign_id", "adset_id", "include_deleted", "page", "per_page", "refresh"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listMerchantAds}, fetching the next page as you iterate. */
  listMerchantAdsAll(params?: ListMerchantAdsParams, options?: RequestOptions): AsyncIterable<AdsAd> {
    return paginate<AdsAd>({"style":"page"}, (page) => this.listMerchantAds({ ...params, ...page } as ListMerchantAdsParams, options), params);
  }

  /**
   * The vocabulary of an ads integration
   *
   * What the integration accepts, level by level: the values of the common fields and the block only it knows. Does not depend on a connection.
   *
   * GET /ads/options
   */
  getAdsOptions(params: GetAdsOptionsParams, options?: RequestOptions): APIPromise<AdsOptions> {
    return this._client.request<AdsOptions>({ method: "GET", path: "/ads/options", query: ["integration_slug"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Lists campaigns
   *
   * Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.
   *
   * GET /ads/campaigns
   */
  listAdsCampaigns(params: ListAdsCampaignsParams, options?: RequestOptions): APIPromise<ListAdsCampaignsResponse> {
    return this._client.request<ListAdsCampaignsResponse>({ method: "GET", path: "/ads/campaigns", query: ["customer_integration", "source", "effective_status", "status", "include_deleted", "page", "per_page", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listAdsCampaigns}, fetching the next page as you iterate. */
  listAdsCampaignsAll(params: ListAdsCampaignsParams, options?: RequestOptions): AsyncIterable<AdsCampaign> {
    return paginate<AdsCampaign>({"style":"page"}, (page) => this.listAdsCampaigns({ ...params, ...page } as ListAdsCampaignsParams, options), params);
  }

  /**
   * Creates a campaign
   *
   * Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO); without it, on each ad set (ABO).
   *
   * POST /ads/campaigns
   */
  createAdsCampaign(params: CreateAdsCampaignParams, options?: RequestOptions): APIPromise<CreateAdsCampaignResponse> {
    return this._client.request<CreateAdsCampaignResponse>({ method: "POST", path: "/ads/campaigns", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * A campaign
   *
   * From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.
   *
   * GET /ads/campaigns/{id}
   */
  getAdsCampaign(id: string | number, params: GetAdsCampaignParams, options?: RequestOptions): APIPromise<GetAdsCampaignResponse> {
    return this._client.request<GetAdsCampaignResponse>({ method: "GET", path: "/ads/campaigns/{id}", query: ["customer_integration", "source", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Updates a campaign
   *
   * Works for any campaign in the account. One created outside Connect enters the database on this write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.
   *
   * PATCH /ads/campaigns/{id}
   */
  updateAdsCampaign(id: string | number, params: UpdateAdsCampaignParams, options?: RequestOptions): APIPromise<UpdateAdsCampaignResponse> {
    return this._client.request<UpdateAdsCampaignResponse>({ method: "PATCH", path: "/ads/campaigns/{id}", query: ["customer_integration"], body: "json", idempotency: "optional", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Deletes a campaign
   *
   * Takes its ad sets and ads with it, in the integration and in the Connect database.
   *
   * DELETE /ads/campaigns/{id}
   */
  deleteAdsCampaign(id: string | number, params: DeleteAdsCampaignParams, options?: RequestOptions): APIPromise<AdsDeleted> {
    return this._client.request<AdsDeleted>({ method: "DELETE", path: "/ads/campaigns/{id}", query: ["customer_integration"], body: null, idempotency: "optional", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Duplicates a campaign
   *
   * Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status: active` activates it once it exists.
   *
   * POST /ads/campaigns/{id}/duplicate
   */
  duplicateCampaign(id: string | number, params: DuplicateCampaignParams, options?: RequestOptions): APIPromise<DuplicateCampaignResponse> {
    return this._client.request<DuplicateCampaignResponse>({ method: "POST", path: "/ads/campaigns/{id}/duplicate", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Duplicates an ad set
   *
   * Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own campaign, without it). Audience, placements, optimization and promoted object come from the source; name, budget and schedule can change. It is created paused; `status: active` activates it once it exists.
   *
   * POST /ads/adsets/{id}/duplicate
   */
  duplicateAdset(id: string | number, params: DuplicateAdsetParams, options?: RequestOptions): APIPromise<DuplicateAdsetResponse> {
    return this._client.request<DuplicateAdsetResponse>({ method: "POST", path: "/ads/adsets/{id}/duplicate", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Lists ad sets
   *
   * Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.
   *
   * GET /ads/adsets
   */
  listAdsAdsets(params: ListAdsAdsetsParams, options?: RequestOptions): APIPromise<ListAdsAdsetsResponse> {
    return this._client.request<ListAdsAdsetsResponse>({ method: "GET", path: "/ads/adsets", query: ["customer_integration", "source", "effective_status", "status", "campaign_id", "include_deleted", "page", "per_page", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listAdsAdsets}, fetching the next page as you iterate. */
  listAdsAdsetsAll(params: ListAdsAdsetsParams, options?: RequestOptions): AsyncIterable<AdsAdset> {
    return paginate<AdsAdset>({"style":"page"}, (page) => this.listAdsAdsets({ ...params, ...page } as ListAdsAdsetsParams, options), params);
  }

  /**
   * Creates an ad set
   *
   * In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.
   *
   * POST /ads/adsets
   */
  createAdsAdset(params: CreateAdsAdsetParams, options?: RequestOptions): APIPromise<CreateAdsAdsetResponse> {
    return this._client.request<CreateAdsAdsetResponse>({ method: "POST", path: "/ads/adsets", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * An ad set
   *
   * From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.
   *
   * GET /ads/adsets/{id}
   */
  getAdsAdset(id: string | number, params: GetAdsAdsetParams, options?: RequestOptions): APIPromise<GetAdsAdsetResponse> {
    return this._client.request<GetAdsAdsetResponse>({ method: "GET", path: "/ads/adsets/{id}", query: ["customer_integration", "source", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Updates an ad set
   *
   * Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.
   *
   * PATCH /ads/adsets/{id}
   */
  updateAdsAdset(id: string | number, params: UpdateAdsAdsetParams, options?: RequestOptions): APIPromise<UpdateAdsAdsetResponse> {
    return this._client.request<UpdateAdsAdsetResponse>({ method: "PATCH", path: "/ads/adsets/{id}", query: ["customer_integration"], body: "json", idempotency: "optional", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Deletes an ad set
   *
   * Takes its ads with it.
   *
   * DELETE /ads/adsets/{id}
   */
  deleteAdsAdset(id: string | number, params: DeleteAdsAdsetParams, options?: RequestOptions): APIPromise<AdsDeleted> {
    return this._client.request<AdsDeleted>({ method: "DELETE", path: "/ads/adsets/{id}", query: ["customer_integration"], body: null, idempotency: "optional", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Lists ads
   *
   * Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.
   *
   * GET /ads
   */
  listAds(params: ListAdsParams, options?: RequestOptions): APIPromise<ListAdsResponse> {
    return this._client.request<ListAdsResponse>({ method: "GET", path: "/ads", query: ["customer_integration", "source", "effective_status", "status", "campaign_id", "adset_id", "include_deleted", "page", "per_page", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listAds}, fetching the next page as you iterate. */
  listAdsAll(params: ListAdsParams, options?: RequestOptions): AsyncIterable<AdsAd> {
    return paginate<AdsAd>({"style":"page"}, (page) => this.listAds({ ...params, ...page } as ListAdsParams, options), params);
  }

  /**
   * Creates an ad and the tree above it
   *
   * A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.
   *
   * POST /ads
   */
  createAds(params: CreateAdsParams, options?: RequestOptions): APIPromise<CreateAdsResponse> {
    return this._client.request<CreateAdsResponse>({ method: "POST", path: "/ads", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Boosts a post
   *
   * The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from the post.
   *
   * POST /ads/boost
   */
  boostAdsPost(params: BoostAdsPostParams, options?: RequestOptions): APIPromise<BoostAdsPostResponse> {
    return this._client.request<BoostAdsPostResponse>({ method: "POST", path: "/ads/boost", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Validates the tree without creating anything
   *
   * The same body as `POST /ads`. The integration validates each level; those that depend on a parent that doesn't exist yet come back `skipped`. Does not record an operation and does not need an `Idempotency-Key`.
   *
   * POST /ads/validate
   */
  validateAds(params: ValidateAdsParams, options?: RequestOptions): APIPromise<AdsValidation> {
    return this._client.request<AdsValidation>({ method: "POST", path: "/ads/validate", query: ["customer_integration"], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * An ad
   *
   * From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.
   *
   * GET /ads/{id}
   */
  getAd(id: string | number, params: GetAdParams, options?: RequestOptions): APIPromise<GetAdResponse> {
    return this._client.request<GetAdResponse>({ method: "GET", path: "/ads/{id}", query: ["customer_integration", "source", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Updates an ad
   *
   * Name, status, and texts. A boosted ad cannot swap its creative (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story version (`asset_feed_creative_not_replaceable`).
   *
   * PATCH /ads/{id}
   */
  updateAd(id: string | number, params: UpdateAdParams, options?: RequestOptions): APIPromise<UpdateAdResponse> {
    return this._client.request<UpdateAdResponse>({ method: "PATCH", path: "/ads/{id}", query: ["customer_integration"], body: "json", idempotency: "optional", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Deletes an ad
   *
   * The ad set and campaign remain.
   *
   * DELETE /ads/{id}
   */
  deleteAd(id: string | number, params: DeleteAdParams, options?: RequestOptions): APIPromise<AdsDeleted> {
    return this._client.request<AdsDeleted>({ method: "DELETE", path: "/ads/{id}", query: ["customer_integration"], body: null, idempotency: "optional", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Duplicates an ad
   *
   * The copy is always created paused, in the same ad set.
   *
   * POST /ads/{id}/duplicate
   */
  duplicateAd(id: string | number, params: DuplicateAdParams, options?: RequestOptions): APIPromise<DuplicateAdResponse> {
    return this._client.request<DuplicateAdResponse>({ method: "POST", path: "/ads/{id}/duplicate", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * The pages the connection manages
   *
   * Each page includes the Instagram account linked to it, which is what an ad needs to publish through both.
   *
   * GET /ads/facebook_ads/pages
   */
  listAdsPages(params: ListAdsPagesParams, options?: RequestOptions): APIPromise<ListAdsPagesResponse> {
    return this._client.request<ListAdsPagesResponse>({ method: "GET", path: "/ads/facebook_ads/pages", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The ad account's Instagram accounts
   *
   * The accounts this ad account can use to publish.
   *
   * GET /ads/facebook_ads/instagram-accounts
   */
  listAdsInstagramAccounts(params: ListAdsInstagramAccountsParams, options?: RequestOptions): APIPromise<ListAdsInstagramAccountsResponse> {
    return this._client.request<ListAdsInstagramAccountsResponse>({ method: "GET", path: "/ads/facebook_ads/instagram-accounts", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The organic content that can be boosted
   *
   * Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts. With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.
   *
   * GET /ads/facebook_ads/posts
   */
  listAdsPosts(params: ListAdsPostsParams, options?: RequestOptions): APIPromise<ListAdsPostsResponse> {
    return this._client.request<ListAdsPostsResponse>({ method: "GET", path: "/ads/facebook_ads/posts", query: ["customer_integration", "source", "instagram_account_id", "page_id", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The ad account's image or video library
   *
   * The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or `id`). Deleted images are left out.
   *
   * GET /ads/facebook_ads/library
   */
  listAdsCreativeLibrary(params: ListAdsCreativeLibraryParams, options?: RequestOptions): APIPromise<ListAdsCreativeLibraryResponse> {
    return this._client.request<ListAdsCreativeLibraryResponse>({ method: "GET", path: "/ads/facebook_ads/library", query: ["customer_integration", "type", "after", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listAdsCreativeLibrary}, fetching the next page as you iterate. */
  listAdsCreativeLibraryAll(params: ListAdsCreativeLibraryParams, options?: RequestOptions): AsyncIterable<CreativeLibraryItem> {
    return paginate<CreativeLibraryItem>({"style":"cursor","param":"after","items":"data","next":["paging","after"]}, (page) => this.listAdsCreativeLibrary({ ...params, ...page } as ListAdsCreativeLibraryParams, options), params);
  }

  /**
   * The ad account's pixels
   *
   * A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for conversion.
   *
   * GET /ads/facebook_ads/pixels
   */
  listAdsPixels(params: ListAdsPixelsParams, options?: RequestOptions): APIPromise<ListAdsPixelsResponse> {
    return this._client.request<ListAdsPixelsResponse>({ method: "GET", path: "/ads/facebook_ads/pixels", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The events a pixel has recorded
   *
   * Count over the last **90 days**, the window the integration uses so rare events don't disappear.
   *
   * GET /ads/facebook_ads/pixels/{id}/events
   */
  listAdsPixelEvents(id: string | number, params: ListAdsPixelEventsParams, options?: RequestOptions): APIPromise<ListAdsPixelEventsResponse> {
    return this._client.request<ListAdsPixelEventsResponse>({ method: "GET", path: "/ads/facebook_ads/pixels/{id}/events", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Delivers a file to the ad account
   *
   * Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per account and reuse it in as many ads as you want: that's how a creative with a feed version and a story version references each file. The image is ready immediately; the video starts as `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect stores nothing: store the `hash` or the `id` yourself.
   *
   * POST /ads/facebook_ads/media
   */
  deliverAdsMedia(params: DeliverAdsMediaParams, options?: RequestOptions): APIPromise<DeliverAdsMediaResponse> {
    return this._client.request<DeliverAdsMediaResponse>({ method: "POST", path: "/ads/facebook_ads/media", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The processing of a delivered video
   *
   * Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id` is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame chosen by the network, used as the ad's thumbnail.
   *
   * GET /ads/facebook_ads/videos/{id}
   */
  showAdsVideo(id: string | number, params: ShowAdsVideoParams, options?: RequestOptions): APIPromise<ShowAdsVideoResponse> {
    return this._client.request<ShowAdsVideoResponse>({ method: "GET", path: "/ads/facebook_ads/videos/{id}", query: ["customer_integration"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Delivers a file to the Google Ads account
   *
   * Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`, `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}` says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and has to finish within 60 seconds; for a large file, put it on YouTube and send its address.
   *
   * POST /ads/google_adwords/media
   */
  deliverGoogleAdsMedia(params: DeliverGoogleAdsMediaParams, options?: RequestOptions): APIPromise<DeliverGoogleAdsMediaResponse> {
    return this._client.request<DeliverGoogleAdsMediaResponse>({ method: "POST", path: "/ads/google_adwords/media", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The processing of a video uploaded to Google Ads
   *
   * Only answers for videos this account received via `POST /ads/google_adwords/media`; any other `id` is `404`. Once `ready`, name the video in ads by `asset_id`.
   *
   * GET /ads/google_adwords/videos/{id}
   */
  showGoogleAdsVideo(id: string | number, params: ShowGoogleAdsVideoParams, options?: RequestOptions): APIPromise<ShowGoogleAdsVideoResponse> {
    return this._client.request<ShowGoogleAdsVideoResponse>({ method: "GET", path: "/ads/google_adwords/videos/{id}", query: ["customer_integration"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * The account's custom conversions
   *
   * A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.
   *
   * GET /ads/facebook_ads/custom-conversions
   */
  listAdsCustomConversions(params: ListAdsCustomConversionsParams, options?: RequestOptions): APIPromise<ListAdsCustomConversionsResponse> {
    return this._client.request<ListAdsCustomConversionsResponse>({ method: "GET", path: "/ads/facebook_ads/custom-conversions", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Creates a custom conversion
   *
   * Defines a custom conversion by the rule that triggers it. The created conversion appears in the next listing without `refresh`.
   *
   * POST /ads/facebook_ads/custom-conversions
   */
  createAdsCustomConversion(params: CreateAdsCustomConversionParams, options?: RequestOptions): APIPromise<CreateAdsCustomConversionResponse> {
    return this._client.request<CreateAdsCustomConversionResponse>({ method: "POST", path: "/ads/facebook_ads/custom-conversions", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The account's custom audiences
   *
   * Read-only. Creating audiences and uploading user lists are not part of this version.
   *
   * GET /ads/audiences
   */
  listAdsAudiences(params: ListAdsAudiencesParams, options?: RequestOptions): APIPromise<ListAdsAudiencesResponse> {
    return this._client.request<ListAdsAudiencesResponse>({ method: "GET", path: "/ads/audiences", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Searches interests, places, and behaviors
   *
   * Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out of "the merchant has to already know the id".**
   *
   * GET /ads/targeting/search
   */
  searchAdsTargeting(params: SearchAdsTargetingParams, options?: RequestOptions): APIPromise<SearchAdsTargetingResponse> {
    return this._client.request<SearchAdsTargetingResponse>({ method: "GET", path: "/ads/targeting/search", query: ["customer_integration", "type", "q", "country_code", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The Google Ads account's image or YouTube video library
   *
   * The images or YouTube videos already in the Google Ads account, newest first, with the `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).
   *
   * GET /ads/google_adwords/library
   */
  listGoogleAdsCreativeLibrary(params: ListGoogleAdsCreativeLibraryParams, options?: RequestOptions): APIPromise<ListGoogleAdsCreativeLibraryResponse> {
    return this._client.request<ListGoogleAdsCreativeLibraryResponse>({ method: "GET", path: "/ads/google_adwords/library", query: ["customer_integration", "type", "after", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listGoogleAdsCreativeLibrary}, fetching the next page as you iterate. */
  listGoogleAdsCreativeLibraryAll(params: ListGoogleAdsCreativeLibraryParams, options?: RequestOptions): AsyncIterable<CreativeLibraryItem> {
    return paginate<CreativeLibraryItem>({"style":"cursor","param":"after","items":"data","next":["paging","after"]}, (page) => this.listGoogleAdsCreativeLibrary({ ...params, ...page } as ListGoogleAdsCreativeLibraryParams, options), params);
  }

  /**
   * The Google Ads account's conversion actions
   *
   * The enabled conversion actions of the account. Only on a Google Ads connection; any other answers `422 ads_unsupported_operation`.
   *
   * GET /ads/google_adwords/conversion-actions
   */
  listGoogleAdsConversionActions(params: ListGoogleAdsConversionActionsParams, options?: RequestOptions): APIPromise<ListGoogleAdsConversionActionsResponse> {
    return this._client.request<ListGoogleAdsConversionActionsResponse>({ method: "GET", path: "/ads/google_adwords/conversion-actions", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Delivers an image or a video to the Pinterest Ads account
   *
   * Pinterest ads promote a Pin.
   *
   * POST /ads/pinterest_ads/media
   */
  deliverPinterestAdsMedia(params: DeliverPinterestAdsMediaParams, options?: RequestOptions): APIPromise<DeliverPinterestAdsMediaResponse> {
    return this._client.request<DeliverPinterestAdsMediaResponse>({ method: "POST", path: "/ads/pinterest_ads/media", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The Pins of the Pinterest Ads account
   *
   * The standard image or video Pins of the account's owner (`type`), which ads promote, with the `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in seconds, and no `url`.
   *
   * GET /ads/pinterest_ads/library
   */
  listPinterestAdsCreativeLibrary(params: ListPinterestAdsCreativeLibraryParams, options?: RequestOptions): APIPromise<ListPinterestAdsCreativeLibraryResponse> {
    return this._client.request<ListPinterestAdsCreativeLibraryResponse>({ method: "GET", path: "/ads/pinterest_ads/library", query: ["customer_integration", "type", "after", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listPinterestAdsCreativeLibrary}, fetching the next page as you iterate. */
  listPinterestAdsCreativeLibraryAll(params: ListPinterestAdsCreativeLibraryParams, options?: RequestOptions): AsyncIterable<CreativeLibraryItem> {
    return paginate<CreativeLibraryItem>({"style":"cursor","param":"after","items":"data","next":["paging","after"]}, (page) => this.listPinterestAdsCreativeLibrary({ ...params, ...page } as ListPinterestAdsCreativeLibraryParams, options), params);
  }

  /**
   * The processing of a video delivered to Pinterest Ads
   *
   * Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so `thumbnail_url` is `null`.
   *
   * GET /ads/pinterest_ads/videos/{id}
   */
  showPinterestAdsVideo(id: string | number, params: ShowPinterestAdsVideoParams, options?: RequestOptions): APIPromise<ShowPinterestAdsVideoResponse> {
    return this._client.request<ShowPinterestAdsVideoResponse>({ method: "GET", path: "/ads/pinterest_ads/videos/{id}", query: ["customer_integration"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * Delivers an image or a video to the LinkedIn Ads account
   *
   * Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library, owned by the organization the account advertises for. The connected member needs a role on that page (Administrator or Sponsored Content Poster), or it answers `422 organization_role_required`.
   *
   * POST /ads/linkedin_ads/media
   */
  deliverLinkedInAdsMedia(params: DeliverLinkedInAdsMediaParams, options?: RequestOptions): APIPromise<DeliverLinkedInAdsMediaResponse> {
    return this._client.request<DeliverLinkedInAdsMediaResponse>({ method: "POST", path: "/ads/linkedin_ads/media", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The processing of a video delivered to LinkedIn Ads
   *
   * Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id` is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.
   *
   * GET /ads/linkedin_ads/videos/{id}
   */
  showLinkedInAdsVideo(id: string | number, params: ShowLinkedInAdsVideoParams, options?: RequestOptions): APIPromise<ShowLinkedInAdsVideoResponse> {
    return this._client.request<ShowLinkedInAdsVideoResponse>({ method: "GET", path: "/ads/linkedin_ads/videos/{id}", query: ["customer_integration"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * The LinkedIn Ads account's image or video library
   *
   * The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn` or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).
   *
   * GET /ads/linkedin_ads/library
   */
  listLinkedInAdsCreativeLibrary(params: ListLinkedInAdsCreativeLibraryParams, options?: RequestOptions): APIPromise<ListLinkedInAdsCreativeLibraryResponse> {
    return this._client.request<ListLinkedInAdsCreativeLibraryResponse>({ method: "GET", path: "/ads/linkedin_ads/library", query: ["customer_integration", "type", "after", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listLinkedInAdsCreativeLibrary}, fetching the next page as you iterate. */
  listLinkedInAdsCreativeLibraryAll(params: ListLinkedInAdsCreativeLibraryParams, options?: RequestOptions): AsyncIterable<CreativeLibraryItem> {
    return paginate<CreativeLibraryItem>({"style":"cursor","param":"after","items":"data","next":["paging","after"]}, (page) => this.listLinkedInAdsCreativeLibrary({ ...params, ...page } as ListLinkedInAdsCreativeLibraryParams, options), params);
  }

  /**
   * The organizations the LinkedIn Ads connection can publish ads as
   *
   * The LinkedIn organizations (company pages) the connected member administers or posts sponsored content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the page, so the member needs one of these roles on it: the page the ad account advertises for is left out when the member has none, and using it answers `422 organization_role_required`. Only on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.
   *
   * GET /ads/linkedin_ads/organizations
   */
  listLinkedInAdsOrganizations(params: ListLinkedInAdsOrganizationsParams, options?: RequestOptions): APIPromise<ListLinkedInAdsOrganizationsResponse> {
    return this._client.request<ListLinkedInAdsOrganizationsResponse>({ method: "GET", path: "/ads/linkedin_ads/organizations", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Delivers a file to the TikTok Ads account
   *
   * Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says `ready`; TikTok usually takes from 30 seconds to 5 minutes.
   *
   * POST /ads/tiktok_ads/media
   */
  deliverTikTokAdsMedia(params: DeliverTikTokAdsMediaParams, options?: RequestOptions): APIPromise<DeliverTikTokAdsMediaResponse> {
    return this._client.request<DeliverTikTokAdsMediaResponse>({ method: "POST", path: "/ads/tiktok_ads/media", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The processing of a video delivered to TikTok Ads
   *
   * Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id` is `404`. Once `ready`, name the video in ads by this `id`.
   *
   * GET /ads/tiktok_ads/videos/{id}
   */
  showTikTokAdsVideo(id: string | number, params: ShowTikTokAdsVideoParams, options?: RequestOptions): APIPromise<ShowTikTokAdsVideoResponse> {
    return this._client.request<ShowTikTokAdsVideoResponse>({ method: "GET", path: "/ads/tiktok_ads/videos/{id}", query: ["customer_integration"], body: null, idempotency: null, auth: true, customerToken: true }, { "id": id }, params, options);
  }

  /**
   * The TikTok Ads account's image or video library
   *
   * The images or videos already in the TikTok Ads account, newest first, with the `image_id` or `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).
   *
   * GET /ads/tiktok_ads/library
   */
  listTikTokAdsCreativeLibrary(params: ListTikTokAdsCreativeLibraryParams, options?: RequestOptions): APIPromise<ListTikTokAdsCreativeLibraryResponse> {
    return this._client.request<ListTikTokAdsCreativeLibraryResponse>({ method: "GET", path: "/ads/tiktok_ads/library", query: ["customer_integration", "type", "after", "limit", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listTikTokAdsCreativeLibrary}, fetching the next page as you iterate. */
  listTikTokAdsCreativeLibraryAll(params: ListTikTokAdsCreativeLibraryParams, options?: RequestOptions): AsyncIterable<CreativeLibraryItem> {
    return paginate<CreativeLibraryItem>({"style":"cursor","param":"after","items":"data","next":["paging","after"]}, (page) => this.listTikTokAdsCreativeLibrary({ ...params, ...page } as ListTikTokAdsCreativeLibraryParams, options), params);
  }

  /**
   * The TikTok Ads account's identities
   *
   * The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.
   *
   * GET /ads/tiktok_ads/identities
   */
  listTikTokAdsIdentities(params: ListTikTokAdsIdentitiesParams, options?: RequestOptions): APIPromise<ListTikTokAdsIdentitiesResponse> {
    return this._client.request<ListTikTokAdsIdentitiesResponse>({ method: "GET", path: "/ads/tiktok_ads/identities", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Delivers an image to the ChatGPT Ads account
   *
   * Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422 ads_unsupported_operation`.
   *
   * POST /ads/chatgpt_ads/media
   */
  deliverChatgptAdsMedia(params: DeliverChatgptAdsMediaParams, options?: RequestOptions): APIPromise<AdsChatgptMediaResponse> {
    return this._client.request<AdsChatgptMediaResponse>({ method: "POST", path: "/ads/chatgpt_ads/media", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The ChatGPT Ads ad account
   *
   * The account the connection's key belongs to: its currency, time zone, status and the review of its brand. **Check `review.status` before activating anything:** an account whose brand is still `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while it is `rejected` or the account is suspended.
   *
   * GET /ads/chatgpt_ads/account
   */
  getChatgptAdsAccount(params: GetChatgptAdsAccountParams, options?: RequestOptions): APIPromise<GetChatgptAdsAccountResponse> {
    return this._client.request<GetChatgptAdsAccountResponse>({ method: "GET", path: "/ads/chatgpt_ads/account", query: ["customer_integration", "refresh"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }
}

/** Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok. */
export class Posts extends APIResource {
  /**
   * Lists the posts of all your customers
   *
   * Your account overview: the posts of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters combine.
   *
   * GET /merchants/posts
   */
  listMerchantPosts(params?: ListMerchantPostsParams, options?: RequestOptions): APIPromise<ListMerchantPostsResponse> {
    return this._client.request<ListMerchantPostsResponse>({ method: "GET", path: "/merchants/posts", query: ["customer", "customer_integration", "external_reference", "status", "per_page", "page"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listMerchantPosts}, fetching the next page as you iterate. */
  listMerchantPostsAll(params?: ListMerchantPostsParams, options?: RequestOptions): AsyncIterable<PostsPost> {
    return paginate<PostsPost>({"style":"page"}, (page) => this.listMerchantPosts({ ...params, ...page } as ListMerchantPostsParams, options), params);
  }

  /**
   * Lists the customer's posts
   *
   * All of the customer's posts, most recent first. Filters are optional and combine.
   *
   * GET /posts
   */
  listPosts(params?: ListPostsParams, options?: RequestOptions): APIPromise<ListPostsResponse> {
    return this._client.request<ListPostsResponse>({ method: "GET", path: "/posts", query: ["customer_integration", "external_reference", "status", "per_page", "page"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listPosts}, fetching the next page as you iterate. */
  listPostsAll(params?: ListPostsParams, options?: RequestOptions): AsyncIterable<PostsPost> {
    return paginate<PostsPost>({"style":"page"}, (page) => this.listPosts({ ...params, ...page } as ListPostsParams, options), params);
  }

  /**
   * Publishes a post
   *
   * Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it via `GET /posts/{uuid}`.
   *
   * POST /posts
   */
  createPost(params: CreatePostParams, options?: RequestOptions): APIPromise<CreatePostResponse> {
    return this._client.request<CreatePostResponse>({ method: "POST", path: "/posts", query: ["customer_integration"], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * A post and its publishing status
   *
   * `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or `failed` (with `publishing.error`).
   *
   * GET /posts/{uuid}
   */
  showPost(uuid: string | number, options?: RequestOptions): APIPromise<ShowPostResponse> {
    return this._client.request<ShowPostResponse>({ method: "GET", path: "/posts/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * The Pinterest account's boards
   *
   * Read live from the network, all pages.
   *
   * GET /posts/pinterest/boards
   */
  listPinterestBoards(params?: ListPinterestBoardsParams, options?: RequestOptions): APIPromise<ListPinterestBoardsResponse> {
    return this._client.request<ListPinterestBoardsResponse>({ method: "GET", path: "/posts/pinterest/boards", query: ["customer_integration", "source_name"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Creates a board in the Pinterest account
   *
   * Creates it on the network and returns the board, without storing anything in Connect.
   *
   * POST /posts/pinterest/boards
   */
  createPinterestBoard(params: CreatePinterestBoardParams, options?: RequestOptions): APIPromise<CreatePinterestBoardResponse> {
    return this._client.request<CreatePinterestBoardResponse>({ method: "POST", path: "/posts/pinterest/boards", query: ["customer_integration"], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * A board's sections
   *
   * Read live from the network.
   *
   * GET /posts/pinterest/boards/{board_id}/sections
   */
  listPinterestBoardSections(boardId: string | number, params?: ListPinterestBoardSectionsParams, options?: RequestOptions): APIPromise<ListPinterestBoardSectionsResponse> {
    return this._client.request<ListPinterestBoardSectionsResponse>({ method: "GET", path: "/posts/pinterest/boards/{board_id}/sections", query: ["customer_integration", "source_name"], body: null, idempotency: null, auth: true, customerToken: true }, { "board_id": boardId }, params, options);
  }

  /**
   * Creates a section in a board
   *
   * Creates it on the network and returns the section, without storing anything in Connect.
   *
   * POST /posts/pinterest/boards/{board_id}/sections
   */
  createPinterestBoardSection(boardId: string | number, params: CreatePinterestBoardSectionParams, options?: RequestOptions): APIPromise<CreatePinterestBoardSectionResponse> {
    return this._client.request<CreatePinterestBoardSectionResponse>({ method: "POST", path: "/posts/pinterest/boards/{board_id}/sections", query: ["customer_integration"], body: "json", idempotency: null, auth: true, customerToken: true }, { "board_id": boardId }, params, options);
  }

  /**
   * Licensed music for an Instagram Reel
   *
   * Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of `POST /posts`. Only licensed music, never original sounds, which Instagram drops when publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.
   *
   * GET /posts/instagram/audios
   */
  listInstagramAudios(params?: ListInstagramAudiosParams, options?: RequestOptions): APIPromise<ListInstagramAudiosResponse> {
    return this._client.request<ListInstagramAudiosResponse>({ method: "GET", path: "/posts/instagram/audios", query: ["customer_integration", "source_name", "search", "after"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listInstagramAudios}, fetching the next page as you iterate. */
  listInstagramAudiosAll(params?: ListInstagramAudiosParams, options?: RequestOptions): AsyncIterable<ListInstagramAudiosResponseAudiosItem> {
    return paginate<ListInstagramAudiosResponseAudiosItem>({"style":"cursor","param":"after","items":"audios","next":["next_cursor"]}, (page) => this.listInstagramAudios({ ...params, ...page } as ListInstagramAudiosParams, options), params);
  }

  /**
   * The categories a YouTube video accepts
   *
   * Only assignable categories. Cached by region and language.
   *
   * GET /posts/youtube/categories
   */
  listYouTubeCategories(params?: ListYouTubeCategoriesParams, options?: RequestOptions): APIPromise<ListYouTubeCategoriesResponse> {
    return this._client.request<ListYouTubeCategoriesResponse>({ method: "GET", path: "/posts/youtube/categories", query: ["customer_integration", "source_name", "region_code", "hl"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * What a TikTok account allows to post
   *
   * Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when publishing. With `customer_integration`, the connection must be of the `integration_slug` in the path.
   *
   * GET /posts/{integration_slug}/creator-info
   */
  getTikTokCreatorInfo(integrationSlug: string | number, params?: GetTikTokCreatorInfoParams, options?: RequestOptions): APIPromise<GetTikTokCreatorInfoResponse> {
    return this._client.request<GetTikTokCreatorInfoResponse>({ method: "GET", path: "/posts/{integration_slug}/creator-info", query: ["customer_integration", "source_name"], body: null, idempotency: null, auth: true, customerToken: true }, { "integration_slug": integrationSlug }, params, options);
  }

  /**
   * The music a TikTok Business video can use
   *
   * The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists them. The `music_sound_id` of `POST /posts` is the track's `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.
   *
   * GET /posts/tiktok_business/music
   */
  listTikTokBusinessMusic(params?: ListTikTokBusinessMusicParams, options?: RequestOptions): APIPromise<ListTikTokBusinessMusicResponse> {
    return this._client.request<ListTikTokBusinessMusicResponse>({ method: "GET", path: "/posts/tiktok_business/music", query: ["customer_integration", "source_name", "genre", "country_code", "date_range"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }
}

/** Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish it. */
export class Media extends APIResource {
  /**
   * Lists the customer's media
   *
   * Media still valid, most recent first.
   *
   * GET /media
   */
  listMedia(params?: ListMediaParams, options?: RequestOptions): APIPromise<ListMediaResponse> {
    return this._client.request<ListMediaResponse>({ method: "GET", path: "/media", query: ["status", "per_page", "page"], body: null, idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /** Every item of {@link listMedia}, fetching the next page as you iterate. */
  listMediaAll(params?: ListMediaParams, options?: RequestOptions): AsyncIterable<MediaMedia> {
    return paginate<MediaMedia>({"style":"page"}, (page) => this.listMedia({ ...params, ...page } as ListMediaParams, options), params);
  }

  /**
   * Uploads a file of up to 8 MB
   *
   * The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds `201` with the ready media and the `url`.
   *
   * POST /media
   */
  createMedia(params: CreateMediaParams, options?: RequestOptions): APIPromise<CreateMediaResponse> {
    return this._client.request<CreateMediaResponse>({ method: "POST", path: "/media", query: [], body: "multipart", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * Opens an upload of a file in parts
   *
   * For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the size of each part and how many there are. Send each part via `PUT /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before `upload.expires_at`.
   *
   * POST /media/uploads
   */
  openMediaUpload(params: OpenMediaUploadParams, options?: RequestOptions): APIPromise<OpenMediaUploadResponse> {
    return this._client.request<OpenMediaUploadResponse>({ method: "POST", path: "/media/uploads", query: [], body: "json", idempotency: "required", auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * The status of an upload in parts
   *
   * `received_parts` says which parts have already arrived, so you can resume an interrupted upload without sending everything again.
   *
   * GET /media/uploads/{uuid}
   */
  showMediaUpload(uuid: string | number, options?: RequestOptions): APIPromise<ShowMediaUploadResponse> {
    return this._client.request<ShowMediaUploadResponse>({ method: "GET", path: "/media/uploads/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Uploads one part of the file
   *
   * The body is the raw content of the part (`application/octet-stream`), with exactly `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is read from it, and an unaccepted type is refused before anything is stored. After part 1, the others can go in any order and concurrently. Resending a part replaces the previous one. `Content-Length` is required and must be the exact part size: it is checked before the body is read. An image is at most 30 MB.
   *
   * PUT /media/uploads/{uuid}/parts/{part}
   */
  putMediaUploadPart(uuid: string | number, part: string | number, data: Uploadable, options?: RequestOptions): APIPromise<void> {
    return this._client.request<void>({ method: "PUT", path: "/media/uploads/{uuid}/parts/{part}", query: [], body: "binary", idempotency: null, auth: true, customerToken: true }, { "uuid": uuid, "part": part }, undefined, options, data);
  }

  /**
   * Assembles the parts and makes the media ready
   *
   * Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`: completing again responds `200` with the same media. Before it becomes ready, the whole file is checked: an image must end where its format says, and a video must be a sequence of MP4/MOV boxes from the first to the last byte. A file that fails is deleted and responds `422 media_content_invalid`.
   *
   * POST /media/uploads/{uuid}/complete
   */
  completeMediaUpload(uuid: string | number, options?: RequestOptions): APIPromise<CompleteMediaUploadResponse> {
    return this._client.request<CompleteMediaUploadResponse>({ method: "POST", path: "/media/uploads/{uuid}/complete", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * A media item and its URL
   *
   * One of the customer's media items. The `url` is the same on every read, until `expires_at`. Media that has already expired responds `404`.
   *
   * GET /media/{uuid}
   */
  showMedia(uuid: string | number, options?: RequestOptions): APIPromise<ShowMediaResponse> {
    return this._client.request<ShowMediaResponse>({ method: "GET", path: "/media/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Lists the media of all your customers
   *
   * Your account overview: the still-valid media of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` narrows the list.
   *
   * GET /merchants/media
   */
  listMerchantMedia(params?: ListMerchantMediaParams, options?: RequestOptions): APIPromise<ListMerchantMediaResponse> {
    return this._client.request<ListMerchantMediaResponse>({ method: "GET", path: "/merchants/media", query: ["customer", "status", "per_page", "page"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listMerchantMedia}, fetching the next page as you iterate. */
  listMerchantMediaAll(params?: ListMerchantMediaParams, options?: RequestOptions): AsyncIterable<MediaMedia> {
    return paginate<MediaMedia>({"style":"page"}, (page) => this.listMerchantMedia({ ...params, ...page } as ListMerchantMediaParams, options), params);
  }
}

/** Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`. */
export class Webhooks extends WebhookHelpers {
  /**
   * Lists your webhook endpoints
   *
   * The addresses your account has registered, with the health status of each. An endpoint belongs to the account, not the customer: it receives events from all your customers. Also included: the events your account can subscribe to and the endpoint limit.
   *
   * GET /webhooks/endpoints
   */
  listWebhookEndpoints(options?: RequestOptions): APIPromise<ListWebhookEndpointsResponse> {
    return this._client.request<ListWebhookEndpointsResponse>({ method: "GET", path: "/webhooks/endpoints", query: [], body: null, idempotency: null, auth: true, customerToken: false }, {}, undefined, options);
  }

  /**
   * Registers a webhook endpoint
   *
   * Starts delivering the chosen events to the given address. The response includes the `secret` that signs deliveries, and this is the only time it appears: store it. If you lose it, generate another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is refused with 422 and `error_code: validation_error`.
   *
   * POST /webhooks/endpoints
   */
  createWebhookEndpoint(params: CreateWebhookEndpointParams, options?: RequestOptions): APIPromise<CreateWebhookEndpointResponse> {
    return this._client.request<CreateWebhookEndpointResponse>({ method: "POST", path: "/webhooks/endpoints", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /**
   * Shows a webhook endpoint
   *
   * The endpoint and its health status. This is where you see whether it was disabled due to failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes back in this response.
   *
   * GET /webhooks/endpoints/{uuid}
   */
  getWebhookEndpoint(uuid: string | number, options?: RequestOptions): APIPromise<GetWebhookEndpointResponse> {
    return this._client.request<GetWebhookEndpointResponse>({ method: "GET", path: "/webhooks/endpoints/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Changes a webhook endpoint
   *
   * Changes the address, events, or description, or turns the endpoint on and off. `active: false` stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure count, but does not resend what was lost while it was off.
   *
   * PUT /webhooks/endpoints/{uuid}
   */
  updateWebhookEndpoint(uuid: string | number, params: UpdateWebhookEndpointParams, options?: RequestOptions): APIPromise<UpdateWebhookEndpointResponse> {
    return this._client.request<UpdateWebhookEndpointResponse>({ method: "PUT", path: "/webhooks/endpoints/{uuid}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, params, options);
  }

  /**
   * Removes a webhook endpoint
   *
   * Stops delivering to this address immediately, including scheduled attempts.
   *
   * DELETE /webhooks/endpoints/{uuid}
   */
  deleteWebhookEndpoint(uuid: string | number, options?: RequestOptions): APIPromise<DeleteWebhookEndpointResponse> {
    return this._client.request<DeleteWebhookEndpointResponse>({ method: "DELETE", path: "/webhooks/endpoints/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Generates a new secret
   *
   * Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period each delivery carries two `v1` signatures in the header, one per secret, so you can switch without losing events. The response is the only one that includes the new secret.
   *
   * POST /webhooks/endpoints/{uuid}/rotate-secret
   */
  rotateWebhookEndpointSecret(uuid: string | number, options?: RequestOptions): APIPromise<RotateWebhookEndpointSecretResponse> {
    return this._client.request<RotateWebhookEndpointSecretResponse>({ method: "POST", path: "/webhooks/endpoints/{uuid}/rotate-secret", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Sends a test event
   *
   * Sends now, and waits for the response, the most recent event in your account of the first type the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The response shows what your address returned. Limit of 10 tests per minute.
   *
   * POST /webhooks/endpoints/{uuid}/test
   */
  testWebhookEndpoint(uuid: string | number, options?: RequestOptions): APIPromise<TestWebhookEndpointResponse> {
    return this._client.request<TestWebhookEndpointResponse>({ method: "POST", path: "/webhooks/endpoints/{uuid}/test", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Lists the latest deliveries
   *
   * The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with increasing `attempt`. History is kept for 30 days.
   *
   * GET /webhooks/endpoints/{uuid}/deliveries
   */
  listWebhookDeliveries(uuid: string | number, options?: RequestOptions): APIPromise<ListWebhookDeliveriesResponse> {
    return this._client.request<ListWebhookDeliveriesResponse>({ method: "GET", path: "/webhooks/endpoints/{uuid}/deliveries", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Resends a delivery that exhausted its attempts
   *
   * Restarts the full attempt cycle for an event. Only the event's most recent attempt can be resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422, including when the event already has a cycle in progress. Sending happens in the background: track it through the deliveries list.
   *
   * POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
   */
  redeliverWebhookDelivery(uuid: string | number, delivery: string | number, options?: RequestOptions): APIPromise<RedeliverWebhookDeliveryResponse> {
    return this._client.request<RedeliverWebhookDeliveryResponse>({ method: "POST", path: "/webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid, "delivery": delivery }, undefined, options);
  }

  /**
   * Lists your webhooks
   *
   * The addresses your account has registered to receive events. A webhook belongs to the account, not the customer: a single address receives events from all your customers.
   *
   * GET /webhook-subscriptions
   *
   * @deprecated
   */
  listWebhookSubscriptions(params?: ListWebhookSubscriptionsParams, options?: RequestOptions): APIPromise<ListWebhookSubscriptionsResponse> {
    return this._client.request<ListWebhookSubscriptionsResponse>({ method: "GET", path: "/webhook-subscriptions", query: ["per_page"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /**
   * Registers a webhook
   *
   * Starts delivering the chosen events to the given address. Deliveries are signed: verify the signature before trusting the body.
   *
   * POST /webhook-subscriptions
   *
   * @deprecated
   */
  createWebhookSubscription(params: CreateWebhookSubscriptionParams, options?: RequestOptions): APIPromise<CreateWebhookSubscriptionResponse> {
    return this._client.request<CreateWebhookSubscriptionResponse>({ method: "POST", path: "/webhook-subscriptions", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /**
   * Shows a webhook
   *
   * A registration in your account.
   *
   * GET /webhook-subscriptions/{id}
   *
   * @deprecated
   */
  getWebhookSubscription(id: string | number, options?: RequestOptions): APIPromise<GetWebhookSubscriptionResponse> {
    return this._client.request<GetWebhookSubscriptionResponse>({ method: "GET", path: "/webhook-subscriptions/{id}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "id": id }, undefined, options);
  }

  /**
   * Updates a webhook
   *
   * Send only what changes. `PATCH` does the same.
   *
   * PUT /webhook-subscriptions/{id}
   *
   * @deprecated
   */
  updateWebhookSubscription(id: string | number, params: UpdateWebhookSubscriptionParams, options?: RequestOptions): APIPromise<UpdateWebhookSubscriptionResponse> {
    return this._client.request<UpdateWebhookSubscriptionResponse>({ method: "PUT", path: "/webhook-subscriptions/{id}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "id": id }, params, options);
  }

  /**
   * Updates a webhook
   *
   * Identical to `PUT` on this same route.
   *
   * PATCH /webhook-subscriptions/{id}
   *
   * @deprecated
   */
  patchWebhookSubscription(id: string | number, params: PatchWebhookSubscriptionParams, options?: RequestOptions): APIPromise<PatchWebhookSubscriptionResponse> {
    return this._client.request<PatchWebhookSubscriptionResponse>({ method: "PATCH", path: "/webhook-subscriptions/{id}", query: [], body: "json", idempotency: null, auth: true, customerToken: false }, { "id": id }, params, options);
  }

  /**
   * Removes a webhook
   *
   * Stops delivering to this address. Events already delivered are not affected.
   *
   * DELETE /webhook-subscriptions/{id}
   *
   * @deprecated
   */
  deleteWebhookSubscription(id: string | number, options?: RequestOptions): APIPromise<SuccessMessage> {
    return this._client.request<SuccessMessage>({ method: "DELETE", path: "/webhook-subscriptions/{id}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "id": id }, undefined, options);
  }
}

/** Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode has no Reportei app: it only connects through the merchant's OAuth app, registered beforehand at `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` route, with the toolkit slug in place of the `integration_slug`); without that registration, an OAuth-only toolkit refuses the ses… */
export class Toolkits extends APIResource {
  /**
   * The toolkit catalog
   *
   * The apps Connect reaches via toolkit: each is described by a spec and executed by a generic engine, without the depth of a `GET /integrations` platform. The apps are the same for every merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say what your account can connect right now.
   *
   * GET /toolkits
   */
  listToolkits(params?: ListToolkitsParams, options?: RequestOptions): APIPromise<ListToolkitsResponse> {
    return this._client.request<ListToolkitsResponse>({ method: "GET", path: "/toolkits", query: ["category", "search", "ready"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /**
   * A toolkit
   *
   * The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the customer, and the host variables (`base_url_params`) the customer fills in when connecting, such as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app and the `callback_url` to register in it.
   *
   * GET /toolkits/{toolkit_slug}
   */
  getToolkit(toolkitSlug: string | number, options?: RequestOptions): APIPromise<GetToolkitResponse> {
    return this._client.request<GetToolkitResponse>({ method: "GET", path: "/toolkits/{toolkit_slug}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "toolkit_slug": toolkitSlug }, undefined, options);
  }

  /**
   * A toolkit's tools
   *
   * What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution receives and `output` the JSON Schema of what the app answers: they are what you hand to an agent so it can pick the tool, fill in the call and read the result. `access` says what the tool does to the account, whatever its `method`; `recommended` marks the ones to start with and `deprecated` the ones the app is retiring.
   *
   * GET /toolkits/{toolkit_slug}/tools
   */
  listToolkitTools(toolkitSlug: string | number, params?: ListToolkitToolsParams, options?: RequestOptions): APIPromise<ListToolkitToolsResponse> {
    return this._client.request<ListToolkitToolsResponse>({ method: "GET", path: "/toolkits/{toolkit_slug}/tools", query: ["access", "group", "recommended", "deprecated"], body: null, idempotency: null, auth: true, customerToken: false }, { "toolkit_slug": toolkitSlug }, params, options);
  }

  /**
   * A tool
   *
   * A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of its `arguments` and of what the app answers, and the essentials of that answer. The texts come in the language of `Accept-Language`.
   *
   * GET /tools/{tool_slug}
   */
  getTool(toolSlug: string | number, options?: RequestOptions): APIPromise<GetToolResponse> {
    return this._client.request<GetToolResponse>({ method: "GET", path: "/tools/{tool_slug}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "tool_slug": toolSlug }, undefined, options);
  }

  /**
   * The customer's toolkit connections
   *
   * Each connection is an account of an app the customer linked through a toolkit, via the session or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in `customer_toolkit`. No secret leaves here.
   *
   * GET /customer-toolkits
   */
  listCustomerToolkits(options?: RequestOptions): APIPromise<ListCustomerToolkitsResponse> {
    return this._client.request<ListCustomerToolkitsResponse>({ method: "GET", path: "/customer-toolkits", query: [], body: null, idempotency: null, auth: true, customerToken: true }, {}, undefined, options);
  }

  /**
   * Connects with a key, no UI
   *
   * For the merchant that already has the customer's key: the same connection the session makes, without the form. Connect sends the credential to the app once, to identify the account, and only then stores it.
   *
   * POST /customer-toolkits
   */
  createCustomerToolkit(params: CreateCustomerToolkitParams, options?: RequestOptions): APIPromise<CreateCustomerToolkitResponse> {
    return this._client.request<CreateCustomerToolkitResponse>({ method: "POST", path: "/customer-toolkits", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, {}, params, options);
  }

  /**
   * A toolkit connection
   *
   * The connection by `uuid`. A connection of another customer, from the same merchant or not, responds 404.
   *
   * GET /customer-toolkits/{uuid}
   */
  getCustomerToolkit(uuid: string | number, options?: RequestOptions): APIPromise<GetCustomerToolkitResponse> {
    return this._client.request<GetCustomerToolkitResponse>({ method: "GET", path: "/customer-toolkits/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Changes what a toolkit connection allows
   *
   * Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of what was there, nothing is merged, and the credential, the account and the `status` stay as they are: it works on an `expired` connection too.
   *
   * PATCH /customer-toolkits/{uuid}
   */
  updateCustomerToolkit(uuid: string | number, params: UpdateCustomerToolkitParams, options?: RequestOptions): APIPromise<UpdateCustomerToolkitResponse> {
    return this._client.request<UpdateCustomerToolkitResponse>({ method: "PATCH", path: "/customer-toolkits/{uuid}", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, params, options);
  }

  /**
   * Removes a toolkit connection
   *
   * Deletes the connection and the credential stored with it. The app is not notified: the key or consent remain valid there, and the customer revokes them in the app itself if they want.
   *
   * DELETE /customer-toolkits/{uuid}
   */
  deleteCustomerToolkit(uuid: string | number, options?: RequestOptions): APIPromise<SuccessMessage> {
    return this._client.request<SuccessMessage>({ method: "DELETE", path: "/customer-toolkits/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Executes a tool
   *
   * Calls the app on the customer's account, once, without retry and without idempotency: Connect is a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app accepts is up to the app.
   *
   * POST /tools/{tool_slug}/execute
   */
  executeTool(toolSlug: string | number, params: ExecuteToolParams, options?: RequestOptions): APIPromise<ExecuteToolResponse> {
    return this._client.request<ExecuteToolResponse>({ method: "POST", path: "/tools/{tool_slug}/execute", query: [], body: "json", idempotency: null, auth: true, customerToken: true }, { "tool_slug": toolSlug }, params, options);
  }

  /**
   * An execution
   *
   * The record of one of the customer's executions: what was asked of the app, what it responded and how long it took. Without the headers sent. Another customer's execution responds 404.
   *
   * GET /tools/executions/{uuid}
   */
  getToolkitExecution(uuid: string | number, options?: RequestOptions): APIPromise<GetToolkitExecutionResponse> {
    return this._client.request<GetToolkitExecutionResponse>({ method: "GET", path: "/tools/executions/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: true }, { "uuid": uuid }, undefined, options);
  }

  /**
   * Lists tool executions across all your customers
   *
   * The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never credentials: one that isn't yours responds 403. It's the same row as `GET /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET /merchants/tools/executions/{uuid}`.
   *
   * GET /merchants/tools/executions
   */
  listMerchantToolExecutions(params?: ListMerchantToolExecutionsParams, options?: RequestOptions): APIPromise<ListMerchantToolExecutionsResponse> {
    return this._client.request<ListMerchantToolExecutionsResponse>({ method: "GET", path: "/merchants/tools/executions", query: ["customer", "customer_toolkit", "toolkit_slug", "tool_slug", "per_page", "page"], body: null, idempotency: null, auth: true, customerToken: false }, {}, params, options);
  }

  /** Every item of {@link listMerchantToolExecutions}, fetching the next page as you iterate. */
  listMerchantToolExecutionsAll(params?: ListMerchantToolExecutionsParams, options?: RequestOptions): AsyncIterable<ToolkitExecution> {
    return paginate<ToolkitExecution>({"style":"page"}, (page) => this.listMerchantToolExecutions({ ...params, ...page } as ListMerchantToolExecutionsParams, options), params);
  }

  /**
   * A tool execution of any of your customers
   *
   * One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another merchant, or of a customer you removed, responds 404.
   *
   * GET /merchants/tools/executions/{uuid}
   */
  getMerchantToolExecution(uuid: string | number, options?: RequestOptions): APIPromise<GetMerchantToolExecutionResponse> {
    return this._client.request<GetMerchantToolExecutionResponse>({ method: "GET", path: "/merchants/tools/executions/{uuid}", query: [], body: null, idempotency: null, auth: true, customerToken: false }, { "uuid": uuid }, undefined, options);
  }
}

/** The resources of the API, one per tag of the OpenAPI document. */
export abstract class ConnectResources extends BaseClient {
  /** The account that integrates */
  readonly merchant: Merchant = new Merchant(this);
  /** Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to… */
  readonly merchantCredentials: MerchantCredentials = new MerchantCredentials(this);
  /** The merchant's customers */
  readonly customers: Customers = new Customers(this);
  /** A customer's connections to the platforms */
  readonly customerIntegrations: CustomerIntegrations = new CustomerIntegrations(this);
  /** Reading a connection's metrics */
  readonly metrics: Metrics = new Metrics(this);
  /** Ad management in your customers' ad accounts. */
  readonly ads: Ads = new Ads(this);
  /** Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok. */
  readonly posts: Posts = new Posts(this);
  /** Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish… */
  readonly media: Media = new Media(this);
  /** Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`. */
  readonly webhooks: Webhooks = new Webhooks(this);
  /** Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode ha… */
  readonly toolkits: Toolkits = new Toolkits(this);
}
