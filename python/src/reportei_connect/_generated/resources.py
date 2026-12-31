# Generated from spec/openapi.json by codegen. Do not edit.
# fmt: off
from __future__ import annotations

from functools import cached_property
from typing import Any, AsyncIterator, Dict, Iterator, Optional, Union, cast

from typing_extensions import Unpack

from .._base_client import AsyncAPIClient, OperationSpec, SyncAPIClient
from .._pagination import Pagination, apaginate, paginate
from .._resource import AsyncAPIResource, SyncAPIResource
from .._response import APIResponse
from .._types import RequestOptions
from .._webhooks import AsyncWebhookHelpers, WebhookHelpers
from .types import (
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
)

_OP_GET_MERCHANT_SETTINGS = OperationSpec("GET", "/merchants/settings", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_GET_MERCHANT_STATS = OperationSpec("GET", "/merchants/stats", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_INTEGRATIONS = OperationSpec("GET", "/integrations", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_GET_MERCHANT_CREDENTIAL = OperationSpec("GET", "/merchants/credentials/{integration_slug}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_CREATE_MERCHANT_CREDENTIAL = OperationSpec("POST", "/merchants/credentials/{integration_slug}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_REPLACE_MERCHANT_CREDENTIAL = OperationSpec("PUT", "/merchants/credentials/{integration_slug}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_DELETE_MERCHANT_CREDENTIAL = OperationSpec("DELETE", "/merchants/credentials/{integration_slug}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_CUSTOMERS = OperationSpec("GET", "/customers", query=("page", "per_page", "sortBy", "descending", "name"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_CUSTOMERS = Pagination("page")
_OP_CREATE_CUSTOMER = OperationSpec("POST", "/customers", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_GET_CUSTOMER_SETTINGS = OperationSpec("GET", "/customers/settings", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_GET_CUSTOMER = OperationSpec("GET", "/customers/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_UPDATE_CUSTOMER = OperationSpec("PUT", "/customers/{uuid}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_PATCH_CUSTOMER = OperationSpec("PATCH", "/customers/{uuid}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_DELETE_CUSTOMER = OperationSpec("DELETE", "/customers/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_UPDATE_CUSTOMER_PAYMENT_STATUS = OperationSpec("POST", "/customers/{uuid}/update-payment-status", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_LIST_CUSTOMERS_WITH_INTEGRATIONS = OperationSpec("GET", "/customers/integrations", query=("name", "integrations"), body=None, idempotency=None, auth=True, customer_token=False)
_OP_CREATE_INTEGRATION_SESSION = OperationSpec("POST", "/customer-integrations/session", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_LIST_INTEGRATION_SESSION_ACCOUNTS = OperationSpec("GET", "/customer-integrations/session/{uuid}/accounts", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_CONNECT_INTEGRATION_SESSION_ACCOUNTS = OperationSpec("POST", "/customer-integrations/session/{uuid}/accounts", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_LIST_CUSTOMER_INTEGRATIONS = OperationSpec("GET", "/customer-integrations", query=("page", "per_page", "sortBy", "descending", "source_name", "status"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_CUSTOMER_INTEGRATIONS = Pagination("page")
_OP_GET_CUSTOMER_INTEGRATION = OperationSpec("GET", "/customer-integrations/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELETE_CUSTOMER_INTEGRATION = OperationSpec("DELETE", "/customer-integrations/{uuid}", query=("session_id",), body=None, idempotency=None, auth=False, customer_token=False)
_OP_REMOVE_CUSTOMER_INTEGRATION = OperationSpec("DELETE", "/customers/integrations/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_UPDATE_CUSTOMER_INTEGRATION_STATUS = OperationSpec("POST", "/customer-integrations/{uuid}/update-status", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_CREATE_SHARED_INTEGRATION_SESSION = OperationSpec("POST", "/customer-integrations/session-shared", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_LIST_METRIC_DEFINITIONS = OperationSpec("GET", "/metrics/{integration_slug}", query=("language", "recommended"), body=None, idempotency=None, auth=True, customer_token=False)
_OP_GET_METRICS = OperationSpec("POST", "/metrics/get-data", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_GET_METRICS_ASYNC = OperationSpec("POST", "/metrics/get-data-async", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_LIST_MERCHANT_ADS_CAMPAIGNS = OperationSpec("GET", "/merchants/ads/campaigns", query=("customer", "customer_integration", "status", "effective_status", "include_deleted", "page", "per_page", "refresh"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_MERCHANT_ADS_CAMPAIGNS = Pagination("page")
_OP_LIST_MERCHANT_ADS_ADSETS = OperationSpec("GET", "/merchants/ads/adsets", query=("customer", "customer_integration", "status", "effective_status", "campaign_id", "include_deleted", "page", "per_page", "refresh"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_MERCHANT_ADS_ADSETS = Pagination("page")
_OP_LIST_MERCHANT_ADS = OperationSpec("GET", "/merchants/ads", query=("customer", "customer_integration", "status", "effective_status", "campaign_id", "adset_id", "include_deleted", "page", "per_page", "refresh"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_MERCHANT_ADS = Pagination("page")
_OP_GET_ADS_OPTIONS = OperationSpec("GET", "/ads/options", query=("integration_slug",), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_ADS_CAMPAIGNS = OperationSpec("GET", "/ads/campaigns", query=("customer_integration", "source", "effective_status", "status", "include_deleted", "page", "per_page", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_ADS_CAMPAIGNS = Pagination("page")
_OP_CREATE_ADS_CAMPAIGN = OperationSpec("POST", "/ads/campaigns", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_GET_ADS_CAMPAIGN = OperationSpec("GET", "/ads/campaigns/{id}", query=("customer_integration", "source", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_UPDATE_ADS_CAMPAIGN = OperationSpec("PATCH", "/ads/campaigns/{id}", query=("customer_integration",), body="json", idempotency="optional", auth=True, customer_token=True)
_OP_DELETE_ADS_CAMPAIGN = OperationSpec("DELETE", "/ads/campaigns/{id}", query=("customer_integration",), body=None, idempotency="optional", auth=True, customer_token=True)
_OP_DUPLICATE_CAMPAIGN = OperationSpec("POST", "/ads/campaigns/{id}/duplicate", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_DUPLICATE_ADSET = OperationSpec("POST", "/ads/adsets/{id}/duplicate", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_LIST_ADS_ADSETS = OperationSpec("GET", "/ads/adsets", query=("customer_integration", "source", "effective_status", "status", "campaign_id", "include_deleted", "page", "per_page", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_ADS_ADSETS = Pagination("page")
_OP_CREATE_ADS_ADSET = OperationSpec("POST", "/ads/adsets", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_GET_ADS_ADSET = OperationSpec("GET", "/ads/adsets/{id}", query=("customer_integration", "source", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_UPDATE_ADS_ADSET = OperationSpec("PATCH", "/ads/adsets/{id}", query=("customer_integration",), body="json", idempotency="optional", auth=True, customer_token=True)
_OP_DELETE_ADS_ADSET = OperationSpec("DELETE", "/ads/adsets/{id}", query=("customer_integration",), body=None, idempotency="optional", auth=True, customer_token=True)
_OP_LIST_ADS = OperationSpec("GET", "/ads", query=("customer_integration", "source", "effective_status", "status", "campaign_id", "adset_id", "include_deleted", "page", "per_page", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_ADS = Pagination("page")
_OP_CREATE_ADS = OperationSpec("POST", "/ads", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_BOOST_ADS_POST = OperationSpec("POST", "/ads/boost", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_VALIDATE_ADS = OperationSpec("POST", "/ads/validate", query=("customer_integration",), body="json", idempotency=None, auth=True, customer_token=True)
_OP_GET_AD = OperationSpec("GET", "/ads/{id}", query=("customer_integration", "source", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_UPDATE_AD = OperationSpec("PATCH", "/ads/{id}", query=("customer_integration",), body="json", idempotency="optional", auth=True, customer_token=True)
_OP_DELETE_AD = OperationSpec("DELETE", "/ads/{id}", query=("customer_integration",), body=None, idempotency="optional", auth=True, customer_token=True)
_OP_DUPLICATE_AD = OperationSpec("POST", "/ads/{id}/duplicate", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_LIST_ADS_PAGES = OperationSpec("GET", "/ads/facebook_ads/pages", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_ADS_INSTAGRAM_ACCOUNTS = OperationSpec("GET", "/ads/facebook_ads/instagram-accounts", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_ADS_POSTS = OperationSpec("GET", "/ads/facebook_ads/posts", query=("customer_integration", "source", "instagram_account_id", "page_id", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_ADS_CREATIVE_LIBRARY = OperationSpec("GET", "/ads/facebook_ads/library", query=("customer_integration", "type", "after", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_ADS_CREATIVE_LIBRARY = Pagination("cursor", param="after", items="data", next=("paging", "after"))
_OP_LIST_ADS_PIXELS = OperationSpec("GET", "/ads/facebook_ads/pixels", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_ADS_PIXEL_EVENTS = OperationSpec("GET", "/ads/facebook_ads/pixels/{id}/events", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELIVER_ADS_MEDIA = OperationSpec("POST", "/ads/facebook_ads/media", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_SHOW_ADS_VIDEO = OperationSpec("GET", "/ads/facebook_ads/videos/{id}", query=("customer_integration",), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELIVER_GOOGLE_ADS_MEDIA = OperationSpec("POST", "/ads/google_adwords/media", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_SHOW_GOOGLE_ADS_VIDEO = OperationSpec("GET", "/ads/google_adwords/videos/{id}", query=("customer_integration",), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_ADS_CUSTOM_CONVERSIONS = OperationSpec("GET", "/ads/facebook_ads/custom-conversions", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_CREATE_ADS_CUSTOM_CONVERSION = OperationSpec("POST", "/ads/facebook_ads/custom-conversions", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_LIST_ADS_AUDIENCES = OperationSpec("GET", "/ads/audiences", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_SEARCH_ADS_TARGETING = OperationSpec("GET", "/ads/targeting/search", query=("customer_integration", "type", "q", "country_code", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY = OperationSpec("GET", "/ads/google_adwords/library", query=("customer_integration", "type", "after", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_GOOGLE_ADS_CREATIVE_LIBRARY = Pagination("cursor", param="after", items="data", next=("paging", "after"))
_OP_LIST_GOOGLE_ADS_CONVERSION_ACTIONS = OperationSpec("GET", "/ads/google_adwords/conversion-actions", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELIVER_PINTEREST_ADS_MEDIA = OperationSpec("POST", "/ads/pinterest_ads/media", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY = OperationSpec("GET", "/ads/pinterest_ads/library", query=("customer_integration", "type", "after", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_PINTEREST_ADS_CREATIVE_LIBRARY = Pagination("cursor", param="after", items="data", next=("paging", "after"))
_OP_SHOW_PINTEREST_ADS_VIDEO = OperationSpec("GET", "/ads/pinterest_ads/videos/{id}", query=("customer_integration",), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELIVER_LINKED_IN_ADS_MEDIA = OperationSpec("POST", "/ads/linkedin_ads/media", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_SHOW_LINKED_IN_ADS_VIDEO = OperationSpec("GET", "/ads/linkedin_ads/videos/{id}", query=("customer_integration",), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY = OperationSpec("GET", "/ads/linkedin_ads/library", query=("customer_integration", "type", "after", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY = Pagination("cursor", param="after", items="data", next=("paging", "after"))
_OP_LIST_LINKED_IN_ADS_ORGANIZATIONS = OperationSpec("GET", "/ads/linkedin_ads/organizations", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELIVER_TIK_TOK_ADS_MEDIA = OperationSpec("POST", "/ads/tiktok_ads/media", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_SHOW_TIK_TOK_ADS_VIDEO = OperationSpec("GET", "/ads/tiktok_ads/videos/{id}", query=("customer_integration",), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY = OperationSpec("GET", "/ads/tiktok_ads/library", query=("customer_integration", "type", "after", "limit", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY = Pagination("cursor", param="after", items="data", next=("paging", "after"))
_OP_LIST_TIK_TOK_ADS_IDENTITIES = OperationSpec("GET", "/ads/tiktok_ads/identities", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_DELIVER_CHATGPT_ADS_MEDIA = OperationSpec("POST", "/ads/chatgpt_ads/media", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_GET_CHATGPT_ADS_ACCOUNT = OperationSpec("GET", "/ads/chatgpt_ads/account", query=("customer_integration", "refresh"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_MERCHANT_POSTS = OperationSpec("GET", "/merchants/posts", query=("customer", "customer_integration", "external_reference", "status", "per_page", "page"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_MERCHANT_POSTS = Pagination("page")
_OP_LIST_POSTS = OperationSpec("GET", "/posts", query=("customer_integration", "external_reference", "status", "per_page", "page"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_POSTS = Pagination("page")
_OP_CREATE_POST = OperationSpec("POST", "/posts", query=("customer_integration",), body="json", idempotency="required", auth=True, customer_token=True)
_OP_SHOW_POST = OperationSpec("GET", "/posts/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_PINTEREST_BOARDS = OperationSpec("GET", "/posts/pinterest/boards", query=("customer_integration", "source_name"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_CREATE_PINTEREST_BOARD = OperationSpec("POST", "/posts/pinterest/boards", query=("customer_integration",), body="json", idempotency=None, auth=True, customer_token=True)
_OP_LIST_PINTEREST_BOARD_SECTIONS = OperationSpec("GET", "/posts/pinterest/boards/{board_id}/sections", query=("customer_integration", "source_name"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_CREATE_PINTEREST_BOARD_SECTION = OperationSpec("POST", "/posts/pinterest/boards/{board_id}/sections", query=("customer_integration",), body="json", idempotency=None, auth=True, customer_token=True)
_OP_LIST_INSTAGRAM_AUDIOS = OperationSpec("GET", "/posts/instagram/audios", query=("customer_integration", "source_name", "search", "after"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_INSTAGRAM_AUDIOS = Pagination("cursor", param="after", items="audios", next=("next_cursor",))
_OP_LIST_YOU_TUBE_CATEGORIES = OperationSpec("GET", "/posts/youtube/categories", query=("customer_integration", "source_name", "region_code", "hl"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_GET_TIK_TOK_CREATOR_INFO = OperationSpec("GET", "/posts/{integration_slug}/creator-info", query=("customer_integration", "source_name"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_TIK_TOK_BUSINESS_MUSIC = OperationSpec("GET", "/posts/tiktok_business/music", query=("customer_integration", "source_name", "genre", "country_code", "date_range"), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_MEDIA = OperationSpec("GET", "/media", query=("status", "per_page", "page"), body=None, idempotency=None, auth=True, customer_token=True)
_PAGES_LIST_MEDIA = Pagination("page")
_OP_CREATE_MEDIA = OperationSpec("POST", "/media", query=(), body="multipart", idempotency="required", auth=True, customer_token=True)
_OP_OPEN_MEDIA_UPLOAD = OperationSpec("POST", "/media/uploads", query=(), body="json", idempotency="required", auth=True, customer_token=True)
_OP_SHOW_MEDIA_UPLOAD = OperationSpec("GET", "/media/uploads/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_PUT_MEDIA_UPLOAD_PART = OperationSpec("PUT", "/media/uploads/{uuid}/parts/{part}", query=(), body="binary", idempotency=None, auth=True, customer_token=True)
_OP_COMPLETE_MEDIA_UPLOAD = OperationSpec("POST", "/media/uploads/{uuid}/complete", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_SHOW_MEDIA = OperationSpec("GET", "/media/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_MERCHANT_MEDIA = OperationSpec("GET", "/merchants/media", query=("customer", "status", "per_page", "page"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_MERCHANT_MEDIA = Pagination("page")
_OP_LIST_WEBHOOK_ENDPOINTS = OperationSpec("GET", "/webhooks/endpoints", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_CREATE_WEBHOOK_ENDPOINT = OperationSpec("POST", "/webhooks/endpoints", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_GET_WEBHOOK_ENDPOINT = OperationSpec("GET", "/webhooks/endpoints/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_UPDATE_WEBHOOK_ENDPOINT = OperationSpec("PUT", "/webhooks/endpoints/{uuid}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_DELETE_WEBHOOK_ENDPOINT = OperationSpec("DELETE", "/webhooks/endpoints/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_ROTATE_WEBHOOK_ENDPOINT_SECRET = OperationSpec("POST", "/webhooks/endpoints/{uuid}/rotate-secret", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_TEST_WEBHOOK_ENDPOINT = OperationSpec("POST", "/webhooks/endpoints/{uuid}/test", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_WEBHOOK_DELIVERIES = OperationSpec("GET", "/webhooks/endpoints/{uuid}/deliveries", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_REDELIVER_WEBHOOK_DELIVERY = OperationSpec("POST", "/webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_WEBHOOK_SUBSCRIPTIONS = OperationSpec("GET", "/webhook-subscriptions", query=("per_page",), body=None, idempotency=None, auth=True, customer_token=False)
_OP_CREATE_WEBHOOK_SUBSCRIPTION = OperationSpec("POST", "/webhook-subscriptions", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_GET_WEBHOOK_SUBSCRIPTION = OperationSpec("GET", "/webhook-subscriptions/{id}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_UPDATE_WEBHOOK_SUBSCRIPTION = OperationSpec("PUT", "/webhook-subscriptions/{id}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_PATCH_WEBHOOK_SUBSCRIPTION = OperationSpec("PATCH", "/webhook-subscriptions/{id}", query=(), body="json", idempotency=None, auth=True, customer_token=False)
_OP_DELETE_WEBHOOK_SUBSCRIPTION = OperationSpec("DELETE", "/webhook-subscriptions/{id}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_TOOLKITS = OperationSpec("GET", "/toolkits", query=("category", "search", "ready"), body=None, idempotency=None, auth=True, customer_token=False)
_OP_GET_TOOLKIT = OperationSpec("GET", "/toolkits/{toolkit_slug}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_TOOLKIT_TOOLS = OperationSpec("GET", "/toolkits/{toolkit_slug}/tools", query=("access", "group", "recommended", "deprecated"), body=None, idempotency=None, auth=True, customer_token=False)
_OP_GET_TOOL = OperationSpec("GET", "/tools/{tool_slug}", query=(), body=None, idempotency=None, auth=True, customer_token=False)
_OP_LIST_CUSTOMER_TOOLKITS = OperationSpec("GET", "/customer-toolkits", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_CREATE_CUSTOMER_TOOLKIT = OperationSpec("POST", "/customer-toolkits", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_GET_CUSTOMER_TOOLKIT = OperationSpec("GET", "/customer-toolkits/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_UPDATE_CUSTOMER_TOOLKIT = OperationSpec("PATCH", "/customer-toolkits/{uuid}", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_DELETE_CUSTOMER_TOOLKIT = OperationSpec("DELETE", "/customer-toolkits/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_EXECUTE_TOOL = OperationSpec("POST", "/tools/{tool_slug}/execute", query=(), body="json", idempotency=None, auth=True, customer_token=True)
_OP_GET_TOOLKIT_EXECUTION = OperationSpec("GET", "/tools/executions/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=True)
_OP_LIST_MERCHANT_TOOL_EXECUTIONS = OperationSpec("GET", "/merchants/tools/executions", query=("customer", "customer_toolkit", "toolkit_slug", "tool_slug", "per_page", "page"), body=None, idempotency=None, auth=True, customer_token=False)
_PAGES_LIST_MERCHANT_TOOL_EXECUTIONS = Pagination("page")
_OP_GET_MERCHANT_TOOL_EXECUTION = OperationSpec("GET", "/merchants/tools/executions/{uuid}", query=(), body=None, idempotency=None, auth=True, customer_token=False)


class MerchantResourceWithResponse(SyncAPIResource):
    """`MerchantResource`, returning an `APIResponse` with the status and headers."""

    def get_merchant_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantSettingsResponse]:
        """The account, its limits and the enabled platforms

        The smoke test of a new integration: 200 here means the key is valid, the account is active and the API is responding.

        GET /merchants/settings
        """
        return self._client._request(_OP_GET_MERCHANT_SETTINGS, {}, {}, request_options)

    def get_merchant_stats(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantStatsResponse]:
        """Account totals

        How many customers, connections (and how many of them expired), posts, ads and tool executions your account has in Connect, counted at request time. There is no period: these are all-time totals.

        GET /merchants/stats
        """
        return self._client._request(_OP_GET_MERCHANT_STATS, {}, {}, request_options)

    def list_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListIntegrationsResponse]:
        """The Connect platform catalog

        Everything Connect can collect, enabled for this account or not. What the merchant's plan enables is in `available_integrations` of `/merchants/settings`, and that subset is what they can offer their customers.

        GET /integrations
        """
        return self._client._request(_OP_LIST_INTEGRATIONS, {}, {}, request_options)


class MerchantCredentialsResourceWithResponse(SyncAPIResource):
    """`MerchantCredentialsResource`, returning an `APIResponse` with the status and headers."""

    def get_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantCredentialResponse]:
        """Shows the credential of an integration or toolkit

        The app registered for this integration or toolkit, without the `client_secret`. Includes the `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active connections it has issued.

        GET /merchants/credentials/{integration_slug}
        """
        return self._client._request(_OP_GET_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options)

    def create_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> APIResponse[CreateMerchantCredentialResponse]:
        """Registers your app for a native integration or an OAuth toolkit

        From here on, every new connection your customers make in this integration goes through your app: the consent screen shows your brand and API usage counts against your quota. Existing connections stay on the Reportei app until they are redone. Before registering, add the `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business login settings"). Your app must already be approved by the provider for the permissions the integration asks for, or send your own list…

        POST /merchants/credentials/{integration_slug}
        """
        return self._client._request(_OP_CREATE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options)

    def replace_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> APIResponse[ReplaceMerchantCredentialResponse]:
        """Replaces the credential of an integration or toolkit

        Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the `client_id` means changing apps**, so every active connection issued by the previous app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces the API key; there is no connection to invalidate.

        PUT /merchants/credentials/{integration_slug}
        """
        return self._client._request(_OP_REPLACE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options)

    def delete_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[DeleteMerchantCredentialResponse]:
        """Removes the credential of an integration or toolkit

        For a native integration, new connections go back to using the Reportei app. A toolkit has no Reportei app: a toolkit that only connects via OAuth stops connecting until you register another app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by key. Every active connection issued by your app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`, removes the API key, and LLM gate…

        DELETE /merchants/credentials/{integration_slug}
        """
        return self._client._request(_OP_DELETE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options)


class CustomersResourceWithResponse(SyncAPIResource):
    """`CustomersResource`, returning an `APIResponse` with the status and headers."""

    def list_customers(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersParams],
    ) -> APIResponse[ListCustomersResponse]:
        """Lists the merchant's customers

        Always restricted to the authenticated account's customers.

        GET /customers
        """
        return self._client._request(_OP_LIST_CUSTOMERS, {}, params, request_options)

    def create_customer(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerParams],
    ) -> APIResponse[CreateCustomerResponse]:
        """Creates a customer

        **The response carries `api_token`, and this is the only time it appears.** It is the value of that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to recover it. Persist it alongside the customer record, in the same transaction in which you create it.

        POST /customers
        """
        return self._client._request(_OP_CREATE_CUSTOMER, {}, params, request_options)

    def get_customer_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerSettingsResponse]:
        """The token's customer, with their connections

        Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover what the customer connected and the `uuid` of each connection, which is what the metrics endpoints ask for.

        GET /customers/settings
        """
        return self._client._request(_OP_GET_CUSTOMER_SETTINGS, {}, {}, request_options)

    def get_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerResponse]:
        """A customer

        The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all of them at once.

        GET /customers/{uuid}
        """
        return self._client._request(_OP_GET_CUSTOMER, {"uuid": uuid}, {}, request_options)

    def update_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerParams],
    ) -> APIResponse[UpdateCustomerResponse]:
        """Renames a customer

        `name` is required on `PATCH` too: there is no partial update.

        PUT /customers/{uuid}
        """
        return self._client._request(_OP_UPDATE_CUSTOMER, {"uuid": uuid}, params, request_options)

    def patch_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchCustomerParams],
    ) -> APIResponse[PatchCustomerResponse]:
        """Renames a customer

        Identical to `PUT` on this same route: the application registers both verbs on the same handler.

        PATCH /customers/{uuid}
        """
        return self._client._request(_OP_PATCH_CUSTOMER, {"uuid": uuid}, params, request_options)

    def delete_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a customer and their connections

        Irreversible, and cascades to the connections. That customer's token stops working. A customer with posts, media or ads is not removed.

        DELETE /customers/{uuid}
        """
        return self._client._request(_OP_DELETE_CUSTOMER, {"uuid": uuid}, {}, request_options)

    def update_customer_payment_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerPaymentStatusParams],
    ) -> APIResponse[SuccessMessage]:
        """Marks the customer as paying, or unmarks them

        **Legacy:** only for merchants still billed per paying customer. For every other merchant the customer is created as paying.

        POST /customers/{uuid}/update-payment-status

        Deprecated.
        """
        return self._client._request(_OP_UPDATE_CUSTOMER_PAYMENT_STATUS, {"uuid": uuid}, params, request_options)

    def list_customers_with_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersWithIntegrationsParams],
    ) -> APIResponse[ListCustomersWithIntegrationsResponse]:
        """Lists your customers with each one's connections

        The same list as `GET /customers`, with connections embedded: each customer's `integrations` and the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per customer when you just want an overview.

        GET /customers/integrations
        """
        return self._client._request(_OP_LIST_CUSTOMERS_WITH_INTEGRATIONS, {}, params, request_options)


class CustomerIntegrationsResourceWithResponse(SyncAPIResource):
    """`CustomerIntegrationsResource`, returning an `APIResponse` with the status and headers."""

    def create_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateIntegrationSessionParams],
    ) -> APIResponse[CreateIntegrationSessionResponse]:
        """Opens the screen where the customer authorizes their accounts

        Returns `session_link`. Send the customer to that URL: that's where they log in to the platform and choose the accounts, without you implementing OAuth.

        POST /customer-integrations/session
        """
        return self._client._request(_OP_CREATE_INTEGRATION_SESSION, {}, params, request_options)

    def list_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[IntegrationSessionAccounts]:
        """Lists the accounts the customer just authorized

        For a session created with `skip_session_screen: true`, after the customer returns to your `redirect_url`. Lists every account the customer's login reaches on that platform, and only the ones of the authorization this session started. Show them in your own picker and send the chosen ones to `POST` on this same path.

        GET /customer-integrations/session/{uuid}/accounts
        """
        return self._client._request(_OP_LIST_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, {}, request_options)

    def connect_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ConnectIntegrationSessionAccountsParams],
    ) -> APIResponse[ConnectIntegrationSessionAccountsResponse]:
        """Connects the accounts chosen from the authorization

        Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session. Each id must be one that `GET` on this same path listed: an account outside the authorization is refused.

        POST /customer-integrations/session/{uuid}/accounts
        """
        return self._client._request(_OP_CONNECT_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, params, request_options)

    def list_customer_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomerIntegrationsParams],
    ) -> APIResponse[ListCustomerIntegrationsResponse]:
        """Lists the customer's connections

        The connections of the `x-customer-token`'s customer, and the only way to discover each one's `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer returns from the authorization session.

        GET /customer-integrations
        """
        return self._client._request(_OP_LIST_CUSTOMER_INTEGRATIONS, {}, params, request_options)

    def get_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerIntegrationResponse]:
        """A customer connection

        The connection must belong to the `x-customer-token`'s customer.

        GET /customer-integrations/{uuid}
        """
        return self._client._request(_OP_GET_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options)

    def delete_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteCustomerIntegrationParams],
    ) -> APIResponse[SuccessMessage]:
        """Removes a customer connection

        **This endpoint authenticates differently from all the others.** It doesn't use `Authorization: Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id` in the query string. It's the endpoint the authorization screen itself calls, and the connection must belong to that session's customer.

        DELETE /customer-integrations/{uuid}
        """
        return self._client._request(_OP_DELETE_CUSTOMER_INTEGRATION, {"uuid": uuid}, params, request_options)

    def remove_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a customer connection from your server

        Removes the connection for good, with the merchant key and the customer token, without an integration session. The connection must belong to the `x-customer-token`'s customer. Revoking or removing a connection doesn't take it off billing automatically: the period it was used is charged, and the lower price applies from the next renewal.

        DELETE /customers/integrations/{uuid}
        """
        return self._client._request(_OP_REMOVE_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options)

    def update_customer_integration_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerIntegrationStatusParams],
    ) -> APIResponse[UpdateCustomerIntegrationStatusResponse]:
        """Changes a connection's status

        Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you already know, for example, that your customer revoked access on the network side, or to pause a connection you don't want to use for now.

        POST /customer-integrations/{uuid}/update-status
        """
        return self._client._request(_OP_UPDATE_CUSTOMER_INTEGRATION_STATUS, {"uuid": uuid}, params, request_options)

    def create_shared_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateSharedIntegrationSessionParams],
    ) -> APIResponse[CreateSharedIntegrationSessionResponse]:
        """Creates a shared integration session

        Variant of `POST /customer-integrations/session` for when **the same source account** will be linked to several of your customers at once. Instead of one session per customer, you list the customer + source id pairs and get a single link.

        POST /customer-integrations/session-shared
        """
        return self._client._request(_OP_CREATE_SHARED_INTEGRATION_SESSION, {}, params, request_options)


class MetricsResourceWithResponse(SyncAPIResource):
    """`MetricsResource`, returning an `APIResponse` with the status and headers."""

    def list_metric_definitions(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMetricDefinitionsParams],
    ) -> APIResponse[ListMetricDefinitionsResponse]:
        """The metrics a platform offers

        A platform's catalog: every available `reference_key`, with its default `component`, `metrics`, and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items: start with `recommended=true`, which returns only the main ones, in the order of Reportei's default report for that platform. To request a different value or breakdown, swap `metrics`/`dimensions` for keys from `meta.setup`.

        GET /metrics/{integration_slug}
        """
        return self._client._request(_OP_LIST_METRIC_DEFINITIONS, {"integration_slug": integration_slug}, params, request_options)

    def get_metrics(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsParams],
    ) -> APIResponse[GetMetricsResponse]:
        """Reads metrics from a connection

        Synchronous. For long periods or many metrics, prefer the async version: here the request stays open while collection happens.

        POST /metrics/get-data
        """
        return self._client._request(_OP_GET_METRICS, {}, params, request_options)

    def get_metrics_async(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsAsyncParams],
    ) -> APIResponse[GetMetricsAsyncResponse]:
        """Requests metrics and receives them by webhook

        Responds immediately with a `request_id` and delivers the metrics later, as a webhook event. This is the recommended path for long periods.

        POST /metrics/get-data-async
        """
        return self._client._request(_OP_GET_METRICS_ASYNC, {}, params, request_options)


class AdsResourceWithResponse(SyncAPIResource):
    """`AdsResource`, returning an `APIResponse` with the status and headers."""

    def list_merchant_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsCampaignsParams],
    ) -> APIResponse[ListMerchantAdsCampaignsResponse]:
        """Lists the campaigns of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/campaigns
        """
        return self._client._request(_OP_LIST_MERCHANT_ADS_CAMPAIGNS, {}, params, request_options)

    def list_merchant_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsAdsetsParams],
    ) -> APIResponse[ListMerchantAdsAdsetsResponse]:
        """Lists the ad sets of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/adsets
        """
        return self._client._request(_OP_LIST_MERCHANT_ADS_ADSETS, {}, params, request_options)

    def list_merchant_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsParams],
    ) -> APIResponse[ListMerchantAdsResponse]:
        """Lists the ads of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads
        """
        return self._client._request(_OP_LIST_MERCHANT_ADS, {}, params, request_options)

    def get_ads_options(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsOptionsParams],
    ) -> APIResponse[AdsOptions]:
        """The vocabulary of an ads integration

        What the integration accepts, level by level: the values of the common fields and the block only it knows. Does not depend on a connection.

        GET /ads/options
        """
        return self._client._request(_OP_GET_ADS_OPTIONS, {}, params, request_options)

    def list_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCampaignsParams],
    ) -> APIResponse[ListAdsCampaignsResponse]:
        """Lists campaigns

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/campaigns
        """
        return self._client._request(_OP_LIST_ADS_CAMPAIGNS, {}, params, request_options)

    def create_ads_campaign(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCampaignParams],
    ) -> APIResponse[CreateAdsCampaignResponse]:
        """Creates a campaign

        Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO); without it, on each ad set (ABO).

        POST /ads/campaigns
        """
        return self._client._request(_OP_CREATE_ADS_CAMPAIGN, {}, params, request_options)

    def get_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsCampaignParams],
    ) -> APIResponse[GetAdsCampaignResponse]:
        """A campaign

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/campaigns/{id}
        """
        return self._client._request(_OP_GET_ADS_CAMPAIGN, {"id": id}, params, request_options)

    def update_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsCampaignParams],
    ) -> APIResponse[UpdateAdsCampaignResponse]:
        """Updates a campaign

        Works for any campaign in the account. One created outside Connect enters the database on this write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/campaigns/{id}
        """
        return self._client._request(_OP_UPDATE_ADS_CAMPAIGN, {"id": id}, params, request_options)

    def delete_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsCampaignParams],
    ) -> APIResponse[AdsDeleted]:
        """Deletes a campaign

        Takes its ad sets and ads with it, in the integration and in the Connect database.

        DELETE /ads/campaigns/{id}
        """
        return self._client._request(_OP_DELETE_ADS_CAMPAIGN, {"id": id}, params, request_options)

    def duplicate_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateCampaignParams],
    ) -> APIResponse[DuplicateCampaignResponse]:
        """Duplicates a campaign

        Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status: active` activates it once it exists.

        POST /ads/campaigns/{id}/duplicate
        """
        return self._client._request(_OP_DUPLICATE_CAMPAIGN, {"id": id}, params, request_options)

    def duplicate_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdsetParams],
    ) -> APIResponse[DuplicateAdsetResponse]:
        """Duplicates an ad set

        Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own campaign, without it). Audience, placements, optimization and promoted object come from the source; name, budget and schedule can change. It is created paused; `status: active` activates it once it exists.

        POST /ads/adsets/{id}/duplicate
        """
        return self._client._request(_OP_DUPLICATE_ADSET, {"id": id}, params, request_options)

    def list_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAdsetsParams],
    ) -> APIResponse[ListAdsAdsetsResponse]:
        """Lists ad sets

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/adsets
        """
        return self._client._request(_OP_LIST_ADS_ADSETS, {}, params, request_options)

    def create_ads_adset(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsAdsetParams],
    ) -> APIResponse[CreateAdsAdsetResponse]:
        """Creates an ad set

        In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        POST /ads/adsets
        """
        return self._client._request(_OP_CREATE_ADS_ADSET, {}, params, request_options)

    def get_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsAdsetParams],
    ) -> APIResponse[GetAdsAdsetResponse]:
        """An ad set

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/adsets/{id}
        """
        return self._client._request(_OP_GET_ADS_ADSET, {"id": id}, params, request_options)

    def update_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsAdsetParams],
    ) -> APIResponse[UpdateAdsAdsetResponse]:
        """Updates an ad set

        Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/adsets/{id}
        """
        return self._client._request(_OP_UPDATE_ADS_ADSET, {"id": id}, params, request_options)

    def delete_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsAdsetParams],
    ) -> APIResponse[AdsDeleted]:
        """Deletes an ad set

        Takes its ads with it.

        DELETE /ads/adsets/{id}
        """
        return self._client._request(_OP_DELETE_ADS_ADSET, {"id": id}, params, request_options)

    def list_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsParams],
    ) -> APIResponse[ListAdsResponse]:
        """Lists ads

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads
        """
        return self._client._request(_OP_LIST_ADS, {}, params, request_options)

    def create_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsParams],
    ) -> APIResponse[CreateAdsResponse]:
        """Creates an ad and the tree above it

        A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.

        POST /ads
        """
        return self._client._request(_OP_CREATE_ADS, {}, params, request_options)

    def boost_ads_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[BoostAdsPostParams],
    ) -> APIResponse[BoostAdsPostResponse]:
        """Boosts a post

        The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from the post.

        POST /ads/boost
        """
        return self._client._request(_OP_BOOST_ADS_POST, {}, params, request_options)

    def validate_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ValidateAdsParams],
    ) -> APIResponse[AdsValidation]:
        """Validates the tree without creating anything

        The same body as `POST /ads`. The integration validates each level; those that depend on a parent that doesn't exist yet come back `skipped`. Does not record an operation and does not need an `Idempotency-Key`.

        POST /ads/validate
        """
        return self._client._request(_OP_VALIDATE_ADS, {}, params, request_options)

    def get_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdParams],
    ) -> APIResponse[GetAdResponse]:
        """An ad

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/{id}
        """
        return self._client._request(_OP_GET_AD, {"id": id}, params, request_options)

    def update_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdParams],
    ) -> APIResponse[UpdateAdResponse]:
        """Updates an ad

        Name, status, and texts. A boosted ad cannot swap its creative (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story version (`asset_feed_creative_not_replaceable`).

        PATCH /ads/{id}
        """
        return self._client._request(_OP_UPDATE_AD, {"id": id}, params, request_options)

    def delete_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdParams],
    ) -> APIResponse[AdsDeleted]:
        """Deletes an ad

        The ad set and campaign remain.

        DELETE /ads/{id}
        """
        return self._client._request(_OP_DELETE_AD, {"id": id}, params, request_options)

    def duplicate_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdParams],
    ) -> APIResponse[DuplicateAdResponse]:
        """Duplicates an ad

        The copy is always created paused, in the same ad set.

        POST /ads/{id}/duplicate
        """
        return self._client._request(_OP_DUPLICATE_AD, {"id": id}, params, request_options)

    def list_ads_pages(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPagesParams],
    ) -> APIResponse[ListAdsPagesResponse]:
        """The pages the connection manages

        Each page includes the Instagram account linked to it, which is what an ad needs to publish through both.

        GET /ads/facebook_ads/pages
        """
        return self._client._request(_OP_LIST_ADS_PAGES, {}, params, request_options)

    def list_ads_instagram_accounts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsInstagramAccountsParams],
    ) -> APIResponse[ListAdsInstagramAccountsResponse]:
        """The ad account's Instagram accounts

        The accounts this ad account can use to publish.

        GET /ads/facebook_ads/instagram-accounts
        """
        return self._client._request(_OP_LIST_ADS_INSTAGRAM_ACCOUNTS, {}, params, request_options)

    def list_ads_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPostsParams],
    ) -> APIResponse[ListAdsPostsResponse]:
        """The organic content that can be boosted

        Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts. With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.

        GET /ads/facebook_ads/posts
        """
        return self._client._request(_OP_LIST_ADS_POSTS, {}, params, request_options)

    def list_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCreativeLibraryParams],
    ) -> APIResponse[ListAdsCreativeLibraryResponse]:
        """The ad account's image or video library

        The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or `id`). Deleted images are left out.

        GET /ads/facebook_ads/library
        """
        return self._client._request(_OP_LIST_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    def list_ads_pixels(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelsParams],
    ) -> APIResponse[ListAdsPixelsResponse]:
        """The ad account's pixels

        A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for conversion.

        GET /ads/facebook_ads/pixels
        """
        return self._client._request(_OP_LIST_ADS_PIXELS, {}, params, request_options)

    def list_ads_pixel_events(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelEventsParams],
    ) -> APIResponse[ListAdsPixelEventsResponse]:
        """The events a pixel has recorded

        Count over the last **90 days**, the window the integration uses so rare events don't disappear.

        GET /ads/facebook_ads/pixels/{id}/events
        """
        return self._client._request(_OP_LIST_ADS_PIXEL_EVENTS, {"id": id}, params, request_options)

    def deliver_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverAdsMediaParams],
    ) -> APIResponse[DeliverAdsMediaResponse]:
        """Delivers a file to the ad account

        Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per account and reuse it in as many ads as you want: that's how a creative with a feed version and a story version references each file. The image is ready immediately; the video starts as `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect stores nothing: store the `hash` or the `id` yourself.

        POST /ads/facebook_ads/media
        """
        return self._client._request(_OP_DELIVER_ADS_MEDIA, {}, params, request_options)

    def show_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowAdsVideoParams],
    ) -> APIResponse[ShowAdsVideoResponse]:
        """The processing of a delivered video

        Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id` is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame chosen by the network, used as the ad's thumbnail.

        GET /ads/facebook_ads/videos/{id}
        """
        return self._client._request(_OP_SHOW_ADS_VIDEO, {"id": id}, params, request_options)

    def deliver_google_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverGoogleAdsMediaParams],
    ) -> APIResponse[DeliverGoogleAdsMediaResponse]:
        """Delivers a file to the Google Ads account

        Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`, `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}` says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and has to finish within 60 seconds; for a large file, put it on YouTube and send its address.

        POST /ads/google_adwords/media
        """
        return self._client._request(_OP_DELIVER_GOOGLE_ADS_MEDIA, {}, params, request_options)

    def show_google_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowGoogleAdsVideoParams],
    ) -> APIResponse[ShowGoogleAdsVideoResponse]:
        """The processing of a video uploaded to Google Ads

        Only answers for videos this account received via `POST /ads/google_adwords/media`; any other `id` is `404`. Once `ready`, name the video in ads by `asset_id`.

        GET /ads/google_adwords/videos/{id}
        """
        return self._client._request(_OP_SHOW_GOOGLE_ADS_VIDEO, {"id": id}, params, request_options)

    def list_ads_custom_conversions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCustomConversionsParams],
    ) -> APIResponse[ListAdsCustomConversionsResponse]:
        """The account's custom conversions

        A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.

        GET /ads/facebook_ads/custom-conversions
        """
        return self._client._request(_OP_LIST_ADS_CUSTOM_CONVERSIONS, {}, params, request_options)

    def create_ads_custom_conversion(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCustomConversionParams],
    ) -> APIResponse[CreateAdsCustomConversionResponse]:
        """Creates a custom conversion

        Defines a custom conversion by the rule that triggers it. The created conversion appears in the next listing without `refresh`.

        POST /ads/facebook_ads/custom-conversions
        """
        return self._client._request(_OP_CREATE_ADS_CUSTOM_CONVERSION, {}, params, request_options)

    def list_ads_audiences(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAudiencesParams],
    ) -> APIResponse[ListAdsAudiencesResponse]:
        """The account's custom audiences

        Read-only. Creating audiences and uploading user lists are not part of this version.

        GET /ads/audiences
        """
        return self._client._request(_OP_LIST_ADS_AUDIENCES, {}, params, request_options)

    def search_ads_targeting(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[SearchAdsTargetingParams],
    ) -> APIResponse[SearchAdsTargetingResponse]:
        """Searches interests, places, and behaviors

        Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out of "the merchant has to already know the id".**

        GET /ads/targeting/search
        """
        return self._client._request(_OP_SEARCH_ADS_TARGETING, {}, params, request_options)

    def list_google_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsCreativeLibraryParams],
    ) -> APIResponse[ListGoogleAdsCreativeLibraryResponse]:
        """The Google Ads account's image or YouTube video library

        The images or YouTube videos already in the Google Ads account, newest first, with the `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).

        GET /ads/google_adwords/library
        """
        return self._client._request(_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    def list_google_ads_conversion_actions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsConversionActionsParams],
    ) -> APIResponse[ListGoogleAdsConversionActionsResponse]:
        """The Google Ads account's conversion actions

        The enabled conversion actions of the account. Only on a Google Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/google_adwords/conversion-actions
        """
        return self._client._request(_OP_LIST_GOOGLE_ADS_CONVERSION_ACTIONS, {}, params, request_options)

    def deliver_pinterest_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverPinterestAdsMediaParams],
    ) -> APIResponse[DeliverPinterestAdsMediaResponse]:
        """Delivers an image or a video to the Pinterest Ads account

        Pinterest ads promote a Pin.

        POST /ads/pinterest_ads/media
        """
        return self._client._request(_OP_DELIVER_PINTEREST_ADS_MEDIA, {}, params, request_options)

    def list_pinterest_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestAdsCreativeLibraryParams],
    ) -> APIResponse[ListPinterestAdsCreativeLibraryResponse]:
        """The Pins of the Pinterest Ads account

        The standard image or video Pins of the account's owner (`type`), which ads promote, with the `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in seconds, and no `url`.

        GET /ads/pinterest_ads/library
        """
        return self._client._request(_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    def show_pinterest_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowPinterestAdsVideoParams],
    ) -> APIResponse[ShowPinterestAdsVideoResponse]:
        """The processing of a video delivered to Pinterest Ads

        Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so `thumbnail_url` is `null`.

        GET /ads/pinterest_ads/videos/{id}
        """
        return self._client._request(_OP_SHOW_PINTEREST_ADS_VIDEO, {"id": id}, params, request_options)

    def deliver_linked_in_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverLinkedInAdsMediaParams],
    ) -> APIResponse[DeliverLinkedInAdsMediaResponse]:
        """Delivers an image or a video to the LinkedIn Ads account

        Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library, owned by the organization the account advertises for. The connected member needs a role on that page (Administrator or Sponsored Content Poster), or it answers `422 organization_role_required`.

        POST /ads/linkedin_ads/media
        """
        return self._client._request(_OP_DELIVER_LINKED_IN_ADS_MEDIA, {}, params, request_options)

    def show_linked_in_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowLinkedInAdsVideoParams],
    ) -> APIResponse[ShowLinkedInAdsVideoResponse]:
        """The processing of a video delivered to LinkedIn Ads

        Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id` is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.

        GET /ads/linkedin_ads/videos/{id}
        """
        return self._client._request(_OP_SHOW_LINKED_IN_ADS_VIDEO, {"id": id}, params, request_options)

    def list_linked_in_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsCreativeLibraryParams],
    ) -> APIResponse[ListLinkedInAdsCreativeLibraryResponse]:
        """The LinkedIn Ads account's image or video library

        The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn` or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).

        GET /ads/linkedin_ads/library
        """
        return self._client._request(_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    def list_linked_in_ads_organizations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsOrganizationsParams],
    ) -> APIResponse[ListLinkedInAdsOrganizationsResponse]:
        """The organizations the LinkedIn Ads connection can publish ads as

        The LinkedIn organizations (company pages) the connected member administers or posts sponsored content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the page, so the member needs one of these roles on it: the page the ad account advertises for is left out when the member has none, and using it answers `422 organization_role_required`. Only on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/linkedin_ads/organizations
        """
        return self._client._request(_OP_LIST_LINKED_IN_ADS_ORGANIZATIONS, {}, params, request_options)

    def deliver_tik_tok_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverTikTokAdsMediaParams],
    ) -> APIResponse[DeliverTikTokAdsMediaResponse]:
        """Delivers a file to the TikTok Ads account

        Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says `ready`; TikTok usually takes from 30 seconds to 5 minutes.

        POST /ads/tiktok_ads/media
        """
        return self._client._request(_OP_DELIVER_TIK_TOK_ADS_MEDIA, {}, params, request_options)

    def show_tik_tok_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowTikTokAdsVideoParams],
    ) -> APIResponse[ShowTikTokAdsVideoResponse]:
        """The processing of a video delivered to TikTok Ads

        Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id` is `404`. Once `ready`, name the video in ads by this `id`.

        GET /ads/tiktok_ads/videos/{id}
        """
        return self._client._request(_OP_SHOW_TIK_TOK_ADS_VIDEO, {"id": id}, params, request_options)

    def list_tik_tok_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsCreativeLibraryParams],
    ) -> APIResponse[ListTikTokAdsCreativeLibraryResponse]:
        """The TikTok Ads account's image or video library

        The images or videos already in the TikTok Ads account, newest first, with the `image_id` or `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).

        GET /ads/tiktok_ads/library
        """
        return self._client._request(_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    def list_tik_tok_ads_identities(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsIdentitiesParams],
    ) -> APIResponse[ListTikTokAdsIdentitiesResponse]:
        """The TikTok Ads account's identities

        The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/tiktok_ads/identities
        """
        return self._client._request(_OP_LIST_TIK_TOK_ADS_IDENTITIES, {}, params, request_options)

    def deliver_chatgpt_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverChatgptAdsMediaParams],
    ) -> APIResponse[AdsChatgptMediaResponse]:
        """Delivers an image to the ChatGPT Ads account

        Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422 ads_unsupported_operation`.

        POST /ads/chatgpt_ads/media
        """
        return self._client._request(_OP_DELIVER_CHATGPT_ADS_MEDIA, {}, params, request_options)

    def get_chatgpt_ads_account(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetChatgptAdsAccountParams],
    ) -> APIResponse[GetChatgptAdsAccountResponse]:
        """The ChatGPT Ads ad account

        The account the connection's key belongs to: its currency, time zone, status and the review of its brand. **Check `review.status` before activating anything:** an account whose brand is still `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while it is `rejected` or the account is suspended.

        GET /ads/chatgpt_ads/account
        """
        return self._client._request(_OP_GET_CHATGPT_ADS_ACCOUNT, {}, params, request_options)


class PostsResourceWithResponse(SyncAPIResource):
    """`PostsResource`, returning an `APIResponse` with the status and headers."""

    def list_merchant_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantPostsParams],
    ) -> APIResponse[ListMerchantPostsResponse]:
        """Lists the posts of all your customers

        Your account overview: the posts of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters combine.

        GET /merchants/posts
        """
        return self._client._request(_OP_LIST_MERCHANT_POSTS, {}, params, request_options)

    def list_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPostsParams],
    ) -> APIResponse[ListPostsResponse]:
        """Lists the customer's posts

        All of the customer's posts, most recent first. Filters are optional and combine.

        GET /posts
        """
        return self._client._request(_OP_LIST_POSTS, {}, params, request_options)

    def create_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePostParams],
    ) -> APIResponse[CreatePostResponse]:
        """Publishes a post

        Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it via `GET /posts/{uuid}`.

        POST /posts
        """
        return self._client._request(_OP_CREATE_POST, {}, params, request_options)

    def show_post(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ShowPostResponse]:
        """A post and its publishing status

        `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or `failed` (with `publishing.error`).

        GET /posts/{uuid}
        """
        return self._client._request(_OP_SHOW_POST, {"uuid": uuid}, {}, request_options)

    def list_pinterest_boards(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardsParams],
    ) -> APIResponse[ListPinterestBoardsResponse]:
        """The Pinterest account's boards

        Read live from the network, all pages.

        GET /posts/pinterest/boards
        """
        return self._client._request(_OP_LIST_PINTEREST_BOARDS, {}, params, request_options)

    def create_pinterest_board(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardParams],
    ) -> APIResponse[CreatePinterestBoardResponse]:
        """Creates a board in the Pinterest account

        Creates it on the network and returns the board, without storing anything in Connect.

        POST /posts/pinterest/boards
        """
        return self._client._request(_OP_CREATE_PINTEREST_BOARD, {}, params, request_options)

    def list_pinterest_board_sections(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardSectionsParams],
    ) -> APIResponse[ListPinterestBoardSectionsResponse]:
        """A board's sections

        Read live from the network.

        GET /posts/pinterest/boards/{board_id}/sections
        """
        return self._client._request(_OP_LIST_PINTEREST_BOARD_SECTIONS, {"board_id": board_id}, params, request_options)

    def create_pinterest_board_section(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardSectionParams],
    ) -> APIResponse[CreatePinterestBoardSectionResponse]:
        """Creates a section in a board

        Creates it on the network and returns the section, without storing anything in Connect.

        POST /posts/pinterest/boards/{board_id}/sections
        """
        return self._client._request(_OP_CREATE_PINTEREST_BOARD_SECTION, {"board_id": board_id}, params, request_options)

    def list_instagram_audios(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListInstagramAudiosParams],
    ) -> APIResponse[ListInstagramAudiosResponse]:
        """Licensed music for an Instagram Reel

        Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of `POST /posts`. Only licensed music, never original sounds, which Instagram drops when publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.

        GET /posts/instagram/audios
        """
        return self._client._request(_OP_LIST_INSTAGRAM_AUDIOS, {}, params, request_options)

    def list_you_tube_categories(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListYouTubeCategoriesParams],
    ) -> APIResponse[ListYouTubeCategoriesResponse]:
        """The categories a YouTube video accepts

        Only assignable categories. Cached by region and language.

        GET /posts/youtube/categories
        """
        return self._client._request(_OP_LIST_YOU_TUBE_CATEGORIES, {}, params, request_options)

    def get_tik_tok_creator_info(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetTikTokCreatorInfoParams],
    ) -> APIResponse[GetTikTokCreatorInfoResponse]:
        """What a TikTok account allows to post

        Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when publishing. With `customer_integration`, the connection must be of the `integration_slug` in the path.

        GET /posts/{integration_slug}/creator-info
        """
        return self._client._request(_OP_GET_TIK_TOK_CREATOR_INFO, {"integration_slug": integration_slug}, params, request_options)

    def list_tik_tok_business_music(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokBusinessMusicParams],
    ) -> APIResponse[ListTikTokBusinessMusicResponse]:
        """The music a TikTok Business video can use

        The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists them. The `music_sound_id` of `POST /posts` is the track's `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.

        GET /posts/tiktok_business/music
        """
        return self._client._request(_OP_LIST_TIK_TOK_BUSINESS_MUSIC, {}, params, request_options)


class MediaResourceWithResponse(SyncAPIResource):
    """`MediaResource`, returning an `APIResponse` with the status and headers."""

    def list_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMediaParams],
    ) -> APIResponse[ListMediaResponse]:
        """Lists the customer's media

        Media still valid, most recent first.

        GET /media
        """
        return self._client._request(_OP_LIST_MEDIA, {}, params, request_options)

    def create_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateMediaParams],
    ) -> APIResponse[CreateMediaResponse]:
        """Uploads a file of up to 8 MB

        The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds `201` with the ready media and the `url`.

        POST /media
        """
        return self._client._request(_OP_CREATE_MEDIA, {}, params, request_options)

    def open_media_upload(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[OpenMediaUploadParams],
    ) -> APIResponse[OpenMediaUploadResponse]:
        """Opens an upload of a file in parts

        For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the size of each part and how many there are. Send each part via `PUT /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before `upload.expires_at`.

        POST /media/uploads
        """
        return self._client._request(_OP_OPEN_MEDIA_UPLOAD, {}, params, request_options)

    def show_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ShowMediaUploadResponse]:
        """The status of an upload in parts

        `received_parts` says which parts have already arrived, so you can resume an interrupted upload without sending everything again.

        GET /media/uploads/{uuid}
        """
        return self._client._request(_OP_SHOW_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options)

    def put_media_upload_part(
        self,
        uuid: Union[str, int],
        part: Union[str, int],
        data: bytes,
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[None]:
        """Uploads one part of the file

        The body is the raw content of the part (`application/octet-stream`), with exactly `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is read from it, and an unaccepted type is refused before anything is stored. After part 1, the others can go in any order and concurrently. Resending a part replaces the previous one. `Content-Length` is required and must be the exact part size: it is checked before the body is read. An image is at most 30 MB.

        PUT /media/uploads/{uuid}/parts/{part}
        """
        return self._client._request(_OP_PUT_MEDIA_UPLOAD_PART, {"uuid": uuid, "part": part}, {}, request_options, content=data)

    def complete_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[CompleteMediaUploadResponse]:
        """Assembles the parts and makes the media ready

        Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`: completing again responds `200` with the same media. Before it becomes ready, the whole file is checked: an image must end where its format says, and a video must be a sequence of MP4/MOV boxes from the first to the last byte. A file that fails is deleted and responds `422 media_content_invalid`.

        POST /media/uploads/{uuid}/complete
        """
        return self._client._request(_OP_COMPLETE_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options)

    def show_media(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ShowMediaResponse]:
        """A media item and its URL

        One of the customer's media items. The `url` is the same on every read, until `expires_at`. Media that has already expired responds `404`.

        GET /media/{uuid}
        """
        return self._client._request(_OP_SHOW_MEDIA, {"uuid": uuid}, {}, request_options)

    def list_merchant_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantMediaParams],
    ) -> APIResponse[ListMerchantMediaResponse]:
        """Lists the media of all your customers

        Your account overview: the still-valid media of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` narrows the list.

        GET /merchants/media
        """
        return self._client._request(_OP_LIST_MERCHANT_MEDIA, {}, params, request_options)


class WebhooksResourceWithResponse(SyncAPIResource):
    """`WebhooksResource`, returning an `APIResponse` with the status and headers."""

    def list_webhook_endpoints(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListWebhookEndpointsResponse]:
        """Lists your webhook endpoints

        The addresses your account has registered, with the health status of each. An endpoint belongs to the account, not the customer: it receives events from all your customers. Also included: the events your account can subscribe to and the endpoint limit.

        GET /webhooks/endpoints
        """
        return self._client._request(_OP_LIST_WEBHOOK_ENDPOINTS, {}, {}, request_options)

    def create_webhook_endpoint(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookEndpointParams],
    ) -> APIResponse[CreateWebhookEndpointResponse]:
        """Registers a webhook endpoint

        Starts delivering the chosen events to the given address. The response includes the `secret` that signs deliveries, and this is the only time it appears: store it. If you lose it, generate another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is refused with 422 and `error_code: validation_error`.

        POST /webhooks/endpoints
        """
        return self._client._request(_OP_CREATE_WEBHOOK_ENDPOINT, {}, params, request_options)

    def get_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetWebhookEndpointResponse]:
        """Shows a webhook endpoint

        The endpoint and its health status. This is where you see whether it was disabled due to failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes back in this response.

        GET /webhooks/endpoints/{uuid}
        """
        return self._client._request(_OP_GET_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)

    def update_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookEndpointParams],
    ) -> APIResponse[UpdateWebhookEndpointResponse]:
        """Changes a webhook endpoint

        Changes the address, events, or description, or turns the endpoint on and off. `active: false` stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure count, but does not resend what was lost while it was off.

        PUT /webhooks/endpoints/{uuid}
        """
        return self._client._request(_OP_UPDATE_WEBHOOK_ENDPOINT, {"uuid": uuid}, params, request_options)

    def delete_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[DeleteWebhookEndpointResponse]:
        """Removes a webhook endpoint

        Stops delivering to this address immediately, including scheduled attempts.

        DELETE /webhooks/endpoints/{uuid}
        """
        return self._client._request(_OP_DELETE_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)

    def rotate_webhook_endpoint_secret(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[RotateWebhookEndpointSecretResponse]:
        """Generates a new secret

        Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period each delivery carries two `v1` signatures in the header, one per secret, so you can switch without losing events. The response is the only one that includes the new secret.

        POST /webhooks/endpoints/{uuid}/rotate-secret
        """
        return self._client._request(_OP_ROTATE_WEBHOOK_ENDPOINT_SECRET, {"uuid": uuid}, {}, request_options)

    def test_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[TestWebhookEndpointResponse]:
        """Sends a test event

        Sends now, and waits for the response, the most recent event in your account of the first type the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The response shows what your address returned. Limit of 10 tests per minute.

        POST /webhooks/endpoints/{uuid}/test
        """
        return self._client._request(_OP_TEST_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)

    def list_webhook_deliveries(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListWebhookDeliveriesResponse]:
        """Lists the latest deliveries

        The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with increasing `attempt`. History is kept for 30 days.

        GET /webhooks/endpoints/{uuid}/deliveries
        """
        return self._client._request(_OP_LIST_WEBHOOK_DELIVERIES, {"uuid": uuid}, {}, request_options)

    def redeliver_webhook_delivery(
        self,
        uuid: Union[str, int],
        delivery: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[RedeliverWebhookDeliveryResponse]:
        """Resends a delivery that exhausted its attempts

        Restarts the full attempt cycle for an event. Only the event's most recent attempt can be resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422, including when the event already has a cycle in progress. Sending happens in the background: track it through the deliveries list.

        POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
        """
        return self._client._request(_OP_REDELIVER_WEBHOOK_DELIVERY, {"uuid": uuid, "delivery": delivery}, {}, request_options)

    def list_webhook_subscriptions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListWebhookSubscriptionsParams],
    ) -> APIResponse[ListWebhookSubscriptionsResponse]:
        """Lists your webhooks

        The addresses your account has registered to receive events. A webhook belongs to the account, not the customer: a single address receives events from all your customers.

        GET /webhook-subscriptions

        Deprecated.
        """
        return self._client._request(_OP_LIST_WEBHOOK_SUBSCRIPTIONS, {}, params, request_options)

    def create_webhook_subscription(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookSubscriptionParams],
    ) -> APIResponse[CreateWebhookSubscriptionResponse]:
        """Registers a webhook

        Starts delivering the chosen events to the given address. Deliveries are signed: verify the signature before trusting the body.

        POST /webhook-subscriptions

        Deprecated.
        """
        return self._client._request(_OP_CREATE_WEBHOOK_SUBSCRIPTION, {}, params, request_options)

    def get_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetWebhookSubscriptionResponse]:
        """Shows a webhook

        A registration in your account.

        GET /webhook-subscriptions/{id}

        Deprecated.
        """
        return self._client._request(_OP_GET_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options)

    def update_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookSubscriptionParams],
    ) -> APIResponse[UpdateWebhookSubscriptionResponse]:
        """Updates a webhook

        Send only what changes. `PATCH` does the same.

        PUT /webhook-subscriptions/{id}

        Deprecated.
        """
        return self._client._request(_OP_UPDATE_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options)

    def patch_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchWebhookSubscriptionParams],
    ) -> APIResponse[PatchWebhookSubscriptionResponse]:
        """Updates a webhook

        Identical to `PUT` on this same route.

        PATCH /webhook-subscriptions/{id}

        Deprecated.
        """
        return self._client._request(_OP_PATCH_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options)

    def delete_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a webhook

        Stops delivering to this address. Events already delivered are not affected.

        DELETE /webhook-subscriptions/{id}

        Deprecated.
        """
        return self._client._request(_OP_DELETE_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options)


class ToolkitsResourceWithResponse(SyncAPIResource):
    """`ToolkitsResource`, returning an `APIResponse` with the status and headers."""

    def list_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitsParams],
    ) -> APIResponse[ListToolkitsResponse]:
        """The toolkit catalog

        The apps Connect reaches via toolkit: each is described by a spec and executed by a generic engine, without the depth of a `GET /integrations` platform. The apps are the same for every merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say what your account can connect right now.

        GET /toolkits
        """
        return self._client._request(_OP_LIST_TOOLKITS, {}, params, request_options)

    def get_toolkit(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetToolkitResponse]:
        """A toolkit

        The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the customer, and the host variables (`base_url_params`) the customer fills in when connecting, such as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app and the `callback_url` to register in it.

        GET /toolkits/{toolkit_slug}
        """
        return self._client._request(_OP_GET_TOOLKIT, {"toolkit_slug": toolkit_slug}, {}, request_options)

    def list_toolkit_tools(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitToolsParams],
    ) -> APIResponse[ListToolkitToolsResponse]:
        """A toolkit's tools

        What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution receives and `output` the JSON Schema of what the app answers: they are what you hand to an agent so it can pick the tool, fill in the call and read the result. `access` says what the tool does to the account, whatever its `method`; `recommended` marks the ones to start with and `deprecated` the ones the app is retiring.

        GET /toolkits/{toolkit_slug}/tools
        """
        return self._client._request(_OP_LIST_TOOLKIT_TOOLS, {"toolkit_slug": toolkit_slug}, params, request_options)

    def get_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetToolResponse]:
        """A tool

        A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of its `arguments` and of what the app answers, and the essentials of that answer. The texts come in the language of `Accept-Language`.

        GET /tools/{tool_slug}
        """
        return self._client._request(_OP_GET_TOOL, {"tool_slug": tool_slug}, {}, request_options)

    def list_customer_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListCustomerToolkitsResponse]:
        """The customer's toolkit connections

        Each connection is an account of an app the customer linked through a toolkit, via the session or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in `customer_toolkit`. No secret leaves here.

        GET /customer-toolkits
        """
        return self._client._request(_OP_LIST_CUSTOMER_TOOLKITS, {}, {}, request_options)

    def create_customer_toolkit(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerToolkitParams],
    ) -> APIResponse[CreateCustomerToolkitResponse]:
        """Connects with a key, no UI

        For the merchant that already has the customer's key: the same connection the session makes, without the form. Connect sends the credential to the app once, to identify the account, and only then stores it.

        POST /customer-toolkits
        """
        return self._client._request(_OP_CREATE_CUSTOMER_TOOLKIT, {}, params, request_options)

    def get_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerToolkitResponse]:
        """A toolkit connection

        The connection by `uuid`. A connection of another customer, from the same merchant or not, responds 404.

        GET /customer-toolkits/{uuid}
        """
        return self._client._request(_OP_GET_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options)

    def update_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerToolkitParams],
    ) -> APIResponse[UpdateCustomerToolkitResponse]:
        """Changes what a toolkit connection allows

        Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of what was there, nothing is merged, and the credential, the account and the `status` stay as they are: it works on an `expired` connection too.

        PATCH /customer-toolkits/{uuid}
        """
        return self._client._request(_OP_UPDATE_CUSTOMER_TOOLKIT, {"uuid": uuid}, params, request_options)

    def delete_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a toolkit connection

        Deletes the connection and the credential stored with it. The app is not notified: the key or consent remain valid there, and the customer revokes them in the app itself if they want.

        DELETE /customer-toolkits/{uuid}
        """
        return self._client._request(_OP_DELETE_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options)

    def execute_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ExecuteToolParams],
    ) -> APIResponse[ExecuteToolResponse]:
        """Executes a tool

        Calls the app on the customer's account, once, without retry and without idempotency: Connect is a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app accepts is up to the app.

        POST /tools/{tool_slug}/execute
        """
        return self._client._request(_OP_EXECUTE_TOOL, {"tool_slug": tool_slug}, params, request_options)

    def get_toolkit_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetToolkitExecutionResponse]:
        """An execution

        The record of one of the customer's executions: what was asked of the app, what it responded and how long it took. Without the headers sent. Another customer's execution responds 404.

        GET /tools/executions/{uuid}
        """
        return self._client._request(_OP_GET_TOOLKIT_EXECUTION, {"uuid": uuid}, {}, request_options)

    def list_merchant_tool_executions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantToolExecutionsParams],
    ) -> APIResponse[ListMerchantToolExecutionsResponse]:
        """Lists tool executions across all your customers

        The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never credentials: one that isn't yours responds 403. It's the same row as `GET /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET /merchants/tools/executions/{uuid}`.

        GET /merchants/tools/executions
        """
        return self._client._request(_OP_LIST_MERCHANT_TOOL_EXECUTIONS, {}, params, request_options)

    def get_merchant_tool_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantToolExecutionResponse]:
        """A tool execution of any of your customers

        One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another merchant, or of a customer you removed, responds 404.

        GET /merchants/tools/executions/{uuid}
        """
        return self._client._request(_OP_GET_MERCHANT_TOOL_EXECUTION, {"uuid": uuid}, {}, request_options)


class MerchantResource(SyncAPIResource):
    """The account that integrates"""

    @cached_property
    def with_response(self) -> MerchantResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return MerchantResourceWithResponse(self._client)

    def get_merchant_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantSettingsResponse:
        """The account, its limits and the enabled platforms

        The smoke test of a new integration: 200 here means the key is valid, the account is active and the API is responding.

        GET /merchants/settings
        """
        return cast(GetMerchantSettingsResponse, self._client._request(_OP_GET_MERCHANT_SETTINGS, {}, {}, request_options).data)

    def get_merchant_stats(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantStatsResponse:
        """Account totals

        How many customers, connections (and how many of them expired), posts, ads and tool executions your account has in Connect, counted at request time. There is no period: these are all-time totals.

        GET /merchants/stats
        """
        return cast(GetMerchantStatsResponse, self._client._request(_OP_GET_MERCHANT_STATS, {}, {}, request_options).data)

    def list_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListIntegrationsResponse:
        """The Connect platform catalog

        Everything Connect can collect, enabled for this account or not. What the merchant's plan enables is in `available_integrations` of `/merchants/settings`, and that subset is what they can offer their customers.

        GET /integrations
        """
        return cast(ListIntegrationsResponse, self._client._request(_OP_LIST_INTEGRATIONS, {}, {}, request_options).data)


class MerchantCredentialsResource(SyncAPIResource):
    """Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to the Meta integrations (`facebook_ads`, `facebook` and `instagram_business` with Facebook Login and the Meta app's App ID and App Secret; `instagram` with Instagram Login and the Instagram app's), to the other native integrations whose login is OAuth with a client id and secret (LinkedIn, Google, Ti…"""

    @cached_property
    def with_response(self) -> MerchantCredentialsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return MerchantCredentialsResourceWithResponse(self._client)

    def get_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantCredentialResponse:
        """Shows the credential of an integration or toolkit

        The app registered for this integration or toolkit, without the `client_secret`. Includes the `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active connections it has issued.

        GET /merchants/credentials/{integration_slug}
        """
        return cast(GetMerchantCredentialResponse, self._client._request(_OP_GET_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options).data)

    def create_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> CreateMerchantCredentialResponse:
        """Registers your app for a native integration or an OAuth toolkit

        From here on, every new connection your customers make in this integration goes through your app: the consent screen shows your brand and API usage counts against your quota. Existing connections stay on the Reportei app until they are redone. Before registering, add the `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business login settings"). Your app must already be approved by the provider for the permissions the integration asks for, or send your own list…

        POST /merchants/credentials/{integration_slug}
        """
        return cast(CreateMerchantCredentialResponse, self._client._request(_OP_CREATE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options).data)

    def replace_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> ReplaceMerchantCredentialResponse:
        """Replaces the credential of an integration or toolkit

        Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the `client_id` means changing apps**, so every active connection issued by the previous app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces the API key; there is no connection to invalidate.

        PUT /merchants/credentials/{integration_slug}
        """
        return cast(ReplaceMerchantCredentialResponse, self._client._request(_OP_REPLACE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options).data)

    def delete_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> DeleteMerchantCredentialResponse:
        """Removes the credential of an integration or toolkit

        For a native integration, new connections go back to using the Reportei app. A toolkit has no Reportei app: a toolkit that only connects via OAuth stops connecting until you register another app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by key. Every active connection issued by your app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`, removes the API key, and LLM gate…

        DELETE /merchants/credentials/{integration_slug}
        """
        return cast(DeleteMerchantCredentialResponse, self._client._request(_OP_DELETE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options).data)


class CustomersResource(SyncAPIResource):
    """The merchant's customers"""

    @cached_property
    def with_response(self) -> CustomersResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return CustomersResourceWithResponse(self._client)

    def list_customers(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersParams],
    ) -> ListCustomersResponse:
        """Lists the merchant's customers

        Always restricted to the authenticated account's customers.

        GET /customers
        """
        return cast(ListCustomersResponse, self._client._request(_OP_LIST_CUSTOMERS, {}, params, request_options).data)

    def list_customers_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersParams],
    ) -> Iterator[Customer]:
        """Every item of `list_customers`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_CUSTOMERS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_CUSTOMERS, fetch, params)

    def create_customer(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerParams],
    ) -> CreateCustomerResponse:
        """Creates a customer

        **The response carries `api_token`, and this is the only time it appears.** It is the value of that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to recover it. Persist it alongside the customer record, in the same transaction in which you create it.

        POST /customers
        """
        return cast(CreateCustomerResponse, self._client._request(_OP_CREATE_CUSTOMER, {}, params, request_options).data)

    def get_customer_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerSettingsResponse:
        """The token's customer, with their connections

        Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover what the customer connected and the `uuid` of each connection, which is what the metrics endpoints ask for.

        GET /customers/settings
        """
        return cast(GetCustomerSettingsResponse, self._client._request(_OP_GET_CUSTOMER_SETTINGS, {}, {}, request_options).data)

    def get_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """A customer

        The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all of them at once.

        GET /customers/{uuid}
        """
        return cast(GetCustomerResponse, self._client._request(_OP_GET_CUSTOMER, {"uuid": uuid}, {}, request_options).data)

    def update_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerParams],
    ) -> UpdateCustomerResponse:
        """Renames a customer

        `name` is required on `PATCH` too: there is no partial update.

        PUT /customers/{uuid}
        """
        return cast(UpdateCustomerResponse, self._client._request(_OP_UPDATE_CUSTOMER, {"uuid": uuid}, params, request_options).data)

    def patch_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchCustomerParams],
    ) -> PatchCustomerResponse:
        """Renames a customer

        Identical to `PUT` on this same route: the application registers both verbs on the same handler.

        PATCH /customers/{uuid}
        """
        return cast(PatchCustomerResponse, self._client._request(_OP_PATCH_CUSTOMER, {"uuid": uuid}, params, request_options).data)

    def delete_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a customer and their connections

        Irreversible, and cascades to the connections. That customer's token stops working. A customer with posts, media or ads is not removed.

        DELETE /customers/{uuid}
        """
        return cast(SuccessMessage, self._client._request(_OP_DELETE_CUSTOMER, {"uuid": uuid}, {}, request_options).data)

    def update_customer_payment_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerPaymentStatusParams],
    ) -> SuccessMessage:
        """Marks the customer as paying, or unmarks them

        **Legacy:** only for merchants still billed per paying customer. For every other merchant the customer is created as paying.

        POST /customers/{uuid}/update-payment-status

        Deprecated.
        """
        return cast(SuccessMessage, self._client._request(_OP_UPDATE_CUSTOMER_PAYMENT_STATUS, {"uuid": uuid}, params, request_options).data)

    def list_customers_with_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersWithIntegrationsParams],
    ) -> ListCustomersWithIntegrationsResponse:
        """Lists your customers with each one's connections

        The same list as `GET /customers`, with connections embedded: each customer's `integrations` and the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per customer when you just want an overview.

        GET /customers/integrations
        """
        return cast(ListCustomersWithIntegrationsResponse, self._client._request(_OP_LIST_CUSTOMERS_WITH_INTEGRATIONS, {}, params, request_options).data)


class CustomerIntegrationsResource(SyncAPIResource):
    """A customer's connections to the platforms"""

    @cached_property
    def with_response(self) -> CustomerIntegrationsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return CustomerIntegrationsResourceWithResponse(self._client)

    def create_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateIntegrationSessionParams],
    ) -> CreateIntegrationSessionResponse:
        """Opens the screen where the customer authorizes their accounts

        Returns `session_link`. Send the customer to that URL: that's where they log in to the platform and choose the accounts, without you implementing OAuth.

        POST /customer-integrations/session
        """
        return cast(CreateIntegrationSessionResponse, self._client._request(_OP_CREATE_INTEGRATION_SESSION, {}, params, request_options).data)

    def list_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> IntegrationSessionAccounts:
        """Lists the accounts the customer just authorized

        For a session created with `skip_session_screen: true`, after the customer returns to your `redirect_url`. Lists every account the customer's login reaches on that platform, and only the ones of the authorization this session started. Show them in your own picker and send the chosen ones to `POST` on this same path.

        GET /customer-integrations/session/{uuid}/accounts
        """
        return cast(IntegrationSessionAccounts, self._client._request(_OP_LIST_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, {}, request_options).data)

    def connect_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ConnectIntegrationSessionAccountsParams],
    ) -> ConnectIntegrationSessionAccountsResponse:
        """Connects the accounts chosen from the authorization

        Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session. Each id must be one that `GET` on this same path listed: an account outside the authorization is refused.

        POST /customer-integrations/session/{uuid}/accounts
        """
        return cast(ConnectIntegrationSessionAccountsResponse, self._client._request(_OP_CONNECT_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, params, request_options).data)

    def list_customer_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomerIntegrationsParams],
    ) -> ListCustomerIntegrationsResponse:
        """Lists the customer's connections

        The connections of the `x-customer-token`'s customer, and the only way to discover each one's `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer returns from the authorization session.

        GET /customer-integrations
        """
        return cast(ListCustomerIntegrationsResponse, self._client._request(_OP_LIST_CUSTOMER_INTEGRATIONS, {}, params, request_options).data)

    def list_customer_integrations_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomerIntegrationsParams],
    ) -> Iterator[CustomerIntegration]:
        """Every item of `list_customer_integrations`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_CUSTOMER_INTEGRATIONS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_CUSTOMER_INTEGRATIONS, fetch, params)

    def get_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerIntegrationResponse:
        """A customer connection

        The connection must belong to the `x-customer-token`'s customer.

        GET /customer-integrations/{uuid}
        """
        return cast(GetCustomerIntegrationResponse, self._client._request(_OP_GET_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options).data)

    def delete_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteCustomerIntegrationParams],
    ) -> SuccessMessage:
        """Removes a customer connection

        **This endpoint authenticates differently from all the others.** It doesn't use `Authorization: Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id` in the query string. It's the endpoint the authorization screen itself calls, and the connection must belong to that session's customer.

        DELETE /customer-integrations/{uuid}
        """
        return cast(SuccessMessage, self._client._request(_OP_DELETE_CUSTOMER_INTEGRATION, {"uuid": uuid}, params, request_options).data)

    def remove_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a customer connection from your server

        Removes the connection for good, with the merchant key and the customer token, without an integration session. The connection must belong to the `x-customer-token`'s customer. Revoking or removing a connection doesn't take it off billing automatically: the period it was used is charged, and the lower price applies from the next renewal.

        DELETE /customers/integrations/{uuid}
        """
        return cast(SuccessMessage, self._client._request(_OP_REMOVE_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options).data)

    def update_customer_integration_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerIntegrationStatusParams],
    ) -> UpdateCustomerIntegrationStatusResponse:
        """Changes a connection's status

        Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you already know, for example, that your customer revoked access on the network side, or to pause a connection you don't want to use for now.

        POST /customer-integrations/{uuid}/update-status
        """
        return cast(UpdateCustomerIntegrationStatusResponse, self._client._request(_OP_UPDATE_CUSTOMER_INTEGRATION_STATUS, {"uuid": uuid}, params, request_options).data)

    def create_shared_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateSharedIntegrationSessionParams],
    ) -> CreateSharedIntegrationSessionResponse:
        """Creates a shared integration session

        Variant of `POST /customer-integrations/session` for when **the same source account** will be linked to several of your customers at once. Instead of one session per customer, you list the customer + source id pairs and get a single link.

        POST /customer-integrations/session-shared
        """
        return cast(CreateSharedIntegrationSessionResponse, self._client._request(_OP_CREATE_SHARED_INTEGRATION_SESSION, {}, params, request_options).data)


class MetricsResource(SyncAPIResource):
    """Reading a connection's metrics"""

    @cached_property
    def with_response(self) -> MetricsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return MetricsResourceWithResponse(self._client)

    def list_metric_definitions(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMetricDefinitionsParams],
    ) -> ListMetricDefinitionsResponse:
        """The metrics a platform offers

        A platform's catalog: every available `reference_key`, with its default `component`, `metrics`, and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items: start with `recommended=true`, which returns only the main ones, in the order of Reportei's default report for that platform. To request a different value or breakdown, swap `metrics`/`dimensions` for keys from `meta.setup`.

        GET /metrics/{integration_slug}
        """
        return cast(ListMetricDefinitionsResponse, self._client._request(_OP_LIST_METRIC_DEFINITIONS, {"integration_slug": integration_slug}, params, request_options).data)

    def get_metrics(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsParams],
    ) -> GetMetricsResponse:
        """Reads metrics from a connection

        Synchronous. For long periods or many metrics, prefer the async version: here the request stays open while collection happens.

        POST /metrics/get-data
        """
        return cast(GetMetricsResponse, self._client._request(_OP_GET_METRICS, {}, params, request_options).data)

    def get_metrics_async(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsAsyncParams],
    ) -> GetMetricsAsyncResponse:
        """Requests metrics and receives them by webhook

        Responds immediately with a `request_id` and delivers the metrics later, as a webhook event. This is the recommended path for long periods.

        POST /metrics/get-data-async
        """
        return cast(GetMetricsAsyncResponse, self._client._request(_OP_GET_METRICS_ASYNC, {}, params, request_options).data)


class AdsResource(SyncAPIResource):
    """Ad management in your customers' ad accounts."""

    @cached_property
    def with_response(self) -> AdsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AdsResourceWithResponse(self._client)

    def list_merchant_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsCampaignsParams],
    ) -> ListMerchantAdsCampaignsResponse:
        """Lists the campaigns of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/campaigns
        """
        return cast(ListMerchantAdsCampaignsResponse, self._client._request(_OP_LIST_MERCHANT_ADS_CAMPAIGNS, {}, params, request_options).data)

    def list_merchant_ads_campaigns_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsCampaignsParams],
    ) -> Iterator[AdsCampaign]:
        """Every item of `list_merchant_ads_campaigns`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MERCHANT_ADS_CAMPAIGNS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MERCHANT_ADS_CAMPAIGNS, fetch, params)

    def list_merchant_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsAdsetsParams],
    ) -> ListMerchantAdsAdsetsResponse:
        """Lists the ad sets of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/adsets
        """
        return cast(ListMerchantAdsAdsetsResponse, self._client._request(_OP_LIST_MERCHANT_ADS_ADSETS, {}, params, request_options).data)

    def list_merchant_ads_adsets_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsAdsetsParams],
    ) -> Iterator[AdsAdset]:
        """Every item of `list_merchant_ads_adsets`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MERCHANT_ADS_ADSETS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MERCHANT_ADS_ADSETS, fetch, params)

    def list_merchant_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsParams],
    ) -> ListMerchantAdsResponse:
        """Lists the ads of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads
        """
        return cast(ListMerchantAdsResponse, self._client._request(_OP_LIST_MERCHANT_ADS, {}, params, request_options).data)

    def list_merchant_ads_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsParams],
    ) -> Iterator[AdsAd]:
        """Every item of `list_merchant_ads`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MERCHANT_ADS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MERCHANT_ADS, fetch, params)

    def get_ads_options(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsOptionsParams],
    ) -> AdsOptions:
        """The vocabulary of an ads integration

        What the integration accepts, level by level: the values of the common fields and the block only it knows. Does not depend on a connection.

        GET /ads/options
        """
        return cast(AdsOptions, self._client._request(_OP_GET_ADS_OPTIONS, {}, params, request_options).data)

    def list_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCampaignsParams],
    ) -> ListAdsCampaignsResponse:
        """Lists campaigns

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/campaigns
        """
        return cast(ListAdsCampaignsResponse, self._client._request(_OP_LIST_ADS_CAMPAIGNS, {}, params, request_options).data)

    def list_ads_campaigns_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCampaignsParams],
    ) -> Iterator[AdsCampaign]:
        """Every item of `list_ads_campaigns`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_ADS_CAMPAIGNS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_ADS_CAMPAIGNS, fetch, params)

    def create_ads_campaign(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCampaignParams],
    ) -> CreateAdsCampaignResponse:
        """Creates a campaign

        Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO); without it, on each ad set (ABO).

        POST /ads/campaigns
        """
        return cast(CreateAdsCampaignResponse, self._client._request(_OP_CREATE_ADS_CAMPAIGN, {}, params, request_options).data)

    def get_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsCampaignParams],
    ) -> GetAdsCampaignResponse:
        """A campaign

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/campaigns/{id}
        """
        return cast(GetAdsCampaignResponse, self._client._request(_OP_GET_ADS_CAMPAIGN, {"id": id}, params, request_options).data)

    def update_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsCampaignParams],
    ) -> UpdateAdsCampaignResponse:
        """Updates a campaign

        Works for any campaign in the account. One created outside Connect enters the database on this write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/campaigns/{id}
        """
        return cast(UpdateAdsCampaignResponse, self._client._request(_OP_UPDATE_ADS_CAMPAIGN, {"id": id}, params, request_options).data)

    def delete_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsCampaignParams],
    ) -> AdsDeleted:
        """Deletes a campaign

        Takes its ad sets and ads with it, in the integration and in the Connect database.

        DELETE /ads/campaigns/{id}
        """
        return cast(AdsDeleted, self._client._request(_OP_DELETE_ADS_CAMPAIGN, {"id": id}, params, request_options).data)

    def duplicate_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateCampaignParams],
    ) -> DuplicateCampaignResponse:
        """Duplicates a campaign

        Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status: active` activates it once it exists.

        POST /ads/campaigns/{id}/duplicate
        """
        return cast(DuplicateCampaignResponse, self._client._request(_OP_DUPLICATE_CAMPAIGN, {"id": id}, params, request_options).data)

    def duplicate_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdsetParams],
    ) -> DuplicateAdsetResponse:
        """Duplicates an ad set

        Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own campaign, without it). Audience, placements, optimization and promoted object come from the source; name, budget and schedule can change. It is created paused; `status: active` activates it once it exists.

        POST /ads/adsets/{id}/duplicate
        """
        return cast(DuplicateAdsetResponse, self._client._request(_OP_DUPLICATE_ADSET, {"id": id}, params, request_options).data)

    def list_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAdsetsParams],
    ) -> ListAdsAdsetsResponse:
        """Lists ad sets

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/adsets
        """
        return cast(ListAdsAdsetsResponse, self._client._request(_OP_LIST_ADS_ADSETS, {}, params, request_options).data)

    def list_ads_adsets_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAdsetsParams],
    ) -> Iterator[AdsAdset]:
        """Every item of `list_ads_adsets`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_ADS_ADSETS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_ADS_ADSETS, fetch, params)

    def create_ads_adset(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsAdsetParams],
    ) -> CreateAdsAdsetResponse:
        """Creates an ad set

        In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        POST /ads/adsets
        """
        return cast(CreateAdsAdsetResponse, self._client._request(_OP_CREATE_ADS_ADSET, {}, params, request_options).data)

    def get_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsAdsetParams],
    ) -> GetAdsAdsetResponse:
        """An ad set

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/adsets/{id}
        """
        return cast(GetAdsAdsetResponse, self._client._request(_OP_GET_ADS_ADSET, {"id": id}, params, request_options).data)

    def update_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsAdsetParams],
    ) -> UpdateAdsAdsetResponse:
        """Updates an ad set

        Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/adsets/{id}
        """
        return cast(UpdateAdsAdsetResponse, self._client._request(_OP_UPDATE_ADS_ADSET, {"id": id}, params, request_options).data)

    def delete_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsAdsetParams],
    ) -> AdsDeleted:
        """Deletes an ad set

        Takes its ads with it.

        DELETE /ads/adsets/{id}
        """
        return cast(AdsDeleted, self._client._request(_OP_DELETE_ADS_ADSET, {"id": id}, params, request_options).data)

    def list_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsParams],
    ) -> ListAdsResponse:
        """Lists ads

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads
        """
        return cast(ListAdsResponse, self._client._request(_OP_LIST_ADS, {}, params, request_options).data)

    def list_ads_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsParams],
    ) -> Iterator[AdsAd]:
        """Every item of `list_ads`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_ADS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_ADS, fetch, params)

    def create_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsParams],
    ) -> CreateAdsResponse:
        """Creates an ad and the tree above it

        A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.

        POST /ads
        """
        return cast(CreateAdsResponse, self._client._request(_OP_CREATE_ADS, {}, params, request_options).data)

    def boost_ads_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[BoostAdsPostParams],
    ) -> BoostAdsPostResponse:
        """Boosts a post

        The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from the post.

        POST /ads/boost
        """
        return cast(BoostAdsPostResponse, self._client._request(_OP_BOOST_ADS_POST, {}, params, request_options).data)

    def validate_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ValidateAdsParams],
    ) -> AdsValidation:
        """Validates the tree without creating anything

        The same body as `POST /ads`. The integration validates each level; those that depend on a parent that doesn't exist yet come back `skipped`. Does not record an operation and does not need an `Idempotency-Key`.

        POST /ads/validate
        """
        return cast(AdsValidation, self._client._request(_OP_VALIDATE_ADS, {}, params, request_options).data)

    def get_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdParams],
    ) -> GetAdResponse:
        """An ad

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/{id}
        """
        return cast(GetAdResponse, self._client._request(_OP_GET_AD, {"id": id}, params, request_options).data)

    def update_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdParams],
    ) -> UpdateAdResponse:
        """Updates an ad

        Name, status, and texts. A boosted ad cannot swap its creative (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story version (`asset_feed_creative_not_replaceable`).

        PATCH /ads/{id}
        """
        return cast(UpdateAdResponse, self._client._request(_OP_UPDATE_AD, {"id": id}, params, request_options).data)

    def delete_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdParams],
    ) -> AdsDeleted:
        """Deletes an ad

        The ad set and campaign remain.

        DELETE /ads/{id}
        """
        return cast(AdsDeleted, self._client._request(_OP_DELETE_AD, {"id": id}, params, request_options).data)

    def duplicate_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdParams],
    ) -> DuplicateAdResponse:
        """Duplicates an ad

        The copy is always created paused, in the same ad set.

        POST /ads/{id}/duplicate
        """
        return cast(DuplicateAdResponse, self._client._request(_OP_DUPLICATE_AD, {"id": id}, params, request_options).data)

    def list_ads_pages(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPagesParams],
    ) -> ListAdsPagesResponse:
        """The pages the connection manages

        Each page includes the Instagram account linked to it, which is what an ad needs to publish through both.

        GET /ads/facebook_ads/pages
        """
        return cast(ListAdsPagesResponse, self._client._request(_OP_LIST_ADS_PAGES, {}, params, request_options).data)

    def list_ads_instagram_accounts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsInstagramAccountsParams],
    ) -> ListAdsInstagramAccountsResponse:
        """The ad account's Instagram accounts

        The accounts this ad account can use to publish.

        GET /ads/facebook_ads/instagram-accounts
        """
        return cast(ListAdsInstagramAccountsResponse, self._client._request(_OP_LIST_ADS_INSTAGRAM_ACCOUNTS, {}, params, request_options).data)

    def list_ads_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPostsParams],
    ) -> ListAdsPostsResponse:
        """The organic content that can be boosted

        Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts. With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.

        GET /ads/facebook_ads/posts
        """
        return cast(ListAdsPostsResponse, self._client._request(_OP_LIST_ADS_POSTS, {}, params, request_options).data)

    def list_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCreativeLibraryParams],
    ) -> ListAdsCreativeLibraryResponse:
        """The ad account's image or video library

        The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or `id`). Deleted images are left out.

        GET /ads/facebook_ads/library
        """
        return cast(ListAdsCreativeLibraryResponse, self._client._request(_OP_LIST_ADS_CREATIVE_LIBRARY, {}, params, request_options).data)

    def list_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCreativeLibraryParams],
    ) -> Iterator[CreativeLibraryItem]:
        """Every item of `list_ads_creative_library`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_ADS_CREATIVE_LIBRARY, fetch, params)

    def list_ads_pixels(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelsParams],
    ) -> ListAdsPixelsResponse:
        """The ad account's pixels

        A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for conversion.

        GET /ads/facebook_ads/pixels
        """
        return cast(ListAdsPixelsResponse, self._client._request(_OP_LIST_ADS_PIXELS, {}, params, request_options).data)

    def list_ads_pixel_events(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelEventsParams],
    ) -> ListAdsPixelEventsResponse:
        """The events a pixel has recorded

        Count over the last **90 days**, the window the integration uses so rare events don't disappear.

        GET /ads/facebook_ads/pixels/{id}/events
        """
        return cast(ListAdsPixelEventsResponse, self._client._request(_OP_LIST_ADS_PIXEL_EVENTS, {"id": id}, params, request_options).data)

    def deliver_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverAdsMediaParams],
    ) -> DeliverAdsMediaResponse:
        """Delivers a file to the ad account

        Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per account and reuse it in as many ads as you want: that's how a creative with a feed version and a story version references each file. The image is ready immediately; the video starts as `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect stores nothing: store the `hash` or the `id` yourself.

        POST /ads/facebook_ads/media
        """
        return cast(DeliverAdsMediaResponse, self._client._request(_OP_DELIVER_ADS_MEDIA, {}, params, request_options).data)

    def show_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowAdsVideoParams],
    ) -> ShowAdsVideoResponse:
        """The processing of a delivered video

        Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id` is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame chosen by the network, used as the ad's thumbnail.

        GET /ads/facebook_ads/videos/{id}
        """
        return cast(ShowAdsVideoResponse, self._client._request(_OP_SHOW_ADS_VIDEO, {"id": id}, params, request_options).data)

    def deliver_google_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverGoogleAdsMediaParams],
    ) -> DeliverGoogleAdsMediaResponse:
        """Delivers a file to the Google Ads account

        Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`, `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}` says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and has to finish within 60 seconds; for a large file, put it on YouTube and send its address.

        POST /ads/google_adwords/media
        """
        return cast(DeliverGoogleAdsMediaResponse, self._client._request(_OP_DELIVER_GOOGLE_ADS_MEDIA, {}, params, request_options).data)

    def show_google_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowGoogleAdsVideoParams],
    ) -> ShowGoogleAdsVideoResponse:
        """The processing of a video uploaded to Google Ads

        Only answers for videos this account received via `POST /ads/google_adwords/media`; any other `id` is `404`. Once `ready`, name the video in ads by `asset_id`.

        GET /ads/google_adwords/videos/{id}
        """
        return cast(ShowGoogleAdsVideoResponse, self._client._request(_OP_SHOW_GOOGLE_ADS_VIDEO, {"id": id}, params, request_options).data)

    def list_ads_custom_conversions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCustomConversionsParams],
    ) -> ListAdsCustomConversionsResponse:
        """The account's custom conversions

        A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.

        GET /ads/facebook_ads/custom-conversions
        """
        return cast(ListAdsCustomConversionsResponse, self._client._request(_OP_LIST_ADS_CUSTOM_CONVERSIONS, {}, params, request_options).data)

    def create_ads_custom_conversion(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCustomConversionParams],
    ) -> CreateAdsCustomConversionResponse:
        """Creates a custom conversion

        Defines a custom conversion by the rule that triggers it. The created conversion appears in the next listing without `refresh`.

        POST /ads/facebook_ads/custom-conversions
        """
        return cast(CreateAdsCustomConversionResponse, self._client._request(_OP_CREATE_ADS_CUSTOM_CONVERSION, {}, params, request_options).data)

    def list_ads_audiences(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAudiencesParams],
    ) -> ListAdsAudiencesResponse:
        """The account's custom audiences

        Read-only. Creating audiences and uploading user lists are not part of this version.

        GET /ads/audiences
        """
        return cast(ListAdsAudiencesResponse, self._client._request(_OP_LIST_ADS_AUDIENCES, {}, params, request_options).data)

    def search_ads_targeting(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[SearchAdsTargetingParams],
    ) -> SearchAdsTargetingResponse:
        """Searches interests, places, and behaviors

        Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out of "the merchant has to already know the id".**

        GET /ads/targeting/search
        """
        return cast(SearchAdsTargetingResponse, self._client._request(_OP_SEARCH_ADS_TARGETING, {}, params, request_options).data)

    def list_google_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsCreativeLibraryParams],
    ) -> ListGoogleAdsCreativeLibraryResponse:
        """The Google Ads account's image or YouTube video library

        The images or YouTube videos already in the Google Ads account, newest first, with the `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).

        GET /ads/google_adwords/library
        """
        return cast(ListGoogleAdsCreativeLibraryResponse, self._client._request(_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, {}, params, request_options).data)

    def list_google_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsCreativeLibraryParams],
    ) -> Iterator[CreativeLibraryItem]:
        """Every item of `list_google_ads_creative_library`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, fetch, params)

    def list_google_ads_conversion_actions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsConversionActionsParams],
    ) -> ListGoogleAdsConversionActionsResponse:
        """The Google Ads account's conversion actions

        The enabled conversion actions of the account. Only on a Google Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/google_adwords/conversion-actions
        """
        return cast(ListGoogleAdsConversionActionsResponse, self._client._request(_OP_LIST_GOOGLE_ADS_CONVERSION_ACTIONS, {}, params, request_options).data)

    def deliver_pinterest_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverPinterestAdsMediaParams],
    ) -> DeliverPinterestAdsMediaResponse:
        """Delivers an image or a video to the Pinterest Ads account

        Pinterest ads promote a Pin.

        POST /ads/pinterest_ads/media
        """
        return cast(DeliverPinterestAdsMediaResponse, self._client._request(_OP_DELIVER_PINTEREST_ADS_MEDIA, {}, params, request_options).data)

    def list_pinterest_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestAdsCreativeLibraryParams],
    ) -> ListPinterestAdsCreativeLibraryResponse:
        """The Pins of the Pinterest Ads account

        The standard image or video Pins of the account's owner (`type`), which ads promote, with the `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in seconds, and no `url`.

        GET /ads/pinterest_ads/library
        """
        return cast(ListPinterestAdsCreativeLibraryResponse, self._client._request(_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, {}, params, request_options).data)

    def list_pinterest_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestAdsCreativeLibraryParams],
    ) -> Iterator[CreativeLibraryItem]:
        """Every item of `list_pinterest_ads_creative_library`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, fetch, params)

    def show_pinterest_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowPinterestAdsVideoParams],
    ) -> ShowPinterestAdsVideoResponse:
        """The processing of a video delivered to Pinterest Ads

        Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so `thumbnail_url` is `null`.

        GET /ads/pinterest_ads/videos/{id}
        """
        return cast(ShowPinterestAdsVideoResponse, self._client._request(_OP_SHOW_PINTEREST_ADS_VIDEO, {"id": id}, params, request_options).data)

    def deliver_linked_in_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverLinkedInAdsMediaParams],
    ) -> DeliverLinkedInAdsMediaResponse:
        """Delivers an image or a video to the LinkedIn Ads account

        Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library, owned by the organization the account advertises for. The connected member needs a role on that page (Administrator or Sponsored Content Poster), or it answers `422 organization_role_required`.

        POST /ads/linkedin_ads/media
        """
        return cast(DeliverLinkedInAdsMediaResponse, self._client._request(_OP_DELIVER_LINKED_IN_ADS_MEDIA, {}, params, request_options).data)

    def show_linked_in_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowLinkedInAdsVideoParams],
    ) -> ShowLinkedInAdsVideoResponse:
        """The processing of a video delivered to LinkedIn Ads

        Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id` is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.

        GET /ads/linkedin_ads/videos/{id}
        """
        return cast(ShowLinkedInAdsVideoResponse, self._client._request(_OP_SHOW_LINKED_IN_ADS_VIDEO, {"id": id}, params, request_options).data)

    def list_linked_in_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsCreativeLibraryParams],
    ) -> ListLinkedInAdsCreativeLibraryResponse:
        """The LinkedIn Ads account's image or video library

        The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn` or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).

        GET /ads/linkedin_ads/library
        """
        return cast(ListLinkedInAdsCreativeLibraryResponse, self._client._request(_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, {}, params, request_options).data)

    def list_linked_in_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsCreativeLibraryParams],
    ) -> Iterator[CreativeLibraryItem]:
        """Every item of `list_linked_in_ads_creative_library`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, fetch, params)

    def list_linked_in_ads_organizations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsOrganizationsParams],
    ) -> ListLinkedInAdsOrganizationsResponse:
        """The organizations the LinkedIn Ads connection can publish ads as

        The LinkedIn organizations (company pages) the connected member administers or posts sponsored content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the page, so the member needs one of these roles on it: the page the ad account advertises for is left out when the member has none, and using it answers `422 organization_role_required`. Only on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/linkedin_ads/organizations
        """
        return cast(ListLinkedInAdsOrganizationsResponse, self._client._request(_OP_LIST_LINKED_IN_ADS_ORGANIZATIONS, {}, params, request_options).data)

    def deliver_tik_tok_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverTikTokAdsMediaParams],
    ) -> DeliverTikTokAdsMediaResponse:
        """Delivers a file to the TikTok Ads account

        Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says `ready`; TikTok usually takes from 30 seconds to 5 minutes.

        POST /ads/tiktok_ads/media
        """
        return cast(DeliverTikTokAdsMediaResponse, self._client._request(_OP_DELIVER_TIK_TOK_ADS_MEDIA, {}, params, request_options).data)

    def show_tik_tok_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowTikTokAdsVideoParams],
    ) -> ShowTikTokAdsVideoResponse:
        """The processing of a video delivered to TikTok Ads

        Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id` is `404`. Once `ready`, name the video in ads by this `id`.

        GET /ads/tiktok_ads/videos/{id}
        """
        return cast(ShowTikTokAdsVideoResponse, self._client._request(_OP_SHOW_TIK_TOK_ADS_VIDEO, {"id": id}, params, request_options).data)

    def list_tik_tok_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsCreativeLibraryParams],
    ) -> ListTikTokAdsCreativeLibraryResponse:
        """The TikTok Ads account's image or video library

        The images or videos already in the TikTok Ads account, newest first, with the `image_id` or `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).

        GET /ads/tiktok_ads/library
        """
        return cast(ListTikTokAdsCreativeLibraryResponse, self._client._request(_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, {}, params, request_options).data)

    def list_tik_tok_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsCreativeLibraryParams],
    ) -> Iterator[CreativeLibraryItem]:
        """Every item of `list_tik_tok_ads_creative_library`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, fetch, params)

    def list_tik_tok_ads_identities(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsIdentitiesParams],
    ) -> ListTikTokAdsIdentitiesResponse:
        """The TikTok Ads account's identities

        The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/tiktok_ads/identities
        """
        return cast(ListTikTokAdsIdentitiesResponse, self._client._request(_OP_LIST_TIK_TOK_ADS_IDENTITIES, {}, params, request_options).data)

    def deliver_chatgpt_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverChatgptAdsMediaParams],
    ) -> AdsChatgptMediaResponse:
        """Delivers an image to the ChatGPT Ads account

        Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422 ads_unsupported_operation`.

        POST /ads/chatgpt_ads/media
        """
        return cast(AdsChatgptMediaResponse, self._client._request(_OP_DELIVER_CHATGPT_ADS_MEDIA, {}, params, request_options).data)

    def get_chatgpt_ads_account(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetChatgptAdsAccountParams],
    ) -> GetChatgptAdsAccountResponse:
        """The ChatGPT Ads ad account

        The account the connection's key belongs to: its currency, time zone, status and the review of its brand. **Check `review.status` before activating anything:** an account whose brand is still `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while it is `rejected` or the account is suspended.

        GET /ads/chatgpt_ads/account
        """
        return cast(GetChatgptAdsAccountResponse, self._client._request(_OP_GET_CHATGPT_ADS_ACCOUNT, {}, params, request_options).data)


class PostsResource(SyncAPIResource):
    """Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok."""

    @cached_property
    def with_response(self) -> PostsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return PostsResourceWithResponse(self._client)

    def list_merchant_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantPostsParams],
    ) -> ListMerchantPostsResponse:
        """Lists the posts of all your customers

        Your account overview: the posts of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters combine.

        GET /merchants/posts
        """
        return cast(ListMerchantPostsResponse, self._client._request(_OP_LIST_MERCHANT_POSTS, {}, params, request_options).data)

    def list_merchant_posts_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantPostsParams],
    ) -> Iterator[PostsPost]:
        """Every item of `list_merchant_posts`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MERCHANT_POSTS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MERCHANT_POSTS, fetch, params)

    def list_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPostsParams],
    ) -> ListPostsResponse:
        """Lists the customer's posts

        All of the customer's posts, most recent first. Filters are optional and combine.

        GET /posts
        """
        return cast(ListPostsResponse, self._client._request(_OP_LIST_POSTS, {}, params, request_options).data)

    def list_posts_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPostsParams],
    ) -> Iterator[PostsPost]:
        """Every item of `list_posts`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_POSTS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_POSTS, fetch, params)

    def create_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePostParams],
    ) -> CreatePostResponse:
        """Publishes a post

        Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it via `GET /posts/{uuid}`.

        POST /posts
        """
        return cast(CreatePostResponse, self._client._request(_OP_CREATE_POST, {}, params, request_options).data)

    def show_post(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ShowPostResponse:
        """A post and its publishing status

        `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or `failed` (with `publishing.error`).

        GET /posts/{uuid}
        """
        return cast(ShowPostResponse, self._client._request(_OP_SHOW_POST, {"uuid": uuid}, {}, request_options).data)

    def list_pinterest_boards(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardsParams],
    ) -> ListPinterestBoardsResponse:
        """The Pinterest account's boards

        Read live from the network, all pages.

        GET /posts/pinterest/boards
        """
        return cast(ListPinterestBoardsResponse, self._client._request(_OP_LIST_PINTEREST_BOARDS, {}, params, request_options).data)

    def create_pinterest_board(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardParams],
    ) -> CreatePinterestBoardResponse:
        """Creates a board in the Pinterest account

        Creates it on the network and returns the board, without storing anything in Connect.

        POST /posts/pinterest/boards
        """
        return cast(CreatePinterestBoardResponse, self._client._request(_OP_CREATE_PINTEREST_BOARD, {}, params, request_options).data)

    def list_pinterest_board_sections(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardSectionsParams],
    ) -> ListPinterestBoardSectionsResponse:
        """A board's sections

        Read live from the network.

        GET /posts/pinterest/boards/{board_id}/sections
        """
        return cast(ListPinterestBoardSectionsResponse, self._client._request(_OP_LIST_PINTEREST_BOARD_SECTIONS, {"board_id": board_id}, params, request_options).data)

    def create_pinterest_board_section(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardSectionParams],
    ) -> CreatePinterestBoardSectionResponse:
        """Creates a section in a board

        Creates it on the network and returns the section, without storing anything in Connect.

        POST /posts/pinterest/boards/{board_id}/sections
        """
        return cast(CreatePinterestBoardSectionResponse, self._client._request(_OP_CREATE_PINTEREST_BOARD_SECTION, {"board_id": board_id}, params, request_options).data)

    def list_instagram_audios(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListInstagramAudiosParams],
    ) -> ListInstagramAudiosResponse:
        """Licensed music for an Instagram Reel

        Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of `POST /posts`. Only licensed music, never original sounds, which Instagram drops when publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.

        GET /posts/instagram/audios
        """
        return cast(ListInstagramAudiosResponse, self._client._request(_OP_LIST_INSTAGRAM_AUDIOS, {}, params, request_options).data)

    def list_instagram_audios_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListInstagramAudiosParams],
    ) -> Iterator[ListInstagramAudiosResponseAudiosItem]:
        """Every item of `list_instagram_audios`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_INSTAGRAM_AUDIOS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_INSTAGRAM_AUDIOS, fetch, params)

    def list_you_tube_categories(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListYouTubeCategoriesParams],
    ) -> ListYouTubeCategoriesResponse:
        """The categories a YouTube video accepts

        Only assignable categories. Cached by region and language.

        GET /posts/youtube/categories
        """
        return cast(ListYouTubeCategoriesResponse, self._client._request(_OP_LIST_YOU_TUBE_CATEGORIES, {}, params, request_options).data)

    def get_tik_tok_creator_info(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetTikTokCreatorInfoParams],
    ) -> GetTikTokCreatorInfoResponse:
        """What a TikTok account allows to post

        Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when publishing. With `customer_integration`, the connection must be of the `integration_slug` in the path.

        GET /posts/{integration_slug}/creator-info
        """
        return cast(GetTikTokCreatorInfoResponse, self._client._request(_OP_GET_TIK_TOK_CREATOR_INFO, {"integration_slug": integration_slug}, params, request_options).data)

    def list_tik_tok_business_music(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokBusinessMusicParams],
    ) -> ListTikTokBusinessMusicResponse:
        """The music a TikTok Business video can use

        The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists them. The `music_sound_id` of `POST /posts` is the track's `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.

        GET /posts/tiktok_business/music
        """
        return cast(ListTikTokBusinessMusicResponse, self._client._request(_OP_LIST_TIK_TOK_BUSINESS_MUSIC, {}, params, request_options).data)


class MediaResource(SyncAPIResource):
    """Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish it."""

    @cached_property
    def with_response(self) -> MediaResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return MediaResourceWithResponse(self._client)

    def list_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMediaParams],
    ) -> ListMediaResponse:
        """Lists the customer's media

        Media still valid, most recent first.

        GET /media
        """
        return cast(ListMediaResponse, self._client._request(_OP_LIST_MEDIA, {}, params, request_options).data)

    def list_media_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMediaParams],
    ) -> Iterator[MediaMedia]:
        """Every item of `list_media`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MEDIA, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MEDIA, fetch, params)

    def create_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateMediaParams],
    ) -> CreateMediaResponse:
        """Uploads a file of up to 8 MB

        The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds `201` with the ready media and the `url`.

        POST /media
        """
        return cast(CreateMediaResponse, self._client._request(_OP_CREATE_MEDIA, {}, params, request_options).data)

    def open_media_upload(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[OpenMediaUploadParams],
    ) -> OpenMediaUploadResponse:
        """Opens an upload of a file in parts

        For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the size of each part and how many there are. Send each part via `PUT /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before `upload.expires_at`.

        POST /media/uploads
        """
        return cast(OpenMediaUploadResponse, self._client._request(_OP_OPEN_MEDIA_UPLOAD, {}, params, request_options).data)

    def show_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ShowMediaUploadResponse:
        """The status of an upload in parts

        `received_parts` says which parts have already arrived, so you can resume an interrupted upload without sending everything again.

        GET /media/uploads/{uuid}
        """
        return cast(ShowMediaUploadResponse, self._client._request(_OP_SHOW_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options).data)

    def put_media_upload_part(
        self,
        uuid: Union[str, int],
        part: Union[str, int],
        data: bytes,
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        """Uploads one part of the file

        The body is the raw content of the part (`application/octet-stream`), with exactly `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is read from it, and an unaccepted type is refused before anything is stored. After part 1, the others can go in any order and concurrently. Resending a part replaces the previous one. `Content-Length` is required and must be the exact part size: it is checked before the body is read. An image is at most 30 MB.

        PUT /media/uploads/{uuid}/parts/{part}
        """
        self._client._request(_OP_PUT_MEDIA_UPLOAD_PART, {"uuid": uuid, "part": part}, {}, request_options, content=data)

    def complete_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> CompleteMediaUploadResponse:
        """Assembles the parts and makes the media ready

        Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`: completing again responds `200` with the same media. Before it becomes ready, the whole file is checked: an image must end where its format says, and a video must be a sequence of MP4/MOV boxes from the first to the last byte. A file that fails is deleted and responds `422 media_content_invalid`.

        POST /media/uploads/{uuid}/complete
        """
        return cast(CompleteMediaUploadResponse, self._client._request(_OP_COMPLETE_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options).data)

    def show_media(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ShowMediaResponse:
        """A media item and its URL

        One of the customer's media items. The `url` is the same on every read, until `expires_at`. Media that has already expired responds `404`.

        GET /media/{uuid}
        """
        return cast(ShowMediaResponse, self._client._request(_OP_SHOW_MEDIA, {"uuid": uuid}, {}, request_options).data)

    def list_merchant_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantMediaParams],
    ) -> ListMerchantMediaResponse:
        """Lists the media of all your customers

        Your account overview: the still-valid media of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` narrows the list.

        GET /merchants/media
        """
        return cast(ListMerchantMediaResponse, self._client._request(_OP_LIST_MERCHANT_MEDIA, {}, params, request_options).data)

    def list_merchant_media_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantMediaParams],
    ) -> Iterator[MediaMedia]:
        """Every item of `list_merchant_media`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MERCHANT_MEDIA, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MERCHANT_MEDIA, fetch, params)


class WebhooksResource(WebhookHelpers):
    """Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`."""

    @cached_property
    def with_response(self) -> WebhooksResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return WebhooksResourceWithResponse(self._client)

    def list_webhook_endpoints(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListWebhookEndpointsResponse:
        """Lists your webhook endpoints

        The addresses your account has registered, with the health status of each. An endpoint belongs to the account, not the customer: it receives events from all your customers. Also included: the events your account can subscribe to and the endpoint limit.

        GET /webhooks/endpoints
        """
        return cast(ListWebhookEndpointsResponse, self._client._request(_OP_LIST_WEBHOOK_ENDPOINTS, {}, {}, request_options).data)

    def create_webhook_endpoint(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookEndpointParams],
    ) -> CreateWebhookEndpointResponse:
        """Registers a webhook endpoint

        Starts delivering the chosen events to the given address. The response includes the `secret` that signs deliveries, and this is the only time it appears: store it. If you lose it, generate another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is refused with 422 and `error_code: validation_error`.

        POST /webhooks/endpoints
        """
        return cast(CreateWebhookEndpointResponse, self._client._request(_OP_CREATE_WEBHOOK_ENDPOINT, {}, params, request_options).data)

    def get_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetWebhookEndpointResponse:
        """Shows a webhook endpoint

        The endpoint and its health status. This is where you see whether it was disabled due to failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes back in this response.

        GET /webhooks/endpoints/{uuid}
        """
        return cast(GetWebhookEndpointResponse, self._client._request(_OP_GET_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options).data)

    def update_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookEndpointParams],
    ) -> UpdateWebhookEndpointResponse:
        """Changes a webhook endpoint

        Changes the address, events, or description, or turns the endpoint on and off. `active: false` stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure count, but does not resend what was lost while it was off.

        PUT /webhooks/endpoints/{uuid}
        """
        return cast(UpdateWebhookEndpointResponse, self._client._request(_OP_UPDATE_WEBHOOK_ENDPOINT, {"uuid": uuid}, params, request_options).data)

    def delete_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> DeleteWebhookEndpointResponse:
        """Removes a webhook endpoint

        Stops delivering to this address immediately, including scheduled attempts.

        DELETE /webhooks/endpoints/{uuid}
        """
        return cast(DeleteWebhookEndpointResponse, self._client._request(_OP_DELETE_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options).data)

    def rotate_webhook_endpoint_secret(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RotateWebhookEndpointSecretResponse:
        """Generates a new secret

        Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period each delivery carries two `v1` signatures in the header, one per secret, so you can switch without losing events. The response is the only one that includes the new secret.

        POST /webhooks/endpoints/{uuid}/rotate-secret
        """
        return cast(RotateWebhookEndpointSecretResponse, self._client._request(_OP_ROTATE_WEBHOOK_ENDPOINT_SECRET, {"uuid": uuid}, {}, request_options).data)

    def test_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> TestWebhookEndpointResponse:
        """Sends a test event

        Sends now, and waits for the response, the most recent event in your account of the first type the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The response shows what your address returned. Limit of 10 tests per minute.

        POST /webhooks/endpoints/{uuid}/test
        """
        return cast(TestWebhookEndpointResponse, self._client._request(_OP_TEST_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options).data)

    def list_webhook_deliveries(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListWebhookDeliveriesResponse:
        """Lists the latest deliveries

        The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with increasing `attempt`. History is kept for 30 days.

        GET /webhooks/endpoints/{uuid}/deliveries
        """
        return cast(ListWebhookDeliveriesResponse, self._client._request(_OP_LIST_WEBHOOK_DELIVERIES, {"uuid": uuid}, {}, request_options).data)

    def redeliver_webhook_delivery(
        self,
        uuid: Union[str, int],
        delivery: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RedeliverWebhookDeliveryResponse:
        """Resends a delivery that exhausted its attempts

        Restarts the full attempt cycle for an event. Only the event's most recent attempt can be resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422, including when the event already has a cycle in progress. Sending happens in the background: track it through the deliveries list.

        POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
        """
        return cast(RedeliverWebhookDeliveryResponse, self._client._request(_OP_REDELIVER_WEBHOOK_DELIVERY, {"uuid": uuid, "delivery": delivery}, {}, request_options).data)

    def list_webhook_subscriptions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListWebhookSubscriptionsParams],
    ) -> ListWebhookSubscriptionsResponse:
        """Lists your webhooks

        The addresses your account has registered to receive events. A webhook belongs to the account, not the customer: a single address receives events from all your customers.

        GET /webhook-subscriptions

        Deprecated.
        """
        return cast(ListWebhookSubscriptionsResponse, self._client._request(_OP_LIST_WEBHOOK_SUBSCRIPTIONS, {}, params, request_options).data)

    def create_webhook_subscription(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookSubscriptionParams],
    ) -> CreateWebhookSubscriptionResponse:
        """Registers a webhook

        Starts delivering the chosen events to the given address. Deliveries are signed: verify the signature before trusting the body.

        POST /webhook-subscriptions

        Deprecated.
        """
        return cast(CreateWebhookSubscriptionResponse, self._client._request(_OP_CREATE_WEBHOOK_SUBSCRIPTION, {}, params, request_options).data)

    def get_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetWebhookSubscriptionResponse:
        """Shows a webhook

        A registration in your account.

        GET /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(GetWebhookSubscriptionResponse, self._client._request(_OP_GET_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options).data)

    def update_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookSubscriptionParams],
    ) -> UpdateWebhookSubscriptionResponse:
        """Updates a webhook

        Send only what changes. `PATCH` does the same.

        PUT /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(UpdateWebhookSubscriptionResponse, self._client._request(_OP_UPDATE_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options).data)

    def patch_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchWebhookSubscriptionParams],
    ) -> PatchWebhookSubscriptionResponse:
        """Updates a webhook

        Identical to `PUT` on this same route.

        PATCH /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(PatchWebhookSubscriptionResponse, self._client._request(_OP_PATCH_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options).data)

    def delete_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a webhook

        Stops delivering to this address. Events already delivered are not affected.

        DELETE /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(SuccessMessage, self._client._request(_OP_DELETE_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options).data)


class ToolkitsResource(SyncAPIResource):
    """Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode has no Reportei app: it only connects through the merchant's OAuth app, registered beforehand at `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` route, with the toolkit slug in place of the `integration_slug`); without that registration, an OAuth-only toolkit refuses the ses…"""

    @cached_property
    def with_response(self) -> ToolkitsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return ToolkitsResourceWithResponse(self._client)

    def list_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitsParams],
    ) -> ListToolkitsResponse:
        """The toolkit catalog

        The apps Connect reaches via toolkit: each is described by a spec and executed by a generic engine, without the depth of a `GET /integrations` platform. The apps are the same for every merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say what your account can connect right now.

        GET /toolkits
        """
        return cast(ListToolkitsResponse, self._client._request(_OP_LIST_TOOLKITS, {}, params, request_options).data)

    def get_toolkit(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetToolkitResponse:
        """A toolkit

        The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the customer, and the host variables (`base_url_params`) the customer fills in when connecting, such as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app and the `callback_url` to register in it.

        GET /toolkits/{toolkit_slug}
        """
        return cast(GetToolkitResponse, self._client._request(_OP_GET_TOOLKIT, {"toolkit_slug": toolkit_slug}, {}, request_options).data)

    def list_toolkit_tools(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitToolsParams],
    ) -> ListToolkitToolsResponse:
        """A toolkit's tools

        What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution receives and `output` the JSON Schema of what the app answers: they are what you hand to an agent so it can pick the tool, fill in the call and read the result. `access` says what the tool does to the account, whatever its `method`; `recommended` marks the ones to start with and `deprecated` the ones the app is retiring.

        GET /toolkits/{toolkit_slug}/tools
        """
        return cast(ListToolkitToolsResponse, self._client._request(_OP_LIST_TOOLKIT_TOOLS, {"toolkit_slug": toolkit_slug}, params, request_options).data)

    def get_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetToolResponse:
        """A tool

        A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of its `arguments` and of what the app answers, and the essentials of that answer. The texts come in the language of `Accept-Language`.

        GET /tools/{tool_slug}
        """
        return cast(GetToolResponse, self._client._request(_OP_GET_TOOL, {"tool_slug": tool_slug}, {}, request_options).data)

    def list_customer_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListCustomerToolkitsResponse:
        """The customer's toolkit connections

        Each connection is an account of an app the customer linked through a toolkit, via the session or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in `customer_toolkit`. No secret leaves here.

        GET /customer-toolkits
        """
        return cast(ListCustomerToolkitsResponse, self._client._request(_OP_LIST_CUSTOMER_TOOLKITS, {}, {}, request_options).data)

    def create_customer_toolkit(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerToolkitParams],
    ) -> CreateCustomerToolkitResponse:
        """Connects with a key, no UI

        For the merchant that already has the customer's key: the same connection the session makes, without the form. Connect sends the credential to the app once, to identify the account, and only then stores it.

        POST /customer-toolkits
        """
        return cast(CreateCustomerToolkitResponse, self._client._request(_OP_CREATE_CUSTOMER_TOOLKIT, {}, params, request_options).data)

    def get_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerToolkitResponse:
        """A toolkit connection

        The connection by `uuid`. A connection of another customer, from the same merchant or not, responds 404.

        GET /customer-toolkits/{uuid}
        """
        return cast(GetCustomerToolkitResponse, self._client._request(_OP_GET_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options).data)

    def update_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerToolkitParams],
    ) -> UpdateCustomerToolkitResponse:
        """Changes what a toolkit connection allows

        Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of what was there, nothing is merged, and the credential, the account and the `status` stay as they are: it works on an `expired` connection too.

        PATCH /customer-toolkits/{uuid}
        """
        return cast(UpdateCustomerToolkitResponse, self._client._request(_OP_UPDATE_CUSTOMER_TOOLKIT, {"uuid": uuid}, params, request_options).data)

    def delete_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a toolkit connection

        Deletes the connection and the credential stored with it. The app is not notified: the key or consent remain valid there, and the customer revokes them in the app itself if they want.

        DELETE /customer-toolkits/{uuid}
        """
        return cast(SuccessMessage, self._client._request(_OP_DELETE_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options).data)

    def execute_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ExecuteToolParams],
    ) -> ExecuteToolResponse:
        """Executes a tool

        Calls the app on the customer's account, once, without retry and without idempotency: Connect is a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app accepts is up to the app.

        POST /tools/{tool_slug}/execute
        """
        return cast(ExecuteToolResponse, self._client._request(_OP_EXECUTE_TOOL, {"tool_slug": tool_slug}, params, request_options).data)

    def get_toolkit_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetToolkitExecutionResponse:
        """An execution

        The record of one of the customer's executions: what was asked of the app, what it responded and how long it took. Without the headers sent. Another customer's execution responds 404.

        GET /tools/executions/{uuid}
        """
        return cast(GetToolkitExecutionResponse, self._client._request(_OP_GET_TOOLKIT_EXECUTION, {"uuid": uuid}, {}, request_options).data)

    def list_merchant_tool_executions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantToolExecutionsParams],
    ) -> ListMerchantToolExecutionsResponse:
        """Lists tool executions across all your customers

        The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never credentials: one that isn't yours responds 403. It's the same row as `GET /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET /merchants/tools/executions/{uuid}`.

        GET /merchants/tools/executions
        """
        return cast(ListMerchantToolExecutionsResponse, self._client._request(_OP_LIST_MERCHANT_TOOL_EXECUTIONS, {}, params, request_options).data)

    def list_merchant_tool_executions_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantToolExecutionsParams],
    ) -> Iterator[ToolkitExecution]:
        """Every item of `list_merchant_tool_executions`, fetching the next page as you iterate."""
        def fetch(page: Dict[str, Any]) -> Any:
            return self._client._request(_OP_LIST_MERCHANT_TOOL_EXECUTIONS, {}, {**params, **page}, request_options).data

        return paginate(_PAGES_LIST_MERCHANT_TOOL_EXECUTIONS, fetch, params)

    def get_merchant_tool_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantToolExecutionResponse:
        """A tool execution of any of your customers

        One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another merchant, or of a customer you removed, responds 404.

        GET /merchants/tools/executions/{uuid}
        """
        return cast(GetMerchantToolExecutionResponse, self._client._request(_OP_GET_MERCHANT_TOOL_EXECUTION, {"uuid": uuid}, {}, request_options).data)


class AsyncMerchantResourceWithResponse(AsyncAPIResource):
    """`AsyncMerchantResource`, returning an `APIResponse` with the status and headers."""

    async def get_merchant_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantSettingsResponse]:
        """The account, its limits and the enabled platforms

        The smoke test of a new integration: 200 here means the key is valid, the account is active and the API is responding.

        GET /merchants/settings
        """
        return await self._client._request(_OP_GET_MERCHANT_SETTINGS, {}, {}, request_options)

    async def get_merchant_stats(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantStatsResponse]:
        """Account totals

        How many customers, connections (and how many of them expired), posts, ads and tool executions your account has in Connect, counted at request time. There is no period: these are all-time totals.

        GET /merchants/stats
        """
        return await self._client._request(_OP_GET_MERCHANT_STATS, {}, {}, request_options)

    async def list_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListIntegrationsResponse]:
        """The Connect platform catalog

        Everything Connect can collect, enabled for this account or not. What the merchant's plan enables is in `available_integrations` of `/merchants/settings`, and that subset is what they can offer their customers.

        GET /integrations
        """
        return await self._client._request(_OP_LIST_INTEGRATIONS, {}, {}, request_options)


class AsyncMerchantCredentialsResourceWithResponse(AsyncAPIResource):
    """`AsyncMerchantCredentialsResource`, returning an `APIResponse` with the status and headers."""

    async def get_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantCredentialResponse]:
        """Shows the credential of an integration or toolkit

        The app registered for this integration or toolkit, without the `client_secret`. Includes the `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active connections it has issued.

        GET /merchants/credentials/{integration_slug}
        """
        return await self._client._request(_OP_GET_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options)

    async def create_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> APIResponse[CreateMerchantCredentialResponse]:
        """Registers your app for a native integration or an OAuth toolkit

        From here on, every new connection your customers make in this integration goes through your app: the consent screen shows your brand and API usage counts against your quota. Existing connections stay on the Reportei app until they are redone. Before registering, add the `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business login settings"). Your app must already be approved by the provider for the permissions the integration asks for, or send your own list…

        POST /merchants/credentials/{integration_slug}
        """
        return await self._client._request(_OP_CREATE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options)

    async def replace_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> APIResponse[ReplaceMerchantCredentialResponse]:
        """Replaces the credential of an integration or toolkit

        Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the `client_id` means changing apps**, so every active connection issued by the previous app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces the API key; there is no connection to invalidate.

        PUT /merchants/credentials/{integration_slug}
        """
        return await self._client._request(_OP_REPLACE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options)

    async def delete_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[DeleteMerchantCredentialResponse]:
        """Removes the credential of an integration or toolkit

        For a native integration, new connections go back to using the Reportei app. A toolkit has no Reportei app: a toolkit that only connects via OAuth stops connecting until you register another app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by key. Every active connection issued by your app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`, removes the API key, and LLM gate…

        DELETE /merchants/credentials/{integration_slug}
        """
        return await self._client._request(_OP_DELETE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options)


class AsyncCustomersResourceWithResponse(AsyncAPIResource):
    """`AsyncCustomersResource`, returning an `APIResponse` with the status and headers."""

    async def list_customers(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersParams],
    ) -> APIResponse[ListCustomersResponse]:
        """Lists the merchant's customers

        Always restricted to the authenticated account's customers.

        GET /customers
        """
        return await self._client._request(_OP_LIST_CUSTOMERS, {}, params, request_options)

    async def create_customer(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerParams],
    ) -> APIResponse[CreateCustomerResponse]:
        """Creates a customer

        **The response carries `api_token`, and this is the only time it appears.** It is the value of that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to recover it. Persist it alongside the customer record, in the same transaction in which you create it.

        POST /customers
        """
        return await self._client._request(_OP_CREATE_CUSTOMER, {}, params, request_options)

    async def get_customer_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerSettingsResponse]:
        """The token's customer, with their connections

        Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover what the customer connected and the `uuid` of each connection, which is what the metrics endpoints ask for.

        GET /customers/settings
        """
        return await self._client._request(_OP_GET_CUSTOMER_SETTINGS, {}, {}, request_options)

    async def get_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerResponse]:
        """A customer

        The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all of them at once.

        GET /customers/{uuid}
        """
        return await self._client._request(_OP_GET_CUSTOMER, {"uuid": uuid}, {}, request_options)

    async def update_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerParams],
    ) -> APIResponse[UpdateCustomerResponse]:
        """Renames a customer

        `name` is required on `PATCH` too: there is no partial update.

        PUT /customers/{uuid}
        """
        return await self._client._request(_OP_UPDATE_CUSTOMER, {"uuid": uuid}, params, request_options)

    async def patch_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchCustomerParams],
    ) -> APIResponse[PatchCustomerResponse]:
        """Renames a customer

        Identical to `PUT` on this same route: the application registers both verbs on the same handler.

        PATCH /customers/{uuid}
        """
        return await self._client._request(_OP_PATCH_CUSTOMER, {"uuid": uuid}, params, request_options)

    async def delete_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a customer and their connections

        Irreversible, and cascades to the connections. That customer's token stops working. A customer with posts, media or ads is not removed.

        DELETE /customers/{uuid}
        """
        return await self._client._request(_OP_DELETE_CUSTOMER, {"uuid": uuid}, {}, request_options)

    async def update_customer_payment_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerPaymentStatusParams],
    ) -> APIResponse[SuccessMessage]:
        """Marks the customer as paying, or unmarks them

        **Legacy:** only for merchants still billed per paying customer. For every other merchant the customer is created as paying.

        POST /customers/{uuid}/update-payment-status

        Deprecated.
        """
        return await self._client._request(_OP_UPDATE_CUSTOMER_PAYMENT_STATUS, {"uuid": uuid}, params, request_options)

    async def list_customers_with_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersWithIntegrationsParams],
    ) -> APIResponse[ListCustomersWithIntegrationsResponse]:
        """Lists your customers with each one's connections

        The same list as `GET /customers`, with connections embedded: each customer's `integrations` and the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per customer when you just want an overview.

        GET /customers/integrations
        """
        return await self._client._request(_OP_LIST_CUSTOMERS_WITH_INTEGRATIONS, {}, params, request_options)


class AsyncCustomerIntegrationsResourceWithResponse(AsyncAPIResource):
    """`AsyncCustomerIntegrationsResource`, returning an `APIResponse` with the status and headers."""

    async def create_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateIntegrationSessionParams],
    ) -> APIResponse[CreateIntegrationSessionResponse]:
        """Opens the screen where the customer authorizes their accounts

        Returns `session_link`. Send the customer to that URL: that's where they log in to the platform and choose the accounts, without you implementing OAuth.

        POST /customer-integrations/session
        """
        return await self._client._request(_OP_CREATE_INTEGRATION_SESSION, {}, params, request_options)

    async def list_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[IntegrationSessionAccounts]:
        """Lists the accounts the customer just authorized

        For a session created with `skip_session_screen: true`, after the customer returns to your `redirect_url`. Lists every account the customer's login reaches on that platform, and only the ones of the authorization this session started. Show them in your own picker and send the chosen ones to `POST` on this same path.

        GET /customer-integrations/session/{uuid}/accounts
        """
        return await self._client._request(_OP_LIST_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, {}, request_options)

    async def connect_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ConnectIntegrationSessionAccountsParams],
    ) -> APIResponse[ConnectIntegrationSessionAccountsResponse]:
        """Connects the accounts chosen from the authorization

        Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session. Each id must be one that `GET` on this same path listed: an account outside the authorization is refused.

        POST /customer-integrations/session/{uuid}/accounts
        """
        return await self._client._request(_OP_CONNECT_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, params, request_options)

    async def list_customer_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomerIntegrationsParams],
    ) -> APIResponse[ListCustomerIntegrationsResponse]:
        """Lists the customer's connections

        The connections of the `x-customer-token`'s customer, and the only way to discover each one's `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer returns from the authorization session.

        GET /customer-integrations
        """
        return await self._client._request(_OP_LIST_CUSTOMER_INTEGRATIONS, {}, params, request_options)

    async def get_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerIntegrationResponse]:
        """A customer connection

        The connection must belong to the `x-customer-token`'s customer.

        GET /customer-integrations/{uuid}
        """
        return await self._client._request(_OP_GET_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options)

    async def delete_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteCustomerIntegrationParams],
    ) -> APIResponse[SuccessMessage]:
        """Removes a customer connection

        **This endpoint authenticates differently from all the others.** It doesn't use `Authorization: Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id` in the query string. It's the endpoint the authorization screen itself calls, and the connection must belong to that session's customer.

        DELETE /customer-integrations/{uuid}
        """
        return await self._client._request(_OP_DELETE_CUSTOMER_INTEGRATION, {"uuid": uuid}, params, request_options)

    async def remove_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a customer connection from your server

        Removes the connection for good, with the merchant key and the customer token, without an integration session. The connection must belong to the `x-customer-token`'s customer. Revoking or removing a connection doesn't take it off billing automatically: the period it was used is charged, and the lower price applies from the next renewal.

        DELETE /customers/integrations/{uuid}
        """
        return await self._client._request(_OP_REMOVE_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options)

    async def update_customer_integration_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerIntegrationStatusParams],
    ) -> APIResponse[UpdateCustomerIntegrationStatusResponse]:
        """Changes a connection's status

        Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you already know, for example, that your customer revoked access on the network side, or to pause a connection you don't want to use for now.

        POST /customer-integrations/{uuid}/update-status
        """
        return await self._client._request(_OP_UPDATE_CUSTOMER_INTEGRATION_STATUS, {"uuid": uuid}, params, request_options)

    async def create_shared_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateSharedIntegrationSessionParams],
    ) -> APIResponse[CreateSharedIntegrationSessionResponse]:
        """Creates a shared integration session

        Variant of `POST /customer-integrations/session` for when **the same source account** will be linked to several of your customers at once. Instead of one session per customer, you list the customer + source id pairs and get a single link.

        POST /customer-integrations/session-shared
        """
        return await self._client._request(_OP_CREATE_SHARED_INTEGRATION_SESSION, {}, params, request_options)


class AsyncMetricsResourceWithResponse(AsyncAPIResource):
    """`AsyncMetricsResource`, returning an `APIResponse` with the status and headers."""

    async def list_metric_definitions(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMetricDefinitionsParams],
    ) -> APIResponse[ListMetricDefinitionsResponse]:
        """The metrics a platform offers

        A platform's catalog: every available `reference_key`, with its default `component`, `metrics`, and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items: start with `recommended=true`, which returns only the main ones, in the order of Reportei's default report for that platform. To request a different value or breakdown, swap `metrics`/`dimensions` for keys from `meta.setup`.

        GET /metrics/{integration_slug}
        """
        return await self._client._request(_OP_LIST_METRIC_DEFINITIONS, {"integration_slug": integration_slug}, params, request_options)

    async def get_metrics(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsParams],
    ) -> APIResponse[GetMetricsResponse]:
        """Reads metrics from a connection

        Synchronous. For long periods or many metrics, prefer the async version: here the request stays open while collection happens.

        POST /metrics/get-data
        """
        return await self._client._request(_OP_GET_METRICS, {}, params, request_options)

    async def get_metrics_async(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsAsyncParams],
    ) -> APIResponse[GetMetricsAsyncResponse]:
        """Requests metrics and receives them by webhook

        Responds immediately with a `request_id` and delivers the metrics later, as a webhook event. This is the recommended path for long periods.

        POST /metrics/get-data-async
        """
        return await self._client._request(_OP_GET_METRICS_ASYNC, {}, params, request_options)


class AsyncAdsResourceWithResponse(AsyncAPIResource):
    """`AsyncAdsResource`, returning an `APIResponse` with the status and headers."""

    async def list_merchant_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsCampaignsParams],
    ) -> APIResponse[ListMerchantAdsCampaignsResponse]:
        """Lists the campaigns of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/campaigns
        """
        return await self._client._request(_OP_LIST_MERCHANT_ADS_CAMPAIGNS, {}, params, request_options)

    async def list_merchant_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsAdsetsParams],
    ) -> APIResponse[ListMerchantAdsAdsetsResponse]:
        """Lists the ad sets of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/adsets
        """
        return await self._client._request(_OP_LIST_MERCHANT_ADS_ADSETS, {}, params, request_options)

    async def list_merchant_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsParams],
    ) -> APIResponse[ListMerchantAdsResponse]:
        """Lists the ads of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads
        """
        return await self._client._request(_OP_LIST_MERCHANT_ADS, {}, params, request_options)

    async def get_ads_options(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsOptionsParams],
    ) -> APIResponse[AdsOptions]:
        """The vocabulary of an ads integration

        What the integration accepts, level by level: the values of the common fields and the block only it knows. Does not depend on a connection.

        GET /ads/options
        """
        return await self._client._request(_OP_GET_ADS_OPTIONS, {}, params, request_options)

    async def list_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCampaignsParams],
    ) -> APIResponse[ListAdsCampaignsResponse]:
        """Lists campaigns

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/campaigns
        """
        return await self._client._request(_OP_LIST_ADS_CAMPAIGNS, {}, params, request_options)

    async def create_ads_campaign(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCampaignParams],
    ) -> APIResponse[CreateAdsCampaignResponse]:
        """Creates a campaign

        Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO); without it, on each ad set (ABO).

        POST /ads/campaigns
        """
        return await self._client._request(_OP_CREATE_ADS_CAMPAIGN, {}, params, request_options)

    async def get_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsCampaignParams],
    ) -> APIResponse[GetAdsCampaignResponse]:
        """A campaign

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/campaigns/{id}
        """
        return await self._client._request(_OP_GET_ADS_CAMPAIGN, {"id": id}, params, request_options)

    async def update_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsCampaignParams],
    ) -> APIResponse[UpdateAdsCampaignResponse]:
        """Updates a campaign

        Works for any campaign in the account. One created outside Connect enters the database on this write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/campaigns/{id}
        """
        return await self._client._request(_OP_UPDATE_ADS_CAMPAIGN, {"id": id}, params, request_options)

    async def delete_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsCampaignParams],
    ) -> APIResponse[AdsDeleted]:
        """Deletes a campaign

        Takes its ad sets and ads with it, in the integration and in the Connect database.

        DELETE /ads/campaigns/{id}
        """
        return await self._client._request(_OP_DELETE_ADS_CAMPAIGN, {"id": id}, params, request_options)

    async def duplicate_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateCampaignParams],
    ) -> APIResponse[DuplicateCampaignResponse]:
        """Duplicates a campaign

        Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status: active` activates it once it exists.

        POST /ads/campaigns/{id}/duplicate
        """
        return await self._client._request(_OP_DUPLICATE_CAMPAIGN, {"id": id}, params, request_options)

    async def duplicate_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdsetParams],
    ) -> APIResponse[DuplicateAdsetResponse]:
        """Duplicates an ad set

        Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own campaign, without it). Audience, placements, optimization and promoted object come from the source; name, budget and schedule can change. It is created paused; `status: active` activates it once it exists.

        POST /ads/adsets/{id}/duplicate
        """
        return await self._client._request(_OP_DUPLICATE_ADSET, {"id": id}, params, request_options)

    async def list_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAdsetsParams],
    ) -> APIResponse[ListAdsAdsetsResponse]:
        """Lists ad sets

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/adsets
        """
        return await self._client._request(_OP_LIST_ADS_ADSETS, {}, params, request_options)

    async def create_ads_adset(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsAdsetParams],
    ) -> APIResponse[CreateAdsAdsetResponse]:
        """Creates an ad set

        In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        POST /ads/adsets
        """
        return await self._client._request(_OP_CREATE_ADS_ADSET, {}, params, request_options)

    async def get_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsAdsetParams],
    ) -> APIResponse[GetAdsAdsetResponse]:
        """An ad set

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/adsets/{id}
        """
        return await self._client._request(_OP_GET_ADS_ADSET, {"id": id}, params, request_options)

    async def update_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsAdsetParams],
    ) -> APIResponse[UpdateAdsAdsetResponse]:
        """Updates an ad set

        Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/adsets/{id}
        """
        return await self._client._request(_OP_UPDATE_ADS_ADSET, {"id": id}, params, request_options)

    async def delete_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsAdsetParams],
    ) -> APIResponse[AdsDeleted]:
        """Deletes an ad set

        Takes its ads with it.

        DELETE /ads/adsets/{id}
        """
        return await self._client._request(_OP_DELETE_ADS_ADSET, {"id": id}, params, request_options)

    async def list_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsParams],
    ) -> APIResponse[ListAdsResponse]:
        """Lists ads

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads
        """
        return await self._client._request(_OP_LIST_ADS, {}, params, request_options)

    async def create_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsParams],
    ) -> APIResponse[CreateAdsResponse]:
        """Creates an ad and the tree above it

        A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.

        POST /ads
        """
        return await self._client._request(_OP_CREATE_ADS, {}, params, request_options)

    async def boost_ads_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[BoostAdsPostParams],
    ) -> APIResponse[BoostAdsPostResponse]:
        """Boosts a post

        The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from the post.

        POST /ads/boost
        """
        return await self._client._request(_OP_BOOST_ADS_POST, {}, params, request_options)

    async def validate_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ValidateAdsParams],
    ) -> APIResponse[AdsValidation]:
        """Validates the tree without creating anything

        The same body as `POST /ads`. The integration validates each level; those that depend on a parent that doesn't exist yet come back `skipped`. Does not record an operation and does not need an `Idempotency-Key`.

        POST /ads/validate
        """
        return await self._client._request(_OP_VALIDATE_ADS, {}, params, request_options)

    async def get_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdParams],
    ) -> APIResponse[GetAdResponse]:
        """An ad

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/{id}
        """
        return await self._client._request(_OP_GET_AD, {"id": id}, params, request_options)

    async def update_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdParams],
    ) -> APIResponse[UpdateAdResponse]:
        """Updates an ad

        Name, status, and texts. A boosted ad cannot swap its creative (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story version (`asset_feed_creative_not_replaceable`).

        PATCH /ads/{id}
        """
        return await self._client._request(_OP_UPDATE_AD, {"id": id}, params, request_options)

    async def delete_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdParams],
    ) -> APIResponse[AdsDeleted]:
        """Deletes an ad

        The ad set and campaign remain.

        DELETE /ads/{id}
        """
        return await self._client._request(_OP_DELETE_AD, {"id": id}, params, request_options)

    async def duplicate_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdParams],
    ) -> APIResponse[DuplicateAdResponse]:
        """Duplicates an ad

        The copy is always created paused, in the same ad set.

        POST /ads/{id}/duplicate
        """
        return await self._client._request(_OP_DUPLICATE_AD, {"id": id}, params, request_options)

    async def list_ads_pages(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPagesParams],
    ) -> APIResponse[ListAdsPagesResponse]:
        """The pages the connection manages

        Each page includes the Instagram account linked to it, which is what an ad needs to publish through both.

        GET /ads/facebook_ads/pages
        """
        return await self._client._request(_OP_LIST_ADS_PAGES, {}, params, request_options)

    async def list_ads_instagram_accounts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsInstagramAccountsParams],
    ) -> APIResponse[ListAdsInstagramAccountsResponse]:
        """The ad account's Instagram accounts

        The accounts this ad account can use to publish.

        GET /ads/facebook_ads/instagram-accounts
        """
        return await self._client._request(_OP_LIST_ADS_INSTAGRAM_ACCOUNTS, {}, params, request_options)

    async def list_ads_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPostsParams],
    ) -> APIResponse[ListAdsPostsResponse]:
        """The organic content that can be boosted

        Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts. With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.

        GET /ads/facebook_ads/posts
        """
        return await self._client._request(_OP_LIST_ADS_POSTS, {}, params, request_options)

    async def list_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCreativeLibraryParams],
    ) -> APIResponse[ListAdsCreativeLibraryResponse]:
        """The ad account's image or video library

        The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or `id`). Deleted images are left out.

        GET /ads/facebook_ads/library
        """
        return await self._client._request(_OP_LIST_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    async def list_ads_pixels(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelsParams],
    ) -> APIResponse[ListAdsPixelsResponse]:
        """The ad account's pixels

        A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for conversion.

        GET /ads/facebook_ads/pixels
        """
        return await self._client._request(_OP_LIST_ADS_PIXELS, {}, params, request_options)

    async def list_ads_pixel_events(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelEventsParams],
    ) -> APIResponse[ListAdsPixelEventsResponse]:
        """The events a pixel has recorded

        Count over the last **90 days**, the window the integration uses so rare events don't disappear.

        GET /ads/facebook_ads/pixels/{id}/events
        """
        return await self._client._request(_OP_LIST_ADS_PIXEL_EVENTS, {"id": id}, params, request_options)

    async def deliver_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverAdsMediaParams],
    ) -> APIResponse[DeliverAdsMediaResponse]:
        """Delivers a file to the ad account

        Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per account and reuse it in as many ads as you want: that's how a creative with a feed version and a story version references each file. The image is ready immediately; the video starts as `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect stores nothing: store the `hash` or the `id` yourself.

        POST /ads/facebook_ads/media
        """
        return await self._client._request(_OP_DELIVER_ADS_MEDIA, {}, params, request_options)

    async def show_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowAdsVideoParams],
    ) -> APIResponse[ShowAdsVideoResponse]:
        """The processing of a delivered video

        Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id` is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame chosen by the network, used as the ad's thumbnail.

        GET /ads/facebook_ads/videos/{id}
        """
        return await self._client._request(_OP_SHOW_ADS_VIDEO, {"id": id}, params, request_options)

    async def deliver_google_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverGoogleAdsMediaParams],
    ) -> APIResponse[DeliverGoogleAdsMediaResponse]:
        """Delivers a file to the Google Ads account

        Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`, `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}` says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and has to finish within 60 seconds; for a large file, put it on YouTube and send its address.

        POST /ads/google_adwords/media
        """
        return await self._client._request(_OP_DELIVER_GOOGLE_ADS_MEDIA, {}, params, request_options)

    async def show_google_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowGoogleAdsVideoParams],
    ) -> APIResponse[ShowGoogleAdsVideoResponse]:
        """The processing of a video uploaded to Google Ads

        Only answers for videos this account received via `POST /ads/google_adwords/media`; any other `id` is `404`. Once `ready`, name the video in ads by `asset_id`.

        GET /ads/google_adwords/videos/{id}
        """
        return await self._client._request(_OP_SHOW_GOOGLE_ADS_VIDEO, {"id": id}, params, request_options)

    async def list_ads_custom_conversions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCustomConversionsParams],
    ) -> APIResponse[ListAdsCustomConversionsResponse]:
        """The account's custom conversions

        A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.

        GET /ads/facebook_ads/custom-conversions
        """
        return await self._client._request(_OP_LIST_ADS_CUSTOM_CONVERSIONS, {}, params, request_options)

    async def create_ads_custom_conversion(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCustomConversionParams],
    ) -> APIResponse[CreateAdsCustomConversionResponse]:
        """Creates a custom conversion

        Defines a custom conversion by the rule that triggers it. The created conversion appears in the next listing without `refresh`.

        POST /ads/facebook_ads/custom-conversions
        """
        return await self._client._request(_OP_CREATE_ADS_CUSTOM_CONVERSION, {}, params, request_options)

    async def list_ads_audiences(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAudiencesParams],
    ) -> APIResponse[ListAdsAudiencesResponse]:
        """The account's custom audiences

        Read-only. Creating audiences and uploading user lists are not part of this version.

        GET /ads/audiences
        """
        return await self._client._request(_OP_LIST_ADS_AUDIENCES, {}, params, request_options)

    async def search_ads_targeting(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[SearchAdsTargetingParams],
    ) -> APIResponse[SearchAdsTargetingResponse]:
        """Searches interests, places, and behaviors

        Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out of "the merchant has to already know the id".**

        GET /ads/targeting/search
        """
        return await self._client._request(_OP_SEARCH_ADS_TARGETING, {}, params, request_options)

    async def list_google_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsCreativeLibraryParams],
    ) -> APIResponse[ListGoogleAdsCreativeLibraryResponse]:
        """The Google Ads account's image or YouTube video library

        The images or YouTube videos already in the Google Ads account, newest first, with the `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).

        GET /ads/google_adwords/library
        """
        return await self._client._request(_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    async def list_google_ads_conversion_actions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsConversionActionsParams],
    ) -> APIResponse[ListGoogleAdsConversionActionsResponse]:
        """The Google Ads account's conversion actions

        The enabled conversion actions of the account. Only on a Google Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/google_adwords/conversion-actions
        """
        return await self._client._request(_OP_LIST_GOOGLE_ADS_CONVERSION_ACTIONS, {}, params, request_options)

    async def deliver_pinterest_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverPinterestAdsMediaParams],
    ) -> APIResponse[DeliverPinterestAdsMediaResponse]:
        """Delivers an image or a video to the Pinterest Ads account

        Pinterest ads promote a Pin.

        POST /ads/pinterest_ads/media
        """
        return await self._client._request(_OP_DELIVER_PINTEREST_ADS_MEDIA, {}, params, request_options)

    async def list_pinterest_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestAdsCreativeLibraryParams],
    ) -> APIResponse[ListPinterestAdsCreativeLibraryResponse]:
        """The Pins of the Pinterest Ads account

        The standard image or video Pins of the account's owner (`type`), which ads promote, with the `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in seconds, and no `url`.

        GET /ads/pinterest_ads/library
        """
        return await self._client._request(_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    async def show_pinterest_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowPinterestAdsVideoParams],
    ) -> APIResponse[ShowPinterestAdsVideoResponse]:
        """The processing of a video delivered to Pinterest Ads

        Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so `thumbnail_url` is `null`.

        GET /ads/pinterest_ads/videos/{id}
        """
        return await self._client._request(_OP_SHOW_PINTEREST_ADS_VIDEO, {"id": id}, params, request_options)

    async def deliver_linked_in_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverLinkedInAdsMediaParams],
    ) -> APIResponse[DeliverLinkedInAdsMediaResponse]:
        """Delivers an image or a video to the LinkedIn Ads account

        Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library, owned by the organization the account advertises for. The connected member needs a role on that page (Administrator or Sponsored Content Poster), or it answers `422 organization_role_required`.

        POST /ads/linkedin_ads/media
        """
        return await self._client._request(_OP_DELIVER_LINKED_IN_ADS_MEDIA, {}, params, request_options)

    async def show_linked_in_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowLinkedInAdsVideoParams],
    ) -> APIResponse[ShowLinkedInAdsVideoResponse]:
        """The processing of a video delivered to LinkedIn Ads

        Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id` is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.

        GET /ads/linkedin_ads/videos/{id}
        """
        return await self._client._request(_OP_SHOW_LINKED_IN_ADS_VIDEO, {"id": id}, params, request_options)

    async def list_linked_in_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsCreativeLibraryParams],
    ) -> APIResponse[ListLinkedInAdsCreativeLibraryResponse]:
        """The LinkedIn Ads account's image or video library

        The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn` or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).

        GET /ads/linkedin_ads/library
        """
        return await self._client._request(_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    async def list_linked_in_ads_organizations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsOrganizationsParams],
    ) -> APIResponse[ListLinkedInAdsOrganizationsResponse]:
        """The organizations the LinkedIn Ads connection can publish ads as

        The LinkedIn organizations (company pages) the connected member administers or posts sponsored content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the page, so the member needs one of these roles on it: the page the ad account advertises for is left out when the member has none, and using it answers `422 organization_role_required`. Only on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/linkedin_ads/organizations
        """
        return await self._client._request(_OP_LIST_LINKED_IN_ADS_ORGANIZATIONS, {}, params, request_options)

    async def deliver_tik_tok_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverTikTokAdsMediaParams],
    ) -> APIResponse[DeliverTikTokAdsMediaResponse]:
        """Delivers a file to the TikTok Ads account

        Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says `ready`; TikTok usually takes from 30 seconds to 5 minutes.

        POST /ads/tiktok_ads/media
        """
        return await self._client._request(_OP_DELIVER_TIK_TOK_ADS_MEDIA, {}, params, request_options)

    async def show_tik_tok_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowTikTokAdsVideoParams],
    ) -> APIResponse[ShowTikTokAdsVideoResponse]:
        """The processing of a video delivered to TikTok Ads

        Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id` is `404`. Once `ready`, name the video in ads by this `id`.

        GET /ads/tiktok_ads/videos/{id}
        """
        return await self._client._request(_OP_SHOW_TIK_TOK_ADS_VIDEO, {"id": id}, params, request_options)

    async def list_tik_tok_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsCreativeLibraryParams],
    ) -> APIResponse[ListTikTokAdsCreativeLibraryResponse]:
        """The TikTok Ads account's image or video library

        The images or videos already in the TikTok Ads account, newest first, with the `image_id` or `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).

        GET /ads/tiktok_ads/library
        """
        return await self._client._request(_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, {}, params, request_options)

    async def list_tik_tok_ads_identities(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsIdentitiesParams],
    ) -> APIResponse[ListTikTokAdsIdentitiesResponse]:
        """The TikTok Ads account's identities

        The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/tiktok_ads/identities
        """
        return await self._client._request(_OP_LIST_TIK_TOK_ADS_IDENTITIES, {}, params, request_options)

    async def deliver_chatgpt_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverChatgptAdsMediaParams],
    ) -> APIResponse[AdsChatgptMediaResponse]:
        """Delivers an image to the ChatGPT Ads account

        Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422 ads_unsupported_operation`.

        POST /ads/chatgpt_ads/media
        """
        return await self._client._request(_OP_DELIVER_CHATGPT_ADS_MEDIA, {}, params, request_options)

    async def get_chatgpt_ads_account(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetChatgptAdsAccountParams],
    ) -> APIResponse[GetChatgptAdsAccountResponse]:
        """The ChatGPT Ads ad account

        The account the connection's key belongs to: its currency, time zone, status and the review of its brand. **Check `review.status` before activating anything:** an account whose brand is still `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while it is `rejected` or the account is suspended.

        GET /ads/chatgpt_ads/account
        """
        return await self._client._request(_OP_GET_CHATGPT_ADS_ACCOUNT, {}, params, request_options)


class AsyncPostsResourceWithResponse(AsyncAPIResource):
    """`AsyncPostsResource`, returning an `APIResponse` with the status and headers."""

    async def list_merchant_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantPostsParams],
    ) -> APIResponse[ListMerchantPostsResponse]:
        """Lists the posts of all your customers

        Your account overview: the posts of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters combine.

        GET /merchants/posts
        """
        return await self._client._request(_OP_LIST_MERCHANT_POSTS, {}, params, request_options)

    async def list_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPostsParams],
    ) -> APIResponse[ListPostsResponse]:
        """Lists the customer's posts

        All of the customer's posts, most recent first. Filters are optional and combine.

        GET /posts
        """
        return await self._client._request(_OP_LIST_POSTS, {}, params, request_options)

    async def create_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePostParams],
    ) -> APIResponse[CreatePostResponse]:
        """Publishes a post

        Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it via `GET /posts/{uuid}`.

        POST /posts
        """
        return await self._client._request(_OP_CREATE_POST, {}, params, request_options)

    async def show_post(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ShowPostResponse]:
        """A post and its publishing status

        `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or `failed` (with `publishing.error`).

        GET /posts/{uuid}
        """
        return await self._client._request(_OP_SHOW_POST, {"uuid": uuid}, {}, request_options)

    async def list_pinterest_boards(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardsParams],
    ) -> APIResponse[ListPinterestBoardsResponse]:
        """The Pinterest account's boards

        Read live from the network, all pages.

        GET /posts/pinterest/boards
        """
        return await self._client._request(_OP_LIST_PINTEREST_BOARDS, {}, params, request_options)

    async def create_pinterest_board(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardParams],
    ) -> APIResponse[CreatePinterestBoardResponse]:
        """Creates a board in the Pinterest account

        Creates it on the network and returns the board, without storing anything in Connect.

        POST /posts/pinterest/boards
        """
        return await self._client._request(_OP_CREATE_PINTEREST_BOARD, {}, params, request_options)

    async def list_pinterest_board_sections(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardSectionsParams],
    ) -> APIResponse[ListPinterestBoardSectionsResponse]:
        """A board's sections

        Read live from the network.

        GET /posts/pinterest/boards/{board_id}/sections
        """
        return await self._client._request(_OP_LIST_PINTEREST_BOARD_SECTIONS, {"board_id": board_id}, params, request_options)

    async def create_pinterest_board_section(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardSectionParams],
    ) -> APIResponse[CreatePinterestBoardSectionResponse]:
        """Creates a section in a board

        Creates it on the network and returns the section, without storing anything in Connect.

        POST /posts/pinterest/boards/{board_id}/sections
        """
        return await self._client._request(_OP_CREATE_PINTEREST_BOARD_SECTION, {"board_id": board_id}, params, request_options)

    async def list_instagram_audios(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListInstagramAudiosParams],
    ) -> APIResponse[ListInstagramAudiosResponse]:
        """Licensed music for an Instagram Reel

        Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of `POST /posts`. Only licensed music, never original sounds, which Instagram drops when publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.

        GET /posts/instagram/audios
        """
        return await self._client._request(_OP_LIST_INSTAGRAM_AUDIOS, {}, params, request_options)

    async def list_you_tube_categories(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListYouTubeCategoriesParams],
    ) -> APIResponse[ListYouTubeCategoriesResponse]:
        """The categories a YouTube video accepts

        Only assignable categories. Cached by region and language.

        GET /posts/youtube/categories
        """
        return await self._client._request(_OP_LIST_YOU_TUBE_CATEGORIES, {}, params, request_options)

    async def get_tik_tok_creator_info(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetTikTokCreatorInfoParams],
    ) -> APIResponse[GetTikTokCreatorInfoResponse]:
        """What a TikTok account allows to post

        Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when publishing. With `customer_integration`, the connection must be of the `integration_slug` in the path.

        GET /posts/{integration_slug}/creator-info
        """
        return await self._client._request(_OP_GET_TIK_TOK_CREATOR_INFO, {"integration_slug": integration_slug}, params, request_options)

    async def list_tik_tok_business_music(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokBusinessMusicParams],
    ) -> APIResponse[ListTikTokBusinessMusicResponse]:
        """The music a TikTok Business video can use

        The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists them. The `music_sound_id` of `POST /posts` is the track's `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.

        GET /posts/tiktok_business/music
        """
        return await self._client._request(_OP_LIST_TIK_TOK_BUSINESS_MUSIC, {}, params, request_options)


class AsyncMediaResourceWithResponse(AsyncAPIResource):
    """`AsyncMediaResource`, returning an `APIResponse` with the status and headers."""

    async def list_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMediaParams],
    ) -> APIResponse[ListMediaResponse]:
        """Lists the customer's media

        Media still valid, most recent first.

        GET /media
        """
        return await self._client._request(_OP_LIST_MEDIA, {}, params, request_options)

    async def create_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateMediaParams],
    ) -> APIResponse[CreateMediaResponse]:
        """Uploads a file of up to 8 MB

        The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds `201` with the ready media and the `url`.

        POST /media
        """
        return await self._client._request(_OP_CREATE_MEDIA, {}, params, request_options)

    async def open_media_upload(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[OpenMediaUploadParams],
    ) -> APIResponse[OpenMediaUploadResponse]:
        """Opens an upload of a file in parts

        For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the size of each part and how many there are. Send each part via `PUT /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before `upload.expires_at`.

        POST /media/uploads
        """
        return await self._client._request(_OP_OPEN_MEDIA_UPLOAD, {}, params, request_options)

    async def show_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ShowMediaUploadResponse]:
        """The status of an upload in parts

        `received_parts` says which parts have already arrived, so you can resume an interrupted upload without sending everything again.

        GET /media/uploads/{uuid}
        """
        return await self._client._request(_OP_SHOW_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options)

    async def put_media_upload_part(
        self,
        uuid: Union[str, int],
        part: Union[str, int],
        data: bytes,
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[None]:
        """Uploads one part of the file

        The body is the raw content of the part (`application/octet-stream`), with exactly `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is read from it, and an unaccepted type is refused before anything is stored. After part 1, the others can go in any order and concurrently. Resending a part replaces the previous one. `Content-Length` is required and must be the exact part size: it is checked before the body is read. An image is at most 30 MB.

        PUT /media/uploads/{uuid}/parts/{part}
        """
        return await self._client._request(_OP_PUT_MEDIA_UPLOAD_PART, {"uuid": uuid, "part": part}, {}, request_options, content=data)

    async def complete_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[CompleteMediaUploadResponse]:
        """Assembles the parts and makes the media ready

        Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`: completing again responds `200` with the same media. Before it becomes ready, the whole file is checked: an image must end where its format says, and a video must be a sequence of MP4/MOV boxes from the first to the last byte. A file that fails is deleted and responds `422 media_content_invalid`.

        POST /media/uploads/{uuid}/complete
        """
        return await self._client._request(_OP_COMPLETE_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options)

    async def show_media(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ShowMediaResponse]:
        """A media item and its URL

        One of the customer's media items. The `url` is the same on every read, until `expires_at`. Media that has already expired responds `404`.

        GET /media/{uuid}
        """
        return await self._client._request(_OP_SHOW_MEDIA, {"uuid": uuid}, {}, request_options)

    async def list_merchant_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantMediaParams],
    ) -> APIResponse[ListMerchantMediaResponse]:
        """Lists the media of all your customers

        Your account overview: the still-valid media of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` narrows the list.

        GET /merchants/media
        """
        return await self._client._request(_OP_LIST_MERCHANT_MEDIA, {}, params, request_options)


class AsyncWebhooksResourceWithResponse(AsyncAPIResource):
    """`AsyncWebhooksResource`, returning an `APIResponse` with the status and headers."""

    async def list_webhook_endpoints(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListWebhookEndpointsResponse]:
        """Lists your webhook endpoints

        The addresses your account has registered, with the health status of each. An endpoint belongs to the account, not the customer: it receives events from all your customers. Also included: the events your account can subscribe to and the endpoint limit.

        GET /webhooks/endpoints
        """
        return await self._client._request(_OP_LIST_WEBHOOK_ENDPOINTS, {}, {}, request_options)

    async def create_webhook_endpoint(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookEndpointParams],
    ) -> APIResponse[CreateWebhookEndpointResponse]:
        """Registers a webhook endpoint

        Starts delivering the chosen events to the given address. The response includes the `secret` that signs deliveries, and this is the only time it appears: store it. If you lose it, generate another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is refused with 422 and `error_code: validation_error`.

        POST /webhooks/endpoints
        """
        return await self._client._request(_OP_CREATE_WEBHOOK_ENDPOINT, {}, params, request_options)

    async def get_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetWebhookEndpointResponse]:
        """Shows a webhook endpoint

        The endpoint and its health status. This is where you see whether it was disabled due to failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes back in this response.

        GET /webhooks/endpoints/{uuid}
        """
        return await self._client._request(_OP_GET_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)

    async def update_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookEndpointParams],
    ) -> APIResponse[UpdateWebhookEndpointResponse]:
        """Changes a webhook endpoint

        Changes the address, events, or description, or turns the endpoint on and off. `active: false` stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure count, but does not resend what was lost while it was off.

        PUT /webhooks/endpoints/{uuid}
        """
        return await self._client._request(_OP_UPDATE_WEBHOOK_ENDPOINT, {"uuid": uuid}, params, request_options)

    async def delete_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[DeleteWebhookEndpointResponse]:
        """Removes a webhook endpoint

        Stops delivering to this address immediately, including scheduled attempts.

        DELETE /webhooks/endpoints/{uuid}
        """
        return await self._client._request(_OP_DELETE_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)

    async def rotate_webhook_endpoint_secret(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[RotateWebhookEndpointSecretResponse]:
        """Generates a new secret

        Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period each delivery carries two `v1` signatures in the header, one per secret, so you can switch without losing events. The response is the only one that includes the new secret.

        POST /webhooks/endpoints/{uuid}/rotate-secret
        """
        return await self._client._request(_OP_ROTATE_WEBHOOK_ENDPOINT_SECRET, {"uuid": uuid}, {}, request_options)

    async def test_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[TestWebhookEndpointResponse]:
        """Sends a test event

        Sends now, and waits for the response, the most recent event in your account of the first type the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The response shows what your address returned. Limit of 10 tests per minute.

        POST /webhooks/endpoints/{uuid}/test
        """
        return await self._client._request(_OP_TEST_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)

    async def list_webhook_deliveries(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListWebhookDeliveriesResponse]:
        """Lists the latest deliveries

        The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with increasing `attempt`. History is kept for 30 days.

        GET /webhooks/endpoints/{uuid}/deliveries
        """
        return await self._client._request(_OP_LIST_WEBHOOK_DELIVERIES, {"uuid": uuid}, {}, request_options)

    async def redeliver_webhook_delivery(
        self,
        uuid: Union[str, int],
        delivery: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[RedeliverWebhookDeliveryResponse]:
        """Resends a delivery that exhausted its attempts

        Restarts the full attempt cycle for an event. Only the event's most recent attempt can be resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422, including when the event already has a cycle in progress. Sending happens in the background: track it through the deliveries list.

        POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
        """
        return await self._client._request(_OP_REDELIVER_WEBHOOK_DELIVERY, {"uuid": uuid, "delivery": delivery}, {}, request_options)

    async def list_webhook_subscriptions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListWebhookSubscriptionsParams],
    ) -> APIResponse[ListWebhookSubscriptionsResponse]:
        """Lists your webhooks

        The addresses your account has registered to receive events. A webhook belongs to the account, not the customer: a single address receives events from all your customers.

        GET /webhook-subscriptions

        Deprecated.
        """
        return await self._client._request(_OP_LIST_WEBHOOK_SUBSCRIPTIONS, {}, params, request_options)

    async def create_webhook_subscription(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookSubscriptionParams],
    ) -> APIResponse[CreateWebhookSubscriptionResponse]:
        """Registers a webhook

        Starts delivering the chosen events to the given address. Deliveries are signed: verify the signature before trusting the body.

        POST /webhook-subscriptions

        Deprecated.
        """
        return await self._client._request(_OP_CREATE_WEBHOOK_SUBSCRIPTION, {}, params, request_options)

    async def get_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetWebhookSubscriptionResponse]:
        """Shows a webhook

        A registration in your account.

        GET /webhook-subscriptions/{id}

        Deprecated.
        """
        return await self._client._request(_OP_GET_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options)

    async def update_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookSubscriptionParams],
    ) -> APIResponse[UpdateWebhookSubscriptionResponse]:
        """Updates a webhook

        Send only what changes. `PATCH` does the same.

        PUT /webhook-subscriptions/{id}

        Deprecated.
        """
        return await self._client._request(_OP_UPDATE_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options)

    async def patch_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchWebhookSubscriptionParams],
    ) -> APIResponse[PatchWebhookSubscriptionResponse]:
        """Updates a webhook

        Identical to `PUT` on this same route.

        PATCH /webhook-subscriptions/{id}

        Deprecated.
        """
        return await self._client._request(_OP_PATCH_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options)

    async def delete_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a webhook

        Stops delivering to this address. Events already delivered are not affected.

        DELETE /webhook-subscriptions/{id}

        Deprecated.
        """
        return await self._client._request(_OP_DELETE_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options)


class AsyncToolkitsResourceWithResponse(AsyncAPIResource):
    """`AsyncToolkitsResource`, returning an `APIResponse` with the status and headers."""

    async def list_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitsParams],
    ) -> APIResponse[ListToolkitsResponse]:
        """The toolkit catalog

        The apps Connect reaches via toolkit: each is described by a spec and executed by a generic engine, without the depth of a `GET /integrations` platform. The apps are the same for every merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say what your account can connect right now.

        GET /toolkits
        """
        return await self._client._request(_OP_LIST_TOOLKITS, {}, params, request_options)

    async def get_toolkit(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetToolkitResponse]:
        """A toolkit

        The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the customer, and the host variables (`base_url_params`) the customer fills in when connecting, such as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app and the `callback_url` to register in it.

        GET /toolkits/{toolkit_slug}
        """
        return await self._client._request(_OP_GET_TOOLKIT, {"toolkit_slug": toolkit_slug}, {}, request_options)

    async def list_toolkit_tools(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitToolsParams],
    ) -> APIResponse[ListToolkitToolsResponse]:
        """A toolkit's tools

        What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution receives and `output` the JSON Schema of what the app answers: they are what you hand to an agent so it can pick the tool, fill in the call and read the result. `access` says what the tool does to the account, whatever its `method`; `recommended` marks the ones to start with and `deprecated` the ones the app is retiring.

        GET /toolkits/{toolkit_slug}/tools
        """
        return await self._client._request(_OP_LIST_TOOLKIT_TOOLS, {"toolkit_slug": toolkit_slug}, params, request_options)

    async def get_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetToolResponse]:
        """A tool

        A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of its `arguments` and of what the app answers, and the essentials of that answer. The texts come in the language of `Accept-Language`.

        GET /tools/{tool_slug}
        """
        return await self._client._request(_OP_GET_TOOL, {"tool_slug": tool_slug}, {}, request_options)

    async def list_customer_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[ListCustomerToolkitsResponse]:
        """The customer's toolkit connections

        Each connection is an account of an app the customer linked through a toolkit, via the session or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in `customer_toolkit`. No secret leaves here.

        GET /customer-toolkits
        """
        return await self._client._request(_OP_LIST_CUSTOMER_TOOLKITS, {}, {}, request_options)

    async def create_customer_toolkit(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerToolkitParams],
    ) -> APIResponse[CreateCustomerToolkitResponse]:
        """Connects with a key, no UI

        For the merchant that already has the customer's key: the same connection the session makes, without the form. Connect sends the credential to the app once, to identify the account, and only then stores it.

        POST /customer-toolkits
        """
        return await self._client._request(_OP_CREATE_CUSTOMER_TOOLKIT, {}, params, request_options)

    async def get_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetCustomerToolkitResponse]:
        """A toolkit connection

        The connection by `uuid`. A connection of another customer, from the same merchant or not, responds 404.

        GET /customer-toolkits/{uuid}
        """
        return await self._client._request(_OP_GET_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options)

    async def update_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerToolkitParams],
    ) -> APIResponse[UpdateCustomerToolkitResponse]:
        """Changes what a toolkit connection allows

        Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of what was there, nothing is merged, and the credential, the account and the `status` stay as they are: it works on an `expired` connection too.

        PATCH /customer-toolkits/{uuid}
        """
        return await self._client._request(_OP_UPDATE_CUSTOMER_TOOLKIT, {"uuid": uuid}, params, request_options)

    async def delete_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[SuccessMessage]:
        """Removes a toolkit connection

        Deletes the connection and the credential stored with it. The app is not notified: the key or consent remain valid there, and the customer revokes them in the app itself if they want.

        DELETE /customer-toolkits/{uuid}
        """
        return await self._client._request(_OP_DELETE_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options)

    async def execute_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ExecuteToolParams],
    ) -> APIResponse[ExecuteToolResponse]:
        """Executes a tool

        Calls the app on the customer's account, once, without retry and without idempotency: Connect is a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app accepts is up to the app.

        POST /tools/{tool_slug}/execute
        """
        return await self._client._request(_OP_EXECUTE_TOOL, {"tool_slug": tool_slug}, params, request_options)

    async def get_toolkit_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetToolkitExecutionResponse]:
        """An execution

        The record of one of the customer's executions: what was asked of the app, what it responded and how long it took. Without the headers sent. Another customer's execution responds 404.

        GET /tools/executions/{uuid}
        """
        return await self._client._request(_OP_GET_TOOLKIT_EXECUTION, {"uuid": uuid}, {}, request_options)

    async def list_merchant_tool_executions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantToolExecutionsParams],
    ) -> APIResponse[ListMerchantToolExecutionsResponse]:
        """Lists tool executions across all your customers

        The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never credentials: one that isn't yours responds 403. It's the same row as `GET /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET /merchants/tools/executions/{uuid}`.

        GET /merchants/tools/executions
        """
        return await self._client._request(_OP_LIST_MERCHANT_TOOL_EXECUTIONS, {}, params, request_options)

    async def get_merchant_tool_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> APIResponse[GetMerchantToolExecutionResponse]:
        """A tool execution of any of your customers

        One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another merchant, or of a customer you removed, responds 404.

        GET /merchants/tools/executions/{uuid}
        """
        return await self._client._request(_OP_GET_MERCHANT_TOOL_EXECUTION, {"uuid": uuid}, {}, request_options)


class AsyncMerchantResource(AsyncAPIResource):
    """The account that integrates"""

    @cached_property
    def with_response(self) -> AsyncMerchantResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncMerchantResourceWithResponse(self._client)

    async def get_merchant_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantSettingsResponse:
        """The account, its limits and the enabled platforms

        The smoke test of a new integration: 200 here means the key is valid, the account is active and the API is responding.

        GET /merchants/settings
        """
        return cast(GetMerchantSettingsResponse, (await self._client._request(_OP_GET_MERCHANT_SETTINGS, {}, {}, request_options)).data)

    async def get_merchant_stats(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantStatsResponse:
        """Account totals

        How many customers, connections (and how many of them expired), posts, ads and tool executions your account has in Connect, counted at request time. There is no period: these are all-time totals.

        GET /merchants/stats
        """
        return cast(GetMerchantStatsResponse, (await self._client._request(_OP_GET_MERCHANT_STATS, {}, {}, request_options)).data)

    async def list_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListIntegrationsResponse:
        """The Connect platform catalog

        Everything Connect can collect, enabled for this account or not. What the merchant's plan enables is in `available_integrations` of `/merchants/settings`, and that subset is what they can offer their customers.

        GET /integrations
        """
        return cast(ListIntegrationsResponse, (await self._client._request(_OP_LIST_INTEGRATIONS, {}, {}, request_options)).data)


class AsyncMerchantCredentialsResource(AsyncAPIResource):
    """Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to the Meta integrations (`facebook_ads`, `facebook` and `instagram_business` with Facebook Login and the Meta app's App ID and App Secret; `instagram` with Instagram Login and the Instagram app's), to the other native integrations whose login is OAuth with a client id and secret (LinkedIn, Google, Ti…"""

    @cached_property
    def with_response(self) -> AsyncMerchantCredentialsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncMerchantCredentialsResourceWithResponse(self._client)

    async def get_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantCredentialResponse:
        """Shows the credential of an integration or toolkit

        The app registered for this integration or toolkit, without the `client_secret`. Includes the `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active connections it has issued.

        GET /merchants/credentials/{integration_slug}
        """
        return cast(GetMerchantCredentialResponse, (await self._client._request(_OP_GET_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options)).data)

    async def create_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> CreateMerchantCredentialResponse:
        """Registers your app for a native integration or an OAuth toolkit

        From here on, every new connection your customers make in this integration goes through your app: the consent screen shows your brand and API usage counts against your quota. Existing connections stay on the Reportei app until they are redone. Before registering, add the `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business login settings"). Your app must already be approved by the provider for the permissions the integration asks for, or send your own list…

        POST /merchants/credentials/{integration_slug}
        """
        return cast(CreateMerchantCredentialResponse, (await self._client._request(_OP_CREATE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options)).data)

    async def replace_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Any,
    ) -> ReplaceMerchantCredentialResponse:
        """Replaces the credential of an integration or toolkit

        Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the `client_id` means changing apps**, so every active connection issued by the previous app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces the API key; there is no connection to invalidate.

        PUT /merchants/credentials/{integration_slug}
        """
        return cast(ReplaceMerchantCredentialResponse, (await self._client._request(_OP_REPLACE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, params, request_options)).data)

    async def delete_merchant_credential(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> DeleteMerchantCredentialResponse:
        """Removes the credential of an integration or toolkit

        For a native integration, new connections go back to using the Reportei app. A toolkit has no Reportei app: a toolkit that only connects via OAuth stops connecting until you register another app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by key. Every active connection issued by your app is marked `expired` and must be redone by the customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`, removes the API key, and LLM gate…

        DELETE /merchants/credentials/{integration_slug}
        """
        return cast(DeleteMerchantCredentialResponse, (await self._client._request(_OP_DELETE_MERCHANT_CREDENTIAL, {"integration_slug": integration_slug}, {}, request_options)).data)


class AsyncCustomersResource(AsyncAPIResource):
    """The merchant's customers"""

    @cached_property
    def with_response(self) -> AsyncCustomersResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncCustomersResourceWithResponse(self._client)

    async def list_customers(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersParams],
    ) -> ListCustomersResponse:
        """Lists the merchant's customers

        Always restricted to the authenticated account's customers.

        GET /customers
        """
        return cast(ListCustomersResponse, (await self._client._request(_OP_LIST_CUSTOMERS, {}, params, request_options)).data)

    def list_customers_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersParams],
    ) -> AsyncIterator[Customer]:
        """Every item of `list_customers`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_CUSTOMERS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_CUSTOMERS, fetch, params)

    async def create_customer(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerParams],
    ) -> CreateCustomerResponse:
        """Creates a customer

        **The response carries `api_token`, and this is the only time it appears.** It is the value of that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to recover it. Persist it alongside the customer record, in the same transaction in which you create it.

        POST /customers
        """
        return cast(CreateCustomerResponse, (await self._client._request(_OP_CREATE_CUSTOMER, {}, params, request_options)).data)

    async def get_customer_settings(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerSettingsResponse:
        """The token's customer, with their connections

        Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover what the customer connected and the `uuid` of each connection, which is what the metrics endpoints ask for.

        GET /customers/settings
        """
        return cast(GetCustomerSettingsResponse, (await self._client._request(_OP_GET_CUSTOMER_SETTINGS, {}, {}, request_options)).data)

    async def get_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """A customer

        The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all of them at once.

        GET /customers/{uuid}
        """
        return cast(GetCustomerResponse, (await self._client._request(_OP_GET_CUSTOMER, {"uuid": uuid}, {}, request_options)).data)

    async def update_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerParams],
    ) -> UpdateCustomerResponse:
        """Renames a customer

        `name` is required on `PATCH` too: there is no partial update.

        PUT /customers/{uuid}
        """
        return cast(UpdateCustomerResponse, (await self._client._request(_OP_UPDATE_CUSTOMER, {"uuid": uuid}, params, request_options)).data)

    async def patch_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchCustomerParams],
    ) -> PatchCustomerResponse:
        """Renames a customer

        Identical to `PUT` on this same route: the application registers both verbs on the same handler.

        PATCH /customers/{uuid}
        """
        return cast(PatchCustomerResponse, (await self._client._request(_OP_PATCH_CUSTOMER, {"uuid": uuid}, params, request_options)).data)

    async def delete_customer(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a customer and their connections

        Irreversible, and cascades to the connections. That customer's token stops working. A customer with posts, media or ads is not removed.

        DELETE /customers/{uuid}
        """
        return cast(SuccessMessage, (await self._client._request(_OP_DELETE_CUSTOMER, {"uuid": uuid}, {}, request_options)).data)

    async def update_customer_payment_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerPaymentStatusParams],
    ) -> SuccessMessage:
        """Marks the customer as paying, or unmarks them

        **Legacy:** only for merchants still billed per paying customer. For every other merchant the customer is created as paying.

        POST /customers/{uuid}/update-payment-status

        Deprecated.
        """
        return cast(SuccessMessage, (await self._client._request(_OP_UPDATE_CUSTOMER_PAYMENT_STATUS, {"uuid": uuid}, params, request_options)).data)

    async def list_customers_with_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomersWithIntegrationsParams],
    ) -> ListCustomersWithIntegrationsResponse:
        """Lists your customers with each one's connections

        The same list as `GET /customers`, with connections embedded: each customer's `integrations` and the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per customer when you just want an overview.

        GET /customers/integrations
        """
        return cast(ListCustomersWithIntegrationsResponse, (await self._client._request(_OP_LIST_CUSTOMERS_WITH_INTEGRATIONS, {}, params, request_options)).data)


class AsyncCustomerIntegrationsResource(AsyncAPIResource):
    """A customer's connections to the platforms"""

    @cached_property
    def with_response(self) -> AsyncCustomerIntegrationsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncCustomerIntegrationsResourceWithResponse(self._client)

    async def create_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateIntegrationSessionParams],
    ) -> CreateIntegrationSessionResponse:
        """Opens the screen where the customer authorizes their accounts

        Returns `session_link`. Send the customer to that URL: that's where they log in to the platform and choose the accounts, without you implementing OAuth.

        POST /customer-integrations/session
        """
        return cast(CreateIntegrationSessionResponse, (await self._client._request(_OP_CREATE_INTEGRATION_SESSION, {}, params, request_options)).data)

    async def list_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> IntegrationSessionAccounts:
        """Lists the accounts the customer just authorized

        For a session created with `skip_session_screen: true`, after the customer returns to your `redirect_url`. Lists every account the customer's login reaches on that platform, and only the ones of the authorization this session started. Show them in your own picker and send the chosen ones to `POST` on this same path.

        GET /customer-integrations/session/{uuid}/accounts
        """
        return cast(IntegrationSessionAccounts, (await self._client._request(_OP_LIST_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, {}, request_options)).data)

    async def connect_integration_session_accounts(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ConnectIntegrationSessionAccountsParams],
    ) -> ConnectIntegrationSessionAccountsResponse:
        """Connects the accounts chosen from the authorization

        Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session. Each id must be one that `GET` on this same path listed: an account outside the authorization is refused.

        POST /customer-integrations/session/{uuid}/accounts
        """
        return cast(ConnectIntegrationSessionAccountsResponse, (await self._client._request(_OP_CONNECT_INTEGRATION_SESSION_ACCOUNTS, {"uuid": uuid}, params, request_options)).data)

    async def list_customer_integrations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomerIntegrationsParams],
    ) -> ListCustomerIntegrationsResponse:
        """Lists the customer's connections

        The connections of the `x-customer-token`'s customer, and the only way to discover each one's `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer returns from the authorization session.

        GET /customer-integrations
        """
        return cast(ListCustomerIntegrationsResponse, (await self._client._request(_OP_LIST_CUSTOMER_INTEGRATIONS, {}, params, request_options)).data)

    def list_customer_integrations_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListCustomerIntegrationsParams],
    ) -> AsyncIterator[CustomerIntegration]:
        """Every item of `list_customer_integrations`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_CUSTOMER_INTEGRATIONS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_CUSTOMER_INTEGRATIONS, fetch, params)

    async def get_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerIntegrationResponse:
        """A customer connection

        The connection must belong to the `x-customer-token`'s customer.

        GET /customer-integrations/{uuid}
        """
        return cast(GetCustomerIntegrationResponse, (await self._client._request(_OP_GET_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options)).data)

    async def delete_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteCustomerIntegrationParams],
    ) -> SuccessMessage:
        """Removes a customer connection

        **This endpoint authenticates differently from all the others.** It doesn't use `Authorization: Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id` in the query string. It's the endpoint the authorization screen itself calls, and the connection must belong to that session's customer.

        DELETE /customer-integrations/{uuid}
        """
        return cast(SuccessMessage, (await self._client._request(_OP_DELETE_CUSTOMER_INTEGRATION, {"uuid": uuid}, params, request_options)).data)

    async def remove_customer_integration(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a customer connection from your server

        Removes the connection for good, with the merchant key and the customer token, without an integration session. The connection must belong to the `x-customer-token`'s customer. Revoking or removing a connection doesn't take it off billing automatically: the period it was used is charged, and the lower price applies from the next renewal.

        DELETE /customers/integrations/{uuid}
        """
        return cast(SuccessMessage, (await self._client._request(_OP_REMOVE_CUSTOMER_INTEGRATION, {"uuid": uuid}, {}, request_options)).data)

    async def update_customer_integration_status(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerIntegrationStatusParams],
    ) -> UpdateCustomerIntegrationStatusResponse:
        """Changes a connection's status

        Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you already know, for example, that your customer revoked access on the network side, or to pause a connection you don't want to use for now.

        POST /customer-integrations/{uuid}/update-status
        """
        return cast(UpdateCustomerIntegrationStatusResponse, (await self._client._request(_OP_UPDATE_CUSTOMER_INTEGRATION_STATUS, {"uuid": uuid}, params, request_options)).data)

    async def create_shared_integration_session(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateSharedIntegrationSessionParams],
    ) -> CreateSharedIntegrationSessionResponse:
        """Creates a shared integration session

        Variant of `POST /customer-integrations/session` for when **the same source account** will be linked to several of your customers at once. Instead of one session per customer, you list the customer + source id pairs and get a single link.

        POST /customer-integrations/session-shared
        """
        return cast(CreateSharedIntegrationSessionResponse, (await self._client._request(_OP_CREATE_SHARED_INTEGRATION_SESSION, {}, params, request_options)).data)


class AsyncMetricsResource(AsyncAPIResource):
    """Reading a connection's metrics"""

    @cached_property
    def with_response(self) -> AsyncMetricsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncMetricsResourceWithResponse(self._client)

    async def list_metric_definitions(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMetricDefinitionsParams],
    ) -> ListMetricDefinitionsResponse:
        """The metrics a platform offers

        A platform's catalog: every available `reference_key`, with its default `component`, `metrics`, and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items: start with `recommended=true`, which returns only the main ones, in the order of Reportei's default report for that platform. To request a different value or breakdown, swap `metrics`/`dimensions` for keys from `meta.setup`.

        GET /metrics/{integration_slug}
        """
        return cast(ListMetricDefinitionsResponse, (await self._client._request(_OP_LIST_METRIC_DEFINITIONS, {"integration_slug": integration_slug}, params, request_options)).data)

    async def get_metrics(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsParams],
    ) -> GetMetricsResponse:
        """Reads metrics from a connection

        Synchronous. For long periods or many metrics, prefer the async version: here the request stays open while collection happens.

        POST /metrics/get-data
        """
        return cast(GetMetricsResponse, (await self._client._request(_OP_GET_METRICS, {}, params, request_options)).data)

    async def get_metrics_async(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetMetricsAsyncParams],
    ) -> GetMetricsAsyncResponse:
        """Requests metrics and receives them by webhook

        Responds immediately with a `request_id` and delivers the metrics later, as a webhook event. This is the recommended path for long periods.

        POST /metrics/get-data-async
        """
        return cast(GetMetricsAsyncResponse, (await self._client._request(_OP_GET_METRICS_ASYNC, {}, params, request_options)).data)


class AsyncAdsResource(AsyncAPIResource):
    """Ad management in your customers' ad accounts."""

    @cached_property
    def with_response(self) -> AsyncAdsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncAdsResourceWithResponse(self._client)

    async def list_merchant_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsCampaignsParams],
    ) -> ListMerchantAdsCampaignsResponse:
        """Lists the campaigns of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/campaigns
        """
        return cast(ListMerchantAdsCampaignsResponse, (await self._client._request(_OP_LIST_MERCHANT_ADS_CAMPAIGNS, {}, params, request_options)).data)

    def list_merchant_ads_campaigns_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsCampaignsParams],
    ) -> AsyncIterator[AdsCampaign]:
        """Every item of `list_merchant_ads_campaigns`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MERCHANT_ADS_CAMPAIGNS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MERCHANT_ADS_CAMPAIGNS, fetch, params)

    async def list_merchant_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsAdsetsParams],
    ) -> ListMerchantAdsAdsetsResponse:
        """Lists the ad sets of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads/adsets
        """
        return cast(ListMerchantAdsAdsetsResponse, (await self._client._request(_OP_LIST_MERCHANT_ADS_ADSETS, {}, params, request_options)).data)

    def list_merchant_ads_adsets_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsAdsetsParams],
    ) -> AsyncIterator[AdsAdset]:
        """Every item of `list_merchant_ads_adsets`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MERCHANT_ADS_ADSETS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MERCHANT_ADS_ADSETS, fetch, params)

    async def list_merchant_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsParams],
    ) -> ListMerchantAdsResponse:
        """Lists the ads of all your customers

        Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your customers and with just the API key, no `x-customer-token`.

        GET /merchants/ads
        """
        return cast(ListMerchantAdsResponse, (await self._client._request(_OP_LIST_MERCHANT_ADS, {}, params, request_options)).data)

    def list_merchant_ads_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantAdsParams],
    ) -> AsyncIterator[AdsAd]:
        """Every item of `list_merchant_ads`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MERCHANT_ADS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MERCHANT_ADS, fetch, params)

    async def get_ads_options(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsOptionsParams],
    ) -> AdsOptions:
        """The vocabulary of an ads integration

        What the integration accepts, level by level: the values of the common fields and the block only it knows. Does not depend on a connection.

        GET /ads/options
        """
        return cast(AdsOptions, (await self._client._request(_OP_GET_ADS_OPTIONS, {}, params, request_options)).data)

    async def list_ads_campaigns(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCampaignsParams],
    ) -> ListAdsCampaignsResponse:
        """Lists campaigns

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/campaigns
        """
        return cast(ListAdsCampaignsResponse, (await self._client._request(_OP_LIST_ADS_CAMPAIGNS, {}, params, request_options)).data)

    def list_ads_campaigns_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCampaignsParams],
    ) -> AsyncIterator[AdsCampaign]:
        """Every item of `list_ads_campaigns`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_ADS_CAMPAIGNS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_ADS_CAMPAIGNS, fetch, params)

    async def create_ads_campaign(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCampaignParams],
    ) -> CreateAdsCampaignResponse:
        """Creates a campaign

        Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO); without it, on each ad set (ABO).

        POST /ads/campaigns
        """
        return cast(CreateAdsCampaignResponse, (await self._client._request(_OP_CREATE_ADS_CAMPAIGN, {}, params, request_options)).data)

    async def get_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsCampaignParams],
    ) -> GetAdsCampaignResponse:
        """A campaign

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/campaigns/{id}
        """
        return cast(GetAdsCampaignResponse, (await self._client._request(_OP_GET_ADS_CAMPAIGN, {"id": id}, params, request_options)).data)

    async def update_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsCampaignParams],
    ) -> UpdateAdsCampaignResponse:
        """Updates a campaign

        Works for any campaign in the account. One created outside Connect enters the database on this write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/campaigns/{id}
        """
        return cast(UpdateAdsCampaignResponse, (await self._client._request(_OP_UPDATE_ADS_CAMPAIGN, {"id": id}, params, request_options)).data)

    async def delete_ads_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsCampaignParams],
    ) -> AdsDeleted:
        """Deletes a campaign

        Takes its ad sets and ads with it, in the integration and in the Connect database.

        DELETE /ads/campaigns/{id}
        """
        return cast(AdsDeleted, (await self._client._request(_OP_DELETE_ADS_CAMPAIGN, {"id": id}, params, request_options)).data)

    async def duplicate_campaign(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateCampaignParams],
    ) -> DuplicateCampaignResponse:
        """Duplicates a campaign

        Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status: active` activates it once it exists.

        POST /ads/campaigns/{id}/duplicate
        """
        return cast(DuplicateCampaignResponse, (await self._client._request(_OP_DUPLICATE_CAMPAIGN, {"id": id}, params, request_options)).data)

    async def duplicate_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdsetParams],
    ) -> DuplicateAdsetResponse:
        """Duplicates an ad set

        Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own campaign, without it). Audience, placements, optimization and promoted object come from the source; name, budget and schedule can change. It is created paused; `status: active` activates it once it exists.

        POST /ads/adsets/{id}/duplicate
        """
        return cast(DuplicateAdsetResponse, (await self._client._request(_OP_DUPLICATE_ADSET, {"id": id}, params, request_options)).data)

    async def list_ads_adsets(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAdsetsParams],
    ) -> ListAdsAdsetsResponse:
        """Lists ad sets

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads/adsets
        """
        return cast(ListAdsAdsetsResponse, (await self._client._request(_OP_LIST_ADS_ADSETS, {}, params, request_options)).data)

    def list_ads_adsets_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAdsetsParams],
    ) -> AsyncIterator[AdsAdset]:
        """Every item of `list_ads_adsets`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_ADS_ADSETS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_ADS_ADSETS, fetch, params)

    async def create_ads_adset(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsAdsetParams],
    ) -> CreateAdsAdsetResponse:
        """Creates an ad set

        In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        POST /ads/adsets
        """
        return cast(CreateAdsAdsetResponse, (await self._client._request(_OP_CREATE_ADS_ADSET, {}, params, request_options)).data)

    async def get_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdsAdsetParams],
    ) -> GetAdsAdsetResponse:
        """An ad set

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/adsets/{id}
        """
        return cast(GetAdsAdsetResponse, (await self._client._request(_OP_GET_ADS_ADSET, {"id": id}, params, request_options)).data)

    async def update_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdsAdsetParams],
    ) -> UpdateAdsAdsetResponse:
        """Updates an ad set

        Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409 budget_level_mismatch`.

        PATCH /ads/adsets/{id}
        """
        return cast(UpdateAdsAdsetResponse, (await self._client._request(_OP_UPDATE_ADS_ADSET, {"id": id}, params, request_options)).data)

    async def delete_ads_adset(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdsAdsetParams],
    ) -> AdsDeleted:
        """Deletes an ad set

        Takes its ads with it.

        DELETE /ads/adsets/{id}
        """
        return cast(AdsDeleted, (await self._client._request(_OP_DELETE_ADS_ADSET, {"id": id}, params, request_options)).data)

    async def list_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsParams],
    ) -> ListAdsResponse:
        """Lists ads

        Reads from the Connect database by default (`source=connect`): what Connect created or has already written in this account, like `GET /posts`. With `source=external`, reads the account live.

        GET /ads
        """
        return cast(ListAdsResponse, (await self._client._request(_OP_LIST_ADS, {}, params, request_options)).data)

    def list_ads_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsParams],
    ) -> AsyncIterator[AdsAd]:
        """Every item of `list_ads`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_ADS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_ADS, fetch, params)

    async def create_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsParams],
    ) -> CreateAdsResponse:
        """Creates an ad and the tree above it

        A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.

        POST /ads
        """
        return cast(CreateAdsResponse, (await self._client._request(_OP_CREATE_ADS, {}, params, request_options)).data)

    async def boost_ads_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[BoostAdsPostParams],
    ) -> BoostAdsPostResponse:
        """Boosts a post

        The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from the post.

        POST /ads/boost
        """
        return cast(BoostAdsPostResponse, (await self._client._request(_OP_BOOST_ADS_POST, {}, params, request_options)).data)

    async def validate_ads(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ValidateAdsParams],
    ) -> AdsValidation:
        """Validates the tree without creating anything

        The same body as `POST /ads`. The integration validates each level; those that depend on a parent that doesn't exist yet come back `skipped`. Does not record an operation and does not need an `Idempotency-Key`.

        POST /ads/validate
        """
        return cast(AdsValidation, (await self._client._request(_OP_VALIDATE_ADS, {}, params, request_options)).data)

    async def get_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetAdParams],
    ) -> GetAdResponse:
        """An ad

        From the Connect database by default; with `source=external`, live. With `source=connect`, an object Connect does not store responds 404.

        GET /ads/{id}
        """
        return cast(GetAdResponse, (await self._client._request(_OP_GET_AD, {"id": id}, params, request_options)).data)

    async def update_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateAdParams],
    ) -> UpdateAdResponse:
        """Updates an ad

        Name, status, and texts. A boosted ad cannot swap its creative (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story version (`asset_feed_creative_not_replaceable`).

        PATCH /ads/{id}
        """
        return cast(UpdateAdResponse, (await self._client._request(_OP_UPDATE_AD, {"id": id}, params, request_options)).data)

    async def delete_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeleteAdParams],
    ) -> AdsDeleted:
        """Deletes an ad

        The ad set and campaign remain.

        DELETE /ads/{id}
        """
        return cast(AdsDeleted, (await self._client._request(_OP_DELETE_AD, {"id": id}, params, request_options)).data)

    async def duplicate_ad(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DuplicateAdParams],
    ) -> DuplicateAdResponse:
        """Duplicates an ad

        The copy is always created paused, in the same ad set.

        POST /ads/{id}/duplicate
        """
        return cast(DuplicateAdResponse, (await self._client._request(_OP_DUPLICATE_AD, {"id": id}, params, request_options)).data)

    async def list_ads_pages(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPagesParams],
    ) -> ListAdsPagesResponse:
        """The pages the connection manages

        Each page includes the Instagram account linked to it, which is what an ad needs to publish through both.

        GET /ads/facebook_ads/pages
        """
        return cast(ListAdsPagesResponse, (await self._client._request(_OP_LIST_ADS_PAGES, {}, params, request_options)).data)

    async def list_ads_instagram_accounts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsInstagramAccountsParams],
    ) -> ListAdsInstagramAccountsResponse:
        """The ad account's Instagram accounts

        The accounts this ad account can use to publish.

        GET /ads/facebook_ads/instagram-accounts
        """
        return cast(ListAdsInstagramAccountsResponse, (await self._client._request(_OP_LIST_ADS_INSTAGRAM_ACCOUNTS, {}, params, request_options)).data)

    async def list_ads_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPostsParams],
    ) -> ListAdsPostsResponse:
        """The organic content that can be boosted

        Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts. With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.

        GET /ads/facebook_ads/posts
        """
        return cast(ListAdsPostsResponse, (await self._client._request(_OP_LIST_ADS_POSTS, {}, params, request_options)).data)

    async def list_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCreativeLibraryParams],
    ) -> ListAdsCreativeLibraryResponse:
        """The ad account's image or video library

        The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or `id`). Deleted images are left out.

        GET /ads/facebook_ads/library
        """
        return cast(ListAdsCreativeLibraryResponse, (await self._client._request(_OP_LIST_ADS_CREATIVE_LIBRARY, {}, params, request_options)).data)

    def list_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCreativeLibraryParams],
    ) -> AsyncIterator[CreativeLibraryItem]:
        """Every item of `list_ads_creative_library`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_ADS_CREATIVE_LIBRARY, fetch, params)

    async def list_ads_pixels(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelsParams],
    ) -> ListAdsPixelsResponse:
        """The ad account's pixels

        A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for conversion.

        GET /ads/facebook_ads/pixels
        """
        return cast(ListAdsPixelsResponse, (await self._client._request(_OP_LIST_ADS_PIXELS, {}, params, request_options)).data)

    async def list_ads_pixel_events(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsPixelEventsParams],
    ) -> ListAdsPixelEventsResponse:
        """The events a pixel has recorded

        Count over the last **90 days**, the window the integration uses so rare events don't disappear.

        GET /ads/facebook_ads/pixels/{id}/events
        """
        return cast(ListAdsPixelEventsResponse, (await self._client._request(_OP_LIST_ADS_PIXEL_EVENTS, {"id": id}, params, request_options)).data)

    async def deliver_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverAdsMediaParams],
    ) -> DeliverAdsMediaResponse:
        """Delivers a file to the ad account

        Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per account and reuse it in as many ads as you want: that's how a creative with a feed version and a story version references each file. The image is ready immediately; the video starts as `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect stores nothing: store the `hash` or the `id` yourself.

        POST /ads/facebook_ads/media
        """
        return cast(DeliverAdsMediaResponse, (await self._client._request(_OP_DELIVER_ADS_MEDIA, {}, params, request_options)).data)

    async def show_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowAdsVideoParams],
    ) -> ShowAdsVideoResponse:
        """The processing of a delivered video

        Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id` is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame chosen by the network, used as the ad's thumbnail.

        GET /ads/facebook_ads/videos/{id}
        """
        return cast(ShowAdsVideoResponse, (await self._client._request(_OP_SHOW_ADS_VIDEO, {"id": id}, params, request_options)).data)

    async def deliver_google_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverGoogleAdsMediaParams],
    ) -> DeliverGoogleAdsMediaResponse:
        """Delivers a file to the Google Ads account

        Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`, `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}` says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and has to finish within 60 seconds; for a large file, put it on YouTube and send its address.

        POST /ads/google_adwords/media
        """
        return cast(DeliverGoogleAdsMediaResponse, (await self._client._request(_OP_DELIVER_GOOGLE_ADS_MEDIA, {}, params, request_options)).data)

    async def show_google_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowGoogleAdsVideoParams],
    ) -> ShowGoogleAdsVideoResponse:
        """The processing of a video uploaded to Google Ads

        Only answers for videos this account received via `POST /ads/google_adwords/media`; any other `id` is `404`. Once `ready`, name the video in ads by `asset_id`.

        GET /ads/google_adwords/videos/{id}
        """
        return cast(ShowGoogleAdsVideoResponse, (await self._client._request(_OP_SHOW_GOOGLE_ADS_VIDEO, {"id": id}, params, request_options)).data)

    async def list_ads_custom_conversions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsCustomConversionsParams],
    ) -> ListAdsCustomConversionsResponse:
        """The account's custom conversions

        A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.

        GET /ads/facebook_ads/custom-conversions
        """
        return cast(ListAdsCustomConversionsResponse, (await self._client._request(_OP_LIST_ADS_CUSTOM_CONVERSIONS, {}, params, request_options)).data)

    async def create_ads_custom_conversion(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateAdsCustomConversionParams],
    ) -> CreateAdsCustomConversionResponse:
        """Creates a custom conversion

        Defines a custom conversion by the rule that triggers it. The created conversion appears in the next listing without `refresh`.

        POST /ads/facebook_ads/custom-conversions
        """
        return cast(CreateAdsCustomConversionResponse, (await self._client._request(_OP_CREATE_ADS_CUSTOM_CONVERSION, {}, params, request_options)).data)

    async def list_ads_audiences(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListAdsAudiencesParams],
    ) -> ListAdsAudiencesResponse:
        """The account's custom audiences

        Read-only. Creating audiences and uploading user lists are not part of this version.

        GET /ads/audiences
        """
        return cast(ListAdsAudiencesResponse, (await self._client._request(_OP_LIST_ADS_AUDIENCES, {}, params, request_options)).data)

    async def search_ads_targeting(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[SearchAdsTargetingParams],
    ) -> SearchAdsTargetingResponse:
        """Searches interests, places, and behaviors

        Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out of "the merchant has to already know the id".**

        GET /ads/targeting/search
        """
        return cast(SearchAdsTargetingResponse, (await self._client._request(_OP_SEARCH_ADS_TARGETING, {}, params, request_options)).data)

    async def list_google_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsCreativeLibraryParams],
    ) -> ListGoogleAdsCreativeLibraryResponse:
        """The Google Ads account's image or YouTube video library

        The images or YouTube videos already in the Google Ads account, newest first, with the `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).

        GET /ads/google_adwords/library
        """
        return cast(ListGoogleAdsCreativeLibraryResponse, (await self._client._request(_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, {}, params, request_options)).data)

    def list_google_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsCreativeLibraryParams],
    ) -> AsyncIterator[CreativeLibraryItem]:
        """Every item of `list_google_ads_creative_library`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_GOOGLE_ADS_CREATIVE_LIBRARY, fetch, params)

    async def list_google_ads_conversion_actions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListGoogleAdsConversionActionsParams],
    ) -> ListGoogleAdsConversionActionsResponse:
        """The Google Ads account's conversion actions

        The enabled conversion actions of the account. Only on a Google Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/google_adwords/conversion-actions
        """
        return cast(ListGoogleAdsConversionActionsResponse, (await self._client._request(_OP_LIST_GOOGLE_ADS_CONVERSION_ACTIONS, {}, params, request_options)).data)

    async def deliver_pinterest_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverPinterestAdsMediaParams],
    ) -> DeliverPinterestAdsMediaResponse:
        """Delivers an image or a video to the Pinterest Ads account

        Pinterest ads promote a Pin.

        POST /ads/pinterest_ads/media
        """
        return cast(DeliverPinterestAdsMediaResponse, (await self._client._request(_OP_DELIVER_PINTEREST_ADS_MEDIA, {}, params, request_options)).data)

    async def list_pinterest_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestAdsCreativeLibraryParams],
    ) -> ListPinterestAdsCreativeLibraryResponse:
        """The Pins of the Pinterest Ads account

        The standard image or video Pins of the account's owner (`type`), which ads promote, with the `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in seconds, and no `url`.

        GET /ads/pinterest_ads/library
        """
        return cast(ListPinterestAdsCreativeLibraryResponse, (await self._client._request(_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, {}, params, request_options)).data)

    def list_pinterest_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestAdsCreativeLibraryParams],
    ) -> AsyncIterator[CreativeLibraryItem]:
        """Every item of `list_pinterest_ads_creative_library`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_PINTEREST_ADS_CREATIVE_LIBRARY, fetch, params)

    async def show_pinterest_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowPinterestAdsVideoParams],
    ) -> ShowPinterestAdsVideoResponse:
        """The processing of a video delivered to Pinterest Ads

        Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so `thumbnail_url` is `null`.

        GET /ads/pinterest_ads/videos/{id}
        """
        return cast(ShowPinterestAdsVideoResponse, (await self._client._request(_OP_SHOW_PINTEREST_ADS_VIDEO, {"id": id}, params, request_options)).data)

    async def deliver_linked_in_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverLinkedInAdsMediaParams],
    ) -> DeliverLinkedInAdsMediaResponse:
        """Delivers an image or a video to the LinkedIn Ads account

        Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library, owned by the organization the account advertises for. The connected member needs a role on that page (Administrator or Sponsored Content Poster), or it answers `422 organization_role_required`.

        POST /ads/linkedin_ads/media
        """
        return cast(DeliverLinkedInAdsMediaResponse, (await self._client._request(_OP_DELIVER_LINKED_IN_ADS_MEDIA, {}, params, request_options)).data)

    async def show_linked_in_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowLinkedInAdsVideoParams],
    ) -> ShowLinkedInAdsVideoResponse:
        """The processing of a video delivered to LinkedIn Ads

        Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id` is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.

        GET /ads/linkedin_ads/videos/{id}
        """
        return cast(ShowLinkedInAdsVideoResponse, (await self._client._request(_OP_SHOW_LINKED_IN_ADS_VIDEO, {"id": id}, params, request_options)).data)

    async def list_linked_in_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsCreativeLibraryParams],
    ) -> ListLinkedInAdsCreativeLibraryResponse:
        """The LinkedIn Ads account's image or video library

        The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn` or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).

        GET /ads/linkedin_ads/library
        """
        return cast(ListLinkedInAdsCreativeLibraryResponse, (await self._client._request(_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, {}, params, request_options)).data)

    def list_linked_in_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsCreativeLibraryParams],
    ) -> AsyncIterator[CreativeLibraryItem]:
        """Every item of `list_linked_in_ads_creative_library`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_LINKED_IN_ADS_CREATIVE_LIBRARY, fetch, params)

    async def list_linked_in_ads_organizations(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListLinkedInAdsOrganizationsParams],
    ) -> ListLinkedInAdsOrganizationsResponse:
        """The organizations the LinkedIn Ads connection can publish ads as

        The LinkedIn organizations (company pages) the connected member administers or posts sponsored content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the page, so the member needs one of these roles on it: the page the ad account advertises for is left out when the member has none, and using it answers `422 organization_role_required`. Only on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/linkedin_ads/organizations
        """
        return cast(ListLinkedInAdsOrganizationsResponse, (await self._client._request(_OP_LIST_LINKED_IN_ADS_ORGANIZATIONS, {}, params, request_options)).data)

    async def deliver_tik_tok_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverTikTokAdsMediaParams],
    ) -> DeliverTikTokAdsMediaResponse:
        """Delivers a file to the TikTok Ads account

        Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says `ready`; TikTok usually takes from 30 seconds to 5 minutes.

        POST /ads/tiktok_ads/media
        """
        return cast(DeliverTikTokAdsMediaResponse, (await self._client._request(_OP_DELIVER_TIK_TOK_ADS_MEDIA, {}, params, request_options)).data)

    async def show_tik_tok_ads_video(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ShowTikTokAdsVideoParams],
    ) -> ShowTikTokAdsVideoResponse:
        """The processing of a video delivered to TikTok Ads

        Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id` is `404`. Once `ready`, name the video in ads by this `id`.

        GET /ads/tiktok_ads/videos/{id}
        """
        return cast(ShowTikTokAdsVideoResponse, (await self._client._request(_OP_SHOW_TIK_TOK_ADS_VIDEO, {"id": id}, params, request_options)).data)

    async def list_tik_tok_ads_creative_library(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsCreativeLibraryParams],
    ) -> ListTikTokAdsCreativeLibraryResponse:
        """The TikTok Ads account's image or video library

        The images or videos already in the TikTok Ads account, newest first, with the `image_id` or `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).

        GET /ads/tiktok_ads/library
        """
        return cast(ListTikTokAdsCreativeLibraryResponse, (await self._client._request(_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, {}, params, request_options)).data)

    def list_tik_tok_ads_creative_library_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsCreativeLibraryParams],
    ) -> AsyncIterator[CreativeLibraryItem]:
        """Every item of `list_tik_tok_ads_creative_library`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_TIK_TOK_ADS_CREATIVE_LIBRARY, fetch, params)

    async def list_tik_tok_ads_identities(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokAdsIdentitiesParams],
    ) -> ListTikTokAdsIdentitiesResponse:
        """The TikTok Ads account's identities

        The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.

        GET /ads/tiktok_ads/identities
        """
        return cast(ListTikTokAdsIdentitiesResponse, (await self._client._request(_OP_LIST_TIK_TOK_ADS_IDENTITIES, {}, params, request_options)).data)

    async def deliver_chatgpt_ads_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[DeliverChatgptAdsMediaParams],
    ) -> AdsChatgptMediaResponse:
        """Delivers an image to the ChatGPT Ads account

        Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422 ads_unsupported_operation`.

        POST /ads/chatgpt_ads/media
        """
        return cast(AdsChatgptMediaResponse, (await self._client._request(_OP_DELIVER_CHATGPT_ADS_MEDIA, {}, params, request_options)).data)

    async def get_chatgpt_ads_account(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetChatgptAdsAccountParams],
    ) -> GetChatgptAdsAccountResponse:
        """The ChatGPT Ads ad account

        The account the connection's key belongs to: its currency, time zone, status and the review of its brand. **Check `review.status` before activating anything:** an account whose brand is still `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while it is `rejected` or the account is suspended.

        GET /ads/chatgpt_ads/account
        """
        return cast(GetChatgptAdsAccountResponse, (await self._client._request(_OP_GET_CHATGPT_ADS_ACCOUNT, {}, params, request_options)).data)


class AsyncPostsResource(AsyncAPIResource):
    """Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok."""

    @cached_property
    def with_response(self) -> AsyncPostsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncPostsResourceWithResponse(self._client)

    async def list_merchant_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantPostsParams],
    ) -> ListMerchantPostsResponse:
        """Lists the posts of all your customers

        Your account overview: the posts of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters combine.

        GET /merchants/posts
        """
        return cast(ListMerchantPostsResponse, (await self._client._request(_OP_LIST_MERCHANT_POSTS, {}, params, request_options)).data)

    def list_merchant_posts_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantPostsParams],
    ) -> AsyncIterator[PostsPost]:
        """Every item of `list_merchant_posts`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MERCHANT_POSTS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MERCHANT_POSTS, fetch, params)

    async def list_posts(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPostsParams],
    ) -> ListPostsResponse:
        """Lists the customer's posts

        All of the customer's posts, most recent first. Filters are optional and combine.

        GET /posts
        """
        return cast(ListPostsResponse, (await self._client._request(_OP_LIST_POSTS, {}, params, request_options)).data)

    def list_posts_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPostsParams],
    ) -> AsyncIterator[PostsPost]:
        """Every item of `list_posts`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_POSTS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_POSTS, fetch, params)

    async def create_post(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePostParams],
    ) -> CreatePostResponse:
        """Publishes a post

        Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it via `GET /posts/{uuid}`.

        POST /posts
        """
        return cast(CreatePostResponse, (await self._client._request(_OP_CREATE_POST, {}, params, request_options)).data)

    async def show_post(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ShowPostResponse:
        """A post and its publishing status

        `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or `failed` (with `publishing.error`).

        GET /posts/{uuid}
        """
        return cast(ShowPostResponse, (await self._client._request(_OP_SHOW_POST, {"uuid": uuid}, {}, request_options)).data)

    async def list_pinterest_boards(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardsParams],
    ) -> ListPinterestBoardsResponse:
        """The Pinterest account's boards

        Read live from the network, all pages.

        GET /posts/pinterest/boards
        """
        return cast(ListPinterestBoardsResponse, (await self._client._request(_OP_LIST_PINTEREST_BOARDS, {}, params, request_options)).data)

    async def create_pinterest_board(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardParams],
    ) -> CreatePinterestBoardResponse:
        """Creates a board in the Pinterest account

        Creates it on the network and returns the board, without storing anything in Connect.

        POST /posts/pinterest/boards
        """
        return cast(CreatePinterestBoardResponse, (await self._client._request(_OP_CREATE_PINTEREST_BOARD, {}, params, request_options)).data)

    async def list_pinterest_board_sections(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListPinterestBoardSectionsParams],
    ) -> ListPinterestBoardSectionsResponse:
        """A board's sections

        Read live from the network.

        GET /posts/pinterest/boards/{board_id}/sections
        """
        return cast(ListPinterestBoardSectionsResponse, (await self._client._request(_OP_LIST_PINTEREST_BOARD_SECTIONS, {"board_id": board_id}, params, request_options)).data)

    async def create_pinterest_board_section(
        self,
        board_id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreatePinterestBoardSectionParams],
    ) -> CreatePinterestBoardSectionResponse:
        """Creates a section in a board

        Creates it on the network and returns the section, without storing anything in Connect.

        POST /posts/pinterest/boards/{board_id}/sections
        """
        return cast(CreatePinterestBoardSectionResponse, (await self._client._request(_OP_CREATE_PINTEREST_BOARD_SECTION, {"board_id": board_id}, params, request_options)).data)

    async def list_instagram_audios(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListInstagramAudiosParams],
    ) -> ListInstagramAudiosResponse:
        """Licensed music for an Instagram Reel

        Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of `POST /posts`. Only licensed music, never original sounds, which Instagram drops when publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.

        GET /posts/instagram/audios
        """
        return cast(ListInstagramAudiosResponse, (await self._client._request(_OP_LIST_INSTAGRAM_AUDIOS, {}, params, request_options)).data)

    def list_instagram_audios_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListInstagramAudiosParams],
    ) -> AsyncIterator[ListInstagramAudiosResponseAudiosItem]:
        """Every item of `list_instagram_audios`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_INSTAGRAM_AUDIOS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_INSTAGRAM_AUDIOS, fetch, params)

    async def list_you_tube_categories(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListYouTubeCategoriesParams],
    ) -> ListYouTubeCategoriesResponse:
        """The categories a YouTube video accepts

        Only assignable categories. Cached by region and language.

        GET /posts/youtube/categories
        """
        return cast(ListYouTubeCategoriesResponse, (await self._client._request(_OP_LIST_YOU_TUBE_CATEGORIES, {}, params, request_options)).data)

    async def get_tik_tok_creator_info(
        self,
        integration_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[GetTikTokCreatorInfoParams],
    ) -> GetTikTokCreatorInfoResponse:
        """What a TikTok account allows to post

        Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when publishing. With `customer_integration`, the connection must be of the `integration_slug` in the path.

        GET /posts/{integration_slug}/creator-info
        """
        return cast(GetTikTokCreatorInfoResponse, (await self._client._request(_OP_GET_TIK_TOK_CREATOR_INFO, {"integration_slug": integration_slug}, params, request_options)).data)

    async def list_tik_tok_business_music(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListTikTokBusinessMusicParams],
    ) -> ListTikTokBusinessMusicResponse:
        """The music a TikTok Business video can use

        The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists them. The `music_sound_id` of `POST /posts` is the track's `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.

        GET /posts/tiktok_business/music
        """
        return cast(ListTikTokBusinessMusicResponse, (await self._client._request(_OP_LIST_TIK_TOK_BUSINESS_MUSIC, {}, params, request_options)).data)


class AsyncMediaResource(AsyncAPIResource):
    """Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish it."""

    @cached_property
    def with_response(self) -> AsyncMediaResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncMediaResourceWithResponse(self._client)

    async def list_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMediaParams],
    ) -> ListMediaResponse:
        """Lists the customer's media

        Media still valid, most recent first.

        GET /media
        """
        return cast(ListMediaResponse, (await self._client._request(_OP_LIST_MEDIA, {}, params, request_options)).data)

    def list_media_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMediaParams],
    ) -> AsyncIterator[MediaMedia]:
        """Every item of `list_media`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MEDIA, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MEDIA, fetch, params)

    async def create_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateMediaParams],
    ) -> CreateMediaResponse:
        """Uploads a file of up to 8 MB

        The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds `201` with the ready media and the `url`.

        POST /media
        """
        return cast(CreateMediaResponse, (await self._client._request(_OP_CREATE_MEDIA, {}, params, request_options)).data)

    async def open_media_upload(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[OpenMediaUploadParams],
    ) -> OpenMediaUploadResponse:
        """Opens an upload of a file in parts

        For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the size of each part and how many there are. Send each part via `PUT /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before `upload.expires_at`.

        POST /media/uploads
        """
        return cast(OpenMediaUploadResponse, (await self._client._request(_OP_OPEN_MEDIA_UPLOAD, {}, params, request_options)).data)

    async def show_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ShowMediaUploadResponse:
        """The status of an upload in parts

        `received_parts` says which parts have already arrived, so you can resume an interrupted upload without sending everything again.

        GET /media/uploads/{uuid}
        """
        return cast(ShowMediaUploadResponse, (await self._client._request(_OP_SHOW_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options)).data)

    async def put_media_upload_part(
        self,
        uuid: Union[str, int],
        part: Union[str, int],
        data: bytes,
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        """Uploads one part of the file

        The body is the raw content of the part (`application/octet-stream`), with exactly `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is read from it, and an unaccepted type is refused before anything is stored. After part 1, the others can go in any order and concurrently. Resending a part replaces the previous one. `Content-Length` is required and must be the exact part size: it is checked before the body is read. An image is at most 30 MB.

        PUT /media/uploads/{uuid}/parts/{part}
        """
        await self._client._request(_OP_PUT_MEDIA_UPLOAD_PART, {"uuid": uuid, "part": part}, {}, request_options, content=data)

    async def complete_media_upload(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> CompleteMediaUploadResponse:
        """Assembles the parts and makes the media ready

        Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`: completing again responds `200` with the same media. Before it becomes ready, the whole file is checked: an image must end where its format says, and a video must be a sequence of MP4/MOV boxes from the first to the last byte. A file that fails is deleted and responds `422 media_content_invalid`.

        POST /media/uploads/{uuid}/complete
        """
        return cast(CompleteMediaUploadResponse, (await self._client._request(_OP_COMPLETE_MEDIA_UPLOAD, {"uuid": uuid}, {}, request_options)).data)

    async def show_media(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ShowMediaResponse:
        """A media item and its URL

        One of the customer's media items. The `url` is the same on every read, until `expires_at`. Media that has already expired responds `404`.

        GET /media/{uuid}
        """
        return cast(ShowMediaResponse, (await self._client._request(_OP_SHOW_MEDIA, {"uuid": uuid}, {}, request_options)).data)

    async def list_merchant_media(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantMediaParams],
    ) -> ListMerchantMediaResponse:
        """Lists the media of all your customers

        Your account overview: the still-valid media of all your customers, most recent first, with just the API key, no `x-customer-token`. `customer` narrows the list.

        GET /merchants/media
        """
        return cast(ListMerchantMediaResponse, (await self._client._request(_OP_LIST_MERCHANT_MEDIA, {}, params, request_options)).data)

    def list_merchant_media_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantMediaParams],
    ) -> AsyncIterator[MediaMedia]:
        """Every item of `list_merchant_media`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MERCHANT_MEDIA, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MERCHANT_MEDIA, fetch, params)


class AsyncWebhooksResource(AsyncWebhookHelpers):
    """Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`."""

    @cached_property
    def with_response(self) -> AsyncWebhooksResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncWebhooksResourceWithResponse(self._client)

    async def list_webhook_endpoints(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListWebhookEndpointsResponse:
        """Lists your webhook endpoints

        The addresses your account has registered, with the health status of each. An endpoint belongs to the account, not the customer: it receives events from all your customers. Also included: the events your account can subscribe to and the endpoint limit.

        GET /webhooks/endpoints
        """
        return cast(ListWebhookEndpointsResponse, (await self._client._request(_OP_LIST_WEBHOOK_ENDPOINTS, {}, {}, request_options)).data)

    async def create_webhook_endpoint(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookEndpointParams],
    ) -> CreateWebhookEndpointResponse:
        """Registers a webhook endpoint

        Starts delivering the chosen events to the given address. The response includes the `secret` that signs deliveries, and this is the only time it appears: store it. If you lose it, generate another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is refused with 422 and `error_code: validation_error`.

        POST /webhooks/endpoints
        """
        return cast(CreateWebhookEndpointResponse, (await self._client._request(_OP_CREATE_WEBHOOK_ENDPOINT, {}, params, request_options)).data)

    async def get_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetWebhookEndpointResponse:
        """Shows a webhook endpoint

        The endpoint and its health status. This is where you see whether it was disabled due to failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes back in this response.

        GET /webhooks/endpoints/{uuid}
        """
        return cast(GetWebhookEndpointResponse, (await self._client._request(_OP_GET_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)).data)

    async def update_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookEndpointParams],
    ) -> UpdateWebhookEndpointResponse:
        """Changes a webhook endpoint

        Changes the address, events, or description, or turns the endpoint on and off. `active: false` stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure count, but does not resend what was lost while it was off.

        PUT /webhooks/endpoints/{uuid}
        """
        return cast(UpdateWebhookEndpointResponse, (await self._client._request(_OP_UPDATE_WEBHOOK_ENDPOINT, {"uuid": uuid}, params, request_options)).data)

    async def delete_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> DeleteWebhookEndpointResponse:
        """Removes a webhook endpoint

        Stops delivering to this address immediately, including scheduled attempts.

        DELETE /webhooks/endpoints/{uuid}
        """
        return cast(DeleteWebhookEndpointResponse, (await self._client._request(_OP_DELETE_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)).data)

    async def rotate_webhook_endpoint_secret(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RotateWebhookEndpointSecretResponse:
        """Generates a new secret

        Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period each delivery carries two `v1` signatures in the header, one per secret, so you can switch without losing events. The response is the only one that includes the new secret.

        POST /webhooks/endpoints/{uuid}/rotate-secret
        """
        return cast(RotateWebhookEndpointSecretResponse, (await self._client._request(_OP_ROTATE_WEBHOOK_ENDPOINT_SECRET, {"uuid": uuid}, {}, request_options)).data)

    async def test_webhook_endpoint(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> TestWebhookEndpointResponse:
        """Sends a test event

        Sends now, and waits for the response, the most recent event in your account of the first type the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The response shows what your address returned. Limit of 10 tests per minute.

        POST /webhooks/endpoints/{uuid}/test
        """
        return cast(TestWebhookEndpointResponse, (await self._client._request(_OP_TEST_WEBHOOK_ENDPOINT, {"uuid": uuid}, {}, request_options)).data)

    async def list_webhook_deliveries(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListWebhookDeliveriesResponse:
        """Lists the latest deliveries

        The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with increasing `attempt`. History is kept for 30 days.

        GET /webhooks/endpoints/{uuid}/deliveries
        """
        return cast(ListWebhookDeliveriesResponse, (await self._client._request(_OP_LIST_WEBHOOK_DELIVERIES, {"uuid": uuid}, {}, request_options)).data)

    async def redeliver_webhook_delivery(
        self,
        uuid: Union[str, int],
        delivery: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RedeliverWebhookDeliveryResponse:
        """Resends a delivery that exhausted its attempts

        Restarts the full attempt cycle for an event. Only the event's most recent attempt can be resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422, including when the event already has a cycle in progress. Sending happens in the background: track it through the deliveries list.

        POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
        """
        return cast(RedeliverWebhookDeliveryResponse, (await self._client._request(_OP_REDELIVER_WEBHOOK_DELIVERY, {"uuid": uuid, "delivery": delivery}, {}, request_options)).data)

    async def list_webhook_subscriptions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListWebhookSubscriptionsParams],
    ) -> ListWebhookSubscriptionsResponse:
        """Lists your webhooks

        The addresses your account has registered to receive events. A webhook belongs to the account, not the customer: a single address receives events from all your customers.

        GET /webhook-subscriptions

        Deprecated.
        """
        return cast(ListWebhookSubscriptionsResponse, (await self._client._request(_OP_LIST_WEBHOOK_SUBSCRIPTIONS, {}, params, request_options)).data)

    async def create_webhook_subscription(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateWebhookSubscriptionParams],
    ) -> CreateWebhookSubscriptionResponse:
        """Registers a webhook

        Starts delivering the chosen events to the given address. Deliveries are signed: verify the signature before trusting the body.

        POST /webhook-subscriptions

        Deprecated.
        """
        return cast(CreateWebhookSubscriptionResponse, (await self._client._request(_OP_CREATE_WEBHOOK_SUBSCRIPTION, {}, params, request_options)).data)

    async def get_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetWebhookSubscriptionResponse:
        """Shows a webhook

        A registration in your account.

        GET /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(GetWebhookSubscriptionResponse, (await self._client._request(_OP_GET_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options)).data)

    async def update_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateWebhookSubscriptionParams],
    ) -> UpdateWebhookSubscriptionResponse:
        """Updates a webhook

        Send only what changes. `PATCH` does the same.

        PUT /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(UpdateWebhookSubscriptionResponse, (await self._client._request(_OP_UPDATE_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options)).data)

    async def patch_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[PatchWebhookSubscriptionParams],
    ) -> PatchWebhookSubscriptionResponse:
        """Updates a webhook

        Identical to `PUT` on this same route.

        PATCH /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(PatchWebhookSubscriptionResponse, (await self._client._request(_OP_PATCH_WEBHOOK_SUBSCRIPTION, {"id": id}, params, request_options)).data)

    async def delete_webhook_subscription(
        self,
        id: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a webhook

        Stops delivering to this address. Events already delivered are not affected.

        DELETE /webhook-subscriptions/{id}

        Deprecated.
        """
        return cast(SuccessMessage, (await self._client._request(_OP_DELETE_WEBHOOK_SUBSCRIPTION, {"id": id}, {}, request_options)).data)


class AsyncToolkitsResource(AsyncAPIResource):
    """Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode has no Reportei app: it only connects through the merchant's OAuth app, registered beforehand at `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` route, with the toolkit slug in place of the `integration_slug`); without that registration, an OAuth-only toolkit refuses the ses…"""

    @cached_property
    def with_response(self) -> AsyncToolkitsResourceWithResponse:
        """The same methods, returning an `APIResponse` with the status code and headers."""
        return AsyncToolkitsResourceWithResponse(self._client)

    async def list_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitsParams],
    ) -> ListToolkitsResponse:
        """The toolkit catalog

        The apps Connect reaches via toolkit: each is described by a spec and executed by a generic engine, without the depth of a `GET /integrations` platform. The apps are the same for every merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say what your account can connect right now.

        GET /toolkits
        """
        return cast(ListToolkitsResponse, (await self._client._request(_OP_LIST_TOOLKITS, {}, params, request_options)).data)

    async def get_toolkit(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetToolkitResponse:
        """A toolkit

        The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the customer, and the host variables (`base_url_params`) the customer fills in when connecting, such as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app and the `callback_url` to register in it.

        GET /toolkits/{toolkit_slug}
        """
        return cast(GetToolkitResponse, (await self._client._request(_OP_GET_TOOLKIT, {"toolkit_slug": toolkit_slug}, {}, request_options)).data)

    async def list_toolkit_tools(
        self,
        toolkit_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListToolkitToolsParams],
    ) -> ListToolkitToolsResponse:
        """A toolkit's tools

        What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution receives and `output` the JSON Schema of what the app answers: they are what you hand to an agent so it can pick the tool, fill in the call and read the result. `access` says what the tool does to the account, whatever its `method`; `recommended` marks the ones to start with and `deprecated` the ones the app is retiring.

        GET /toolkits/{toolkit_slug}/tools
        """
        return cast(ListToolkitToolsResponse, (await self._client._request(_OP_LIST_TOOLKIT_TOOLS, {"toolkit_slug": toolkit_slug}, params, request_options)).data)

    async def get_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetToolResponse:
        """A tool

        A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of its `arguments` and of what the app answers, and the essentials of that answer. The texts come in the language of `Accept-Language`.

        GET /tools/{tool_slug}
        """
        return cast(GetToolResponse, (await self._client._request(_OP_GET_TOOL, {"tool_slug": tool_slug}, {}, request_options)).data)

    async def list_customer_toolkits(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ListCustomerToolkitsResponse:
        """The customer's toolkit connections

        Each connection is an account of an app the customer linked through a toolkit, via the session or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in `customer_toolkit`. No secret leaves here.

        GET /customer-toolkits
        """
        return cast(ListCustomerToolkitsResponse, (await self._client._request(_OP_LIST_CUSTOMER_TOOLKITS, {}, {}, request_options)).data)

    async def create_customer_toolkit(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[CreateCustomerToolkitParams],
    ) -> CreateCustomerToolkitResponse:
        """Connects with a key, no UI

        For the merchant that already has the customer's key: the same connection the session makes, without the form. Connect sends the credential to the app once, to identify the account, and only then stores it.

        POST /customer-toolkits
        """
        return cast(CreateCustomerToolkitResponse, (await self._client._request(_OP_CREATE_CUSTOMER_TOOLKIT, {}, params, request_options)).data)

    async def get_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetCustomerToolkitResponse:
        """A toolkit connection

        The connection by `uuid`. A connection of another customer, from the same merchant or not, responds 404.

        GET /customer-toolkits/{uuid}
        """
        return cast(GetCustomerToolkitResponse, (await self._client._request(_OP_GET_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options)).data)

    async def update_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[UpdateCustomerToolkitParams],
    ) -> UpdateCustomerToolkitResponse:
        """Changes what a toolkit connection allows

        Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of what was there, nothing is merged, and the credential, the account and the `status` stay as they are: it works on an `expired` connection too.

        PATCH /customer-toolkits/{uuid}
        """
        return cast(UpdateCustomerToolkitResponse, (await self._client._request(_OP_UPDATE_CUSTOMER_TOOLKIT, {"uuid": uuid}, params, request_options)).data)

    async def delete_customer_toolkit(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuccessMessage:
        """Removes a toolkit connection

        Deletes the connection and the credential stored with it. The app is not notified: the key or consent remain valid there, and the customer revokes them in the app itself if they want.

        DELETE /customer-toolkits/{uuid}
        """
        return cast(SuccessMessage, (await self._client._request(_OP_DELETE_CUSTOMER_TOOLKIT, {"uuid": uuid}, {}, request_options)).data)

    async def execute_tool(
        self,
        tool_slug: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ExecuteToolParams],
    ) -> ExecuteToolResponse:
        """Executes a tool

        Calls the app on the customer's account, once, without retry and without idempotency: Connect is a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app accepts is up to the app.

        POST /tools/{tool_slug}/execute
        """
        return cast(ExecuteToolResponse, (await self._client._request(_OP_EXECUTE_TOOL, {"tool_slug": tool_slug}, params, request_options)).data)

    async def get_toolkit_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetToolkitExecutionResponse:
        """An execution

        The record of one of the customer's executions: what was asked of the app, what it responded and how long it took. Without the headers sent. Another customer's execution responds 404.

        GET /tools/executions/{uuid}
        """
        return cast(GetToolkitExecutionResponse, (await self._client._request(_OP_GET_TOOLKIT_EXECUTION, {"uuid": uuid}, {}, request_options)).data)

    async def list_merchant_tool_executions(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantToolExecutionsParams],
    ) -> ListMerchantToolExecutionsResponse:
        """Lists tool executions across all your customers

        The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never credentials: one that isn't yours responds 403. It's the same row as `GET /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET /merchants/tools/executions/{uuid}`.

        GET /merchants/tools/executions
        """
        return cast(ListMerchantToolExecutionsResponse, (await self._client._request(_OP_LIST_MERCHANT_TOOL_EXECUTIONS, {}, params, request_options)).data)

    def list_merchant_tool_executions_all(
        self,
        *,
        request_options: Optional[RequestOptions] = None,
        **params: Unpack[ListMerchantToolExecutionsParams],
    ) -> AsyncIterator[ToolkitExecution]:
        """Every item of `list_merchant_tool_executions`, fetching the next page as you iterate."""
        async def fetch(page: Dict[str, Any]) -> Any:
            return (await self._client._request(_OP_LIST_MERCHANT_TOOL_EXECUTIONS, {}, {**params, **page}, request_options)).data

        return apaginate(_PAGES_LIST_MERCHANT_TOOL_EXECUTIONS, fetch, params)

    async def get_merchant_tool_execution(
        self,
        uuid: Union[str, int],
        /,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMerchantToolExecutionResponse:
        """A tool execution of any of your customers

        One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another merchant, or of a customer you removed, responds 404.

        GET /merchants/tools/executions/{uuid}
        """
        return cast(GetMerchantToolExecutionResponse, (await self._client._request(_OP_GET_MERCHANT_TOOL_EXECUTION, {"uuid": uuid}, {}, request_options)).data)


class ConnectResources(SyncAPIClient):
    """The resources of the API, one per tag of the OpenAPI document."""

    @cached_property
    def merchant(self) -> MerchantResource:
        """The account that integrates"""
        return MerchantResource(self)

    @cached_property
    def merchant_credentials(self) -> MerchantCredentialsResource:
        """Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to…"""
        return MerchantCredentialsResource(self)

    @cached_property
    def customers(self) -> CustomersResource:
        """The merchant's customers"""
        return CustomersResource(self)

    @cached_property
    def customer_integrations(self) -> CustomerIntegrationsResource:
        """A customer's connections to the platforms"""
        return CustomerIntegrationsResource(self)

    @cached_property
    def metrics(self) -> MetricsResource:
        """Reading a connection's metrics"""
        return MetricsResource(self)

    @cached_property
    def ads(self) -> AdsResource:
        """Ad management in your customers' ad accounts."""
        return AdsResource(self)

    @cached_property
    def posts(self) -> PostsResource:
        """Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok."""
        return PostsResource(self)

    @cached_property
    def media(self) -> MediaResource:
        """Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish…"""
        return MediaResource(self)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        """Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`."""
        return WebhooksResource(self)

    @cached_property
    def toolkits(self) -> ToolkitsResource:
        """Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode ha…"""
        return ToolkitsResource(self)


class AsyncConnectResources(AsyncAPIClient):
    """The resources of the API, one per tag of the OpenAPI document."""

    @cached_property
    def merchant(self) -> AsyncMerchantResource:
        """The account that integrates"""
        return AsyncMerchantResource(self)

    @cached_property
    def merchant_credentials(self) -> AsyncMerchantCredentialsResource:
        """Your own OAuth app, registered per integration, issuing your customers' new connections. Also your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the integrations). Applies to…"""
        return AsyncMerchantCredentialsResource(self)

    @cached_property
    def customers(self) -> AsyncCustomersResource:
        """The merchant's customers"""
        return AsyncCustomersResource(self)

    @cached_property
    def customer_integrations(self) -> AsyncCustomerIntegrationsResource:
        """A customer's connections to the platforms"""
        return AsyncCustomerIntegrationsResource(self)

    @cached_property
    def metrics(self) -> AsyncMetricsResource:
        """Reading a connection's metrics"""
        return AsyncMetricsResource(self)

    @cached_property
    def ads(self) -> AsyncAdsResource:
        """Ad management in your customers' ad accounts."""
        return AsyncAdsResource(self)

    @cached_property
    def posts(self) -> AsyncPostsResource:
        """Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest, YouTube and TikTok."""
        return AsyncPostsResource(self)

    @cached_property
    def media(self) -> AsyncMediaResource:
        """Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL on `file.connect.reportei.com`, a domain the networks accept, including those that only pull media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever will publish…"""
        return AsyncMediaResource(self)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        """Signed notifications sent to your endpoints when a post finishes publishing, a connection changes status or is removed, and an integration session advances. Manage the endpoints here; the events and their bodies are under `webhooks`."""
        return AsyncWebhooksResource(self)

    @cached_property
    def toolkits(self) -> AsyncToolkitsResource:
        """Apps reached through toolkits: one spec per app, a generic engine, and actions executed on demand with the end customer's credential. Covers the long tail of apps that aren't metrics platforms: no collection, no webhooks and without the depth of a native integration. A toolkit with `oauth2` mode ha…"""
        return AsyncToolkitsResource(self)
