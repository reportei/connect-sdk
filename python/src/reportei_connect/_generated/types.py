# Generated from spec/openapi.json by codegen. Do not edit.
# fmt: off
from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple, Union

from typing_extensions import Literal, NotRequired, TypeAlias, TypedDict

from .._files import FileContent

__all__ = [
    "AdsAd",
    "AdsAdChatgptAds",
    "AdsAdFacebookAds",
    "AdsAdGoogleAdwords",
    "AdsAdInput",
    "AdsAdInputFacebookAds",
    "AdsAdInputMediaItem",
    "AdsAdLinkedinAds",
    "AdsAdPinterestAds",
    "AdsAdTiktokAds",
    "AdsAdUpdate",
    "AdsAdset",
    "AdsAdsetChatgptAds",
    "AdsAdsetDuplicateRequest",
    "AdsAdsetDuplicateRequestSchedule",
    "AdsAdsetFacebookAds",
    "AdsAdsetFacebookAdsTargeting",
    "AdsAdsetGoogleAdwords",
    "AdsAdsetInput",
    "AdsAdsetInputFacebookAds",
    "AdsAdsetInputFacebookAdsPlacements",
    "AdsAdsetInputFacebookAdsTargeting",
    "AdsAdsetInputSchedule",
    "AdsAdsetInputTargeting",
    "AdsAdsetLinkedinAds",
    "AdsAdsetLinkedinAdsLocale",
    "AdsAdsetPinterestAds",
    "AdsAdsetSchedule",
    "AdsAdsetTargeting",
    "AdsAdsetTiktokAds",
    "AdsAdsetTiktokAdsFrequency",
    "AdsAdsetUpdate",
    "AdsAdsetUpdateChatgptAds",
    "AdsAdsetUpdateFacebookAds",
    "AdsAdsetUpdateFacebookAdsPlacements",
    "AdsAdsetUpdateFacebookAdsTargeting",
    "AdsAdsetUpdateSchedule",
    "AdsAdsetUpdateTargeting",
    "AdsBoostAdInput",
    "AdsBoostAdInputFacebookAds",
    "AdsBoostRequest",
    "AdsBoostRequestAdsetVariant1",
    "AdsBoostRequestAdsetVariant2",
    "AdsBoostRequestAdsetVariant2FacebookAds",
    "AdsBoostRequestAdsetVariant2FacebookAdsPlacements",
    "AdsBoostRequestAdsetVariant2FacebookAdsTargeting",
    "AdsBoostRequestAdsetVariant2Schedule",
    "AdsBoostRequestAdsetVariant2Targeting",
    "AdsBoostRequestCampaignVariant1",
    "AdsBoostRequestCampaignVariant2",
    "AdsBoostRequestCampaignVariant2FacebookAds",
    "AdsBudget",
    "AdsBudgetInput",
    "AdsCampaign",
    "AdsCampaignChatgptAds",
    "AdsCampaignChatgptAdsSchedule",
    "AdsCampaignDuplicateRequest",
    "AdsCampaignFacebookAds",
    "AdsCampaignGoogleAdwords",
    "AdsCampaignInput",
    "AdsCampaignInputFacebookAds",
    "AdsCampaignLinkedinAds",
    "AdsCampaignPinterestAds",
    "AdsCampaignPinterestAdsSchedule",
    "AdsCampaignTiktokAds",
    "AdsCampaignUpdate",
    "AdsCampaignUpdateFacebookAds",
    "AdsChatgptAccount",
    "AdsChatgptAccountReview",
    "AdsChatgptAdInput",
    "AdsChatgptAdInputChatgptAds",
    "AdsChatgptAdsetInput",
    "AdsChatgptCampaignInput",
    "AdsChatgptCampaignInputSchedule",
    "AdsChatgptMediaResponse",
    "AdsChatgptMediaResponseData",
    "AdsDeleted",
    "AdsDeletedData",
    "AdsDuplicateRequest",
    "AdsError",
    "AdsErrorCreatedItem",
    "AdsErrorIntegrationError",
    "AdsGoogleAdInput",
    "AdsGoogleAdInputGoogleAdwords",
    "AdsGoogleAdInputGoogleAdwordsImagesItem",
    "AdsGoogleCampaignInput",
    "AdsGoogleCampaignInputBidding",
    "AdsIdentity",
    "AdsIssue",
    "AdsLinkedInAdInput",
    "AdsLinkedInAdInputLinkedinAds",
    "AdsLinkedInAdsetInput",
    "AdsLinkedInAdsetInputLocale",
    "AdsOptions",
    "AdsOptionsData",
    "AdsOptionsDataChatgptAds",
    "AdsOptionsDataChatgptAdsAd",
    "AdsOptionsDataGoogleAdwords",
    "AdsOptionsDataGoogleAdwordsAd",
    "AdsOptionsDataLinkedinAds",
    "AdsOptionsDataLinkedinAdsAd",
    "AdsOptionsDataLinkedinAdsAdset",
    "AdsOptionsDataPinterestAds",
    "AdsOptionsDataPinterestAdsAd",
    "AdsOptionsDataTiktokAds",
    "AdsOptionsDataTiktokAdsAd",
    "AdsOrganization",
    "AdsPageLinks",
    "AdsPageMeta",
    "AdsPageMetaLinksItem",
    "AdsPinterestAdInput",
    "AdsPinterestAdInputPinterestAds",
    "AdsPinterestAdsetInput",
    "AdsPinterestCampaignInput",
    "AdsPinterestCampaignInputSchedule",
    "AdsTikTokAdInput",
    "AdsTikTokAdInputTiktokAds",
    "AdsTikTokAdsetInput",
    "AdsTikTokAdsetInputFrequency",
    "AdsTikTokCampaignInput",
    "AdsTreeRequest",
    "AdsTreeRequestAdsetVariant1",
    "AdsTreeRequestAdsetVariant2",
    "AdsTreeRequestAdsetVariant2FacebookAds",
    "AdsTreeRequestAdsetVariant2FacebookAdsPlacements",
    "AdsTreeRequestAdsetVariant2FacebookAdsTargeting",
    "AdsTreeRequestAdsetVariant2Schedule",
    "AdsTreeRequestAdsetVariant2Targeting",
    "AdsTreeRequestCampaignVariant1",
    "AdsTreeRequestCampaignVariant2",
    "AdsTreeRequestCampaignVariant2FacebookAds",
    "AdsValidation",
    "AdsValidationData",
    "AdsValidationDataResultsItem",
    "AllowedTools",
    "Audience",
    "AudienceApproximateSize",
    "BoostAdsPostParams",
    "BoostAdsPostParamsAdsetVariant1",
    "BoostAdsPostParamsAdsetVariant2",
    "BoostAdsPostParamsAdsetVariant2FacebookAds",
    "BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements",
    "BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting",
    "BoostAdsPostParamsAdsetVariant2Schedule",
    "BoostAdsPostParamsAdsetVariant2Targeting",
    "BoostAdsPostParamsCampaignVariant1",
    "BoostAdsPostParamsCampaignVariant2",
    "BoostAdsPostParamsCampaignVariant2FacebookAds",
    "BoostAdsPostResponse",
    "CompleteMediaUploadResponse",
    "ConnectIntegrationSessionAccountsParams",
    "ConnectIntegrationSessionAccountsResponse",
    "ConversionAction",
    "CreateAdsAdsetParams",
    "CreateAdsAdsetParamsFacebookAds",
    "CreateAdsAdsetParamsFacebookAdsPlacements",
    "CreateAdsAdsetParamsFacebookAdsTargeting",
    "CreateAdsAdsetParamsSchedule",
    "CreateAdsAdsetParamsTargeting",
    "CreateAdsAdsetResponse",
    "CreateAdsCampaignParams",
    "CreateAdsCampaignParamsFacebookAds",
    "CreateAdsCampaignResponse",
    "CreateAdsCustomConversionParams",
    "CreateAdsCustomConversionResponse",
    "CreateAdsParams",
    "CreateAdsParamsAdsetVariant1",
    "CreateAdsParamsAdsetVariant2",
    "CreateAdsParamsAdsetVariant2FacebookAds",
    "CreateAdsParamsAdsetVariant2FacebookAdsPlacements",
    "CreateAdsParamsAdsetVariant2FacebookAdsTargeting",
    "CreateAdsParamsAdsetVariant2Schedule",
    "CreateAdsParamsAdsetVariant2Targeting",
    "CreateAdsParamsCampaignVariant1",
    "CreateAdsParamsCampaignVariant2",
    "CreateAdsParamsCampaignVariant2FacebookAds",
    "CreateAdsResponse",
    "CreateCustomerParams",
    "CreateCustomerResponse",
    "CreateCustomerToolkitParams",
    "CreateCustomerToolkitResponse",
    "CreateIntegrationSessionParams",
    "CreateIntegrationSessionParamsSourceIdsItem",
    "CreateIntegrationSessionResponse",
    "CreateMediaParams",
    "CreateMediaResponse",
    "CreateMerchantCredentialParams",
    "CreateMerchantCredentialParamsBodyVariant1",
    "CreateMerchantCredentialResponse",
    "CreatePinterestBoardParams",
    "CreatePinterestBoardResponse",
    "CreatePinterestBoardSectionParams",
    "CreatePinterestBoardSectionResponse",
    "CreatePinterestBoardSectionResponseSection",
    "CreatePostParams",
    "CreatePostParamsFacebook",
    "CreatePostParamsFacebookLinkCardsItem",
    "CreatePostParamsFacebookTargeting",
    "CreatePostParamsGoogleMyBusiness",
    "CreatePostParamsInstagram",
    "CreatePostParamsLinkedin",
    "CreatePostParamsLinkedinPoll",
    "CreatePostParamsMediaItem",
    "CreatePostParamsMediaItemUserTagsItem",
    "CreatePostParamsPinterest",
    "CreatePostParamsThreads",
    "CreatePostParamsThreadsPollAttachment",
    "CreatePostParamsThreadsTextAttachment",
    "CreatePostParamsThreadsTextEntitiesItem",
    "CreatePostParamsTiktok",
    "CreatePostParamsYoutube",
    "CreatePostParamsYoutubeLocalizationsValue",
    "CreatePostResponse",
    "CreateSharedIntegrationSessionParams",
    "CreateSharedIntegrationSessionParamsSourceIdsItem",
    "CreateSharedIntegrationSessionResponse",
    "CreateWebhookEndpointParams",
    "CreateWebhookEndpointResponse",
    "CreateWebhookSubscriptionParams",
    "CreateWebhookSubscriptionResponse",
    "CreativeLibraryItem",
    "CustomConversion",
    "CustomConversionCreateRequest",
    "Customer",
    "CustomerCreated",
    "CustomerIntegration",
    "CustomerIntegrationIntegration",
    "CustomerToolkit",
    "CustomerToolkitRequest",
    "CustomerToolkitToolkit",
    "CustomerWithIntegrations",
    "CustomerWithIntegrationsAndToolkits",
    "CustomerWithIntegrationsAndToolkitsIntegrationsItem",
    "CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon",
    "CustomerWithIntegrationsAndToolkitsToolkitsItem",
    "CustomerWithIntegrationsIntegrationsItem",
    "CustomerWithIntegrationsIntegrationsItemIcon",
    "DeleteAdParams",
    "DeleteAdsAdsetParams",
    "DeleteAdsCampaignParams",
    "DeleteCustomerIntegrationParams",
    "DeleteMerchantCredentialResponse",
    "DeleteWebhookEndpointResponse",
    "DeliverAdsMediaParams",
    "DeliverAdsMediaResponse",
    "DeliverAdsMediaResponseData",
    "DeliverChatgptAdsMediaParams",
    "DeliverGoogleAdsMediaParams",
    "DeliverGoogleAdsMediaResponse",
    "DeliverGoogleAdsMediaResponseData",
    "DeliverLinkedInAdsMediaParams",
    "DeliverLinkedInAdsMediaResponse",
    "DeliverLinkedInAdsMediaResponseData",
    "DeliverPinterestAdsMediaParams",
    "DeliverPinterestAdsMediaResponse",
    "DeliverPinterestAdsMediaResponseData",
    "DeliverTikTokAdsMediaParams",
    "DeliverTikTokAdsMediaResponse",
    "DeliverTikTokAdsMediaResponseData",
    "DiscoveryListMeta",
    "DuplicateAdParams",
    "DuplicateAdResponse",
    "DuplicateAdsetParams",
    "DuplicateAdsetParamsSchedule",
    "DuplicateAdsetResponse",
    "DuplicateCampaignParams",
    "DuplicateCampaignResponse",
    "ExecuteToolParams",
    "ExecuteToolResponse",
    "ExecuteToolResponseVariant1",
    "FailureMessage",
    "FormValidationError",
    "GetAdParams",
    "GetAdResponse",
    "GetAdsAdsetParams",
    "GetAdsAdsetResponse",
    "GetAdsCampaignParams",
    "GetAdsCampaignResponse",
    "GetAdsOptionsParams",
    "GetChatgptAdsAccountParams",
    "GetChatgptAdsAccountResponse",
    "GetCustomerIntegrationResponse",
    "GetCustomerResponse",
    "GetCustomerSettingsResponse",
    "GetCustomerToolkitResponse",
    "GetMerchantCredentialResponse",
    "GetMerchantSettingsResponse",
    "GetMerchantStatsResponse",
    "GetMerchantToolExecutionResponse",
    "GetMetricsAsyncParams",
    "GetMetricsAsyncResponse",
    "GetMetricsParams",
    "GetMetricsResponse",
    "GetTikTokCreatorInfoParams",
    "GetTikTokCreatorInfoResponse",
    "GetTikTokCreatorInfoResponseCreatorInfo",
    "GetToolResponse",
    "GetToolkitExecutionResponse",
    "GetToolkitResponse",
    "GetWebhookEndpointResponse",
    "GetWebhookSubscriptionResponse",
    "InstagramAccount",
    "Integration",
    "IntegrationIcon",
    "IntegrationSession",
    "IntegrationSessionAccounts",
    "IntegrationSessionAccountsAccountsItem",
    "IntegrationSessionAccountsIntegration",
    "IntegrationSessionRequest",
    "IntegrationSessionRequestSourceIdsItem",
    "IntegrationStatus",
    "ListAdsAdsetsParams",
    "ListAdsAdsetsResponse",
    "ListAdsAudiencesParams",
    "ListAdsAudiencesResponse",
    "ListAdsCampaignsParams",
    "ListAdsCampaignsResponse",
    "ListAdsCreativeLibraryParams",
    "ListAdsCreativeLibraryResponse",
    "ListAdsCreativeLibraryResponsePaging",
    "ListAdsCustomConversionsParams",
    "ListAdsCustomConversionsResponse",
    "ListAdsInstagramAccountsParams",
    "ListAdsInstagramAccountsResponse",
    "ListAdsPagesParams",
    "ListAdsPagesResponse",
    "ListAdsParams",
    "ListAdsPixelEventsParams",
    "ListAdsPixelEventsResponse",
    "ListAdsPixelsParams",
    "ListAdsPixelsResponse",
    "ListAdsPostsParams",
    "ListAdsPostsResponse",
    "ListAdsResponse",
    "ListCustomerIntegrationsParams",
    "ListCustomerIntegrationsResponse",
    "ListCustomerToolkitsResponse",
    "ListCustomersParams",
    "ListCustomersResponse",
    "ListCustomersWithIntegrationsParams",
    "ListCustomersWithIntegrationsResponse",
    "ListGoogleAdsConversionActionsParams",
    "ListGoogleAdsConversionActionsResponse",
    "ListGoogleAdsCreativeLibraryParams",
    "ListGoogleAdsCreativeLibraryResponse",
    "ListGoogleAdsCreativeLibraryResponsePaging",
    "ListInstagramAudiosParams",
    "ListInstagramAudiosResponse",
    "ListInstagramAudiosResponseAudiosItem",
    "ListIntegrationsResponse",
    "ListLinkedInAdsCreativeLibraryParams",
    "ListLinkedInAdsCreativeLibraryResponse",
    "ListLinkedInAdsCreativeLibraryResponsePaging",
    "ListLinkedInAdsOrganizationsParams",
    "ListLinkedInAdsOrganizationsResponse",
    "ListMediaParams",
    "ListMediaResponse",
    "ListMerchantAdsAdsetsParams",
    "ListMerchantAdsAdsetsResponse",
    "ListMerchantAdsCampaignsParams",
    "ListMerchantAdsCampaignsResponse",
    "ListMerchantAdsParams",
    "ListMerchantAdsResponse",
    "ListMerchantMediaParams",
    "ListMerchantMediaResponse",
    "ListMerchantPostsParams",
    "ListMerchantPostsResponse",
    "ListMerchantToolExecutionsParams",
    "ListMerchantToolExecutionsResponse",
    "ListMetricDefinitionsParams",
    "ListMetricDefinitionsResponse",
    "ListMetricDefinitionsResponseMeta",
    "ListPinterestAdsCreativeLibraryParams",
    "ListPinterestAdsCreativeLibraryResponse",
    "ListPinterestAdsCreativeLibraryResponsePaging",
    "ListPinterestBoardSectionsParams",
    "ListPinterestBoardSectionsResponse",
    "ListPinterestBoardSectionsResponseSectionsItem",
    "ListPinterestBoardsParams",
    "ListPinterestBoardsResponse",
    "ListPostsParams",
    "ListPostsResponse",
    "ListTikTokAdsCreativeLibraryParams",
    "ListTikTokAdsCreativeLibraryResponse",
    "ListTikTokAdsCreativeLibraryResponsePaging",
    "ListTikTokAdsIdentitiesParams",
    "ListTikTokAdsIdentitiesResponse",
    "ListTikTokBusinessMusicParams",
    "ListTikTokBusinessMusicResponse",
    "ListTikTokBusinessMusicResponseMusicItem",
    "ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip",
    "ListToolkitToolsParams",
    "ListToolkitToolsResponse",
    "ListToolkitsParams",
    "ListToolkitsResponse",
    "ListWebhookDeliveriesResponse",
    "ListWebhookEndpointsResponse",
    "ListWebhookSubscriptionsParams",
    "ListWebhookSubscriptionsResponse",
    "ListYouTubeCategoriesParams",
    "ListYouTubeCategoriesResponse",
    "ListYouTubeCategoriesResponseCategoriesItem",
    "LlmChatCompletion",
    "LlmChatCompletionChoicesItem",
    "LlmChatCompletionChoicesItemMessage",
    "LlmChatCompletionChunk",
    "LlmChatCompletionChunkChoicesItem",
    "LlmChatCompletionChunkChoicesItemDelta",
    "LlmChatCompletionRequest",
    "LlmChatCompletionRequestMessagesItem",
    "LlmChatCompletionRequestStreamOptions",
    "LlmError",
    "LlmErrorError",
    "LlmMcpTool",
    "LlmModel",
    "LlmModelPricing",
    "LlmModelPricingLongContext",
    "LlmUsage",
    "McpToolsError",
    "MediaMedia",
    "MediaMediaUpload",
    "MerchantCredential",
    "MerchantLlmCredential",
    "MerchantLlmCredentialInput",
    "MerchantSettings",
    "MerchantSettingsAvailableIntegrationsItem",
    "MerchantSettingsLimits",
    "MerchantSettingsLimitsEndpointsValue",
    "MerchantSettingsUsage",
    "MerchantStats",
    "MerchantStatsAds",
    "MerchantStatsPosts",
    "MerchantStatsTools",
    "MessageError",
    "MetricDefinition",
    "MetricDefinitionDimensionsItemVariant2",
    "MetricDefinitionReferences",
    "MetricDefinitionsSetup",
    "MetricDefinitionsSetupDimensionsValue",
    "MetricDefinitionsSetupMetricsValue",
    "MetricFailure",
    "MetricRequestItem",
    "MetricsRequest",
    "MetricsValidationError",
    "OpenMediaUploadParams",
    "OpenMediaUploadResponse",
    "Page",
    "PaginationMeta",
    "PatchCustomerParams",
    "PatchCustomerResponse",
    "PatchWebhookSubscriptionParams",
    "PatchWebhookSubscriptionResponse",
    "Pixel",
    "PixelEvent",
    "PlanLimitError",
    "Post",
    "PostsCreateRequest",
    "PostsCreateRequestFacebook",
    "PostsCreateRequestFacebookLinkCardsItem",
    "PostsCreateRequestFacebookTargeting",
    "PostsCreateRequestGoogleMyBusiness",
    "PostsCreateRequestInstagram",
    "PostsCreateRequestLinkedin",
    "PostsCreateRequestLinkedinPoll",
    "PostsCreateRequestMediaItem",
    "PostsCreateRequestMediaItemUserTagsItem",
    "PostsCreateRequestPinterest",
    "PostsCreateRequestThreads",
    "PostsCreateRequestThreadsPollAttachment",
    "PostsCreateRequestThreadsTextAttachment",
    "PostsCreateRequestThreadsTextEntitiesItem",
    "PostsCreateRequestTiktok",
    "PostsCreateRequestYoutube",
    "PostsCreateRequestYoutubeLocalizationsValue",
    "PostsError",
    "PostsMedia",
    "PostsMediaUserTagsItem",
    "PostsPinterestBoard",
    "PostsPost",
    "PostsPostFacebook",
    "PostsPostFacebookLinkCardsItem",
    "PostsPostFacebookTargeting",
    "PostsPostGoogleMyBusiness",
    "PostsPostInstagram",
    "PostsPostLinkedin",
    "PostsPostLinkedinPoll",
    "PostsPostPinterest",
    "PostsPostThreads",
    "PostsPostThreadsPollAttachment",
    "PostsPostThreadsTextAttachment",
    "PostsPostThreadsTextEntitiesItem",
    "PostsPostTiktok",
    "PostsPostYoutube",
    "PostsPostYoutubeLocalizationsValue",
    "PostsPublishing",
    "PostsPublishingError",
    "RateLimitError",
    "RedeliverWebhookDeliveryResponse",
    "ReplaceMerchantCredentialParams",
    "ReplaceMerchantCredentialParamsBodyVariant1",
    "ReplaceMerchantCredentialResponse",
    "ResourceLimit",
    "RotateWebhookEndpointSecretResponse",
    "SearchAdsTargetingParams",
    "SearchAdsTargetingResponse",
    "ShowAdsVideoParams",
    "ShowAdsVideoResponse",
    "ShowAdsVideoResponseData",
    "ShowGoogleAdsVideoParams",
    "ShowGoogleAdsVideoResponse",
    "ShowGoogleAdsVideoResponseData",
    "ShowLinkedInAdsVideoParams",
    "ShowLinkedInAdsVideoResponse",
    "ShowLinkedInAdsVideoResponseData",
    "ShowMediaResponse",
    "ShowMediaUploadResponse",
    "ShowPinterestAdsVideoParams",
    "ShowPinterestAdsVideoResponse",
    "ShowPinterestAdsVideoResponseData",
    "ShowPostResponse",
    "ShowTikTokAdsVideoParams",
    "ShowTikTokAdsVideoResponse",
    "ShowTikTokAdsVideoResponseData",
    "SuccessMessage",
    "TargetingResult",
    "TargetingResultAudienceSize",
    "TestWebhookEndpointResponse",
    "Tool",
    "ToolEssential",
    "ToolExecuteRequest",
    "ToolExecutionSummary",
    "ToolGroup",
    "ToolNotAllowedError",
    "Toolkit",
    "ToolkitAppError",
    "ToolkitAppErrorApiError",
    "ToolkitAuth",
    "ToolkitBaseUrlParamsValue",
    "ToolkitExecution",
    "ToolkitExecutionError",
    "ToolkitFormField",
    "ToolkitGroup",
    "ToolkitOauthSetup",
    "ToolkitOauthSetupReview",
    "UpdateAdParams",
    "UpdateAdResponse",
    "UpdateAdsAdsetParams",
    "UpdateAdsAdsetParamsChatgptAds",
    "UpdateAdsAdsetParamsFacebookAds",
    "UpdateAdsAdsetParamsFacebookAdsPlacements",
    "UpdateAdsAdsetParamsFacebookAdsTargeting",
    "UpdateAdsAdsetParamsSchedule",
    "UpdateAdsAdsetParamsTargeting",
    "UpdateAdsAdsetResponse",
    "UpdateAdsCampaignParams",
    "UpdateAdsCampaignParamsFacebookAds",
    "UpdateAdsCampaignResponse",
    "UpdateCustomerIntegrationStatusParams",
    "UpdateCustomerIntegrationStatusResponse",
    "UpdateCustomerParams",
    "UpdateCustomerPaymentStatusParams",
    "UpdateCustomerResponse",
    "UpdateCustomerToolkitParams",
    "UpdateCustomerToolkitResponse",
    "UpdateWebhookEndpointParams",
    "UpdateWebhookEndpointResponse",
    "UpdateWebhookSubscriptionParams",
    "UpdateWebhookSubscriptionResponse",
    "ValidateAdsParams",
    "ValidateAdsParamsAdsetVariant1",
    "ValidateAdsParamsAdsetVariant2",
    "ValidateAdsParamsAdsetVariant2FacebookAds",
    "ValidateAdsParamsAdsetVariant2FacebookAdsPlacements",
    "ValidateAdsParamsAdsetVariant2FacebookAdsTargeting",
    "ValidateAdsParamsAdsetVariant2Schedule",
    "ValidateAdsParamsAdsetVariant2Targeting",
    "ValidateAdsParamsCampaignVariant1",
    "ValidateAdsParamsCampaignVariant2",
    "ValidateAdsParamsCampaignVariant2FacebookAds",
    "WEBHOOK_EVENT_TYPES",
    "WebhookDelivery",
    "WebhookEndpoint",
    "WebhookEvent",
    "WebhookEventData",
    "WebhookEventType",
    "WebhookSubscription",
]


class AdsAd(TypedDict):
    id: NotRequired[str]
    """The object's id on the ad platform (on Meta, the same as in Ads Manager)."""
    uuid: NotRequired[Optional[str]]
    """The Connect id. `null` when the object isn't in the Connect database (only with `source=external`)."""
    customer_uuid: NotRequired[Optional[str]]
    """The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`)."""
    customer_integration_uuid: NotRequired[Optional[str]]
    """The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted."""
    origin: NotRequired[Optional[Literal["created", "imported"]]]
    """`created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect."""
    synced_at: NotRequired[Optional[str]]
    """The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it."""
    deleted_at: NotRequired[Optional[str]]
    """Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`."""
    campaign_id: NotRequired[Optional[str]]
    adset_id: NotRequired[Optional[str]]
    name: NotRequired[Optional[str]]
    status: NotRequired[Optional[Literal["active", "paused"]]]
    effective_status: NotRequired[Optional[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]]
    """The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`)."""
    issues: NotRequired[Optional[List[AdsIssue]]]
    """Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read."""
    format: NotRequired[Optional[Literal["image", "video", "post"]]]
    """`post` is a boost."""
    headline: NotRequired[Optional[str]]
    body: NotRequired[Optional[str]]
    description: NotRequired[Optional[str]]
    link_url: NotRequired[Optional[str]]
    call_to_action: NotRequired[Optional[str]]
    thumbnail_url: NotRequired[Optional[str]]
    facebook_ads: NotRequired[AdsAdFacebookAds]
    created_at: NotRequired[Optional[str]]
    updated_at: NotRequired[Optional[str]]
    google_adwords: NotRequired[AdsAdGoogleAdwords]
    """Google Ads ads only, in place of `facebook_ads`."""
    tiktok_ads: NotRequired[AdsAdTiktokAds]
    """TikTok Ads ads only, in place of `facebook_ads`."""
    chatgpt_ads: NotRequired[AdsAdChatgptAds]
    """ChatGPT Ads ads only, in place of `facebook_ads`. A new ad is reviewed before it can deliver."""
    linkedin_ads: NotRequired[AdsAdLinkedinAds]
    """LinkedIn Ads ads only, in place of `facebook_ads`. An ad here is a LinkedIn creative backed by a dark post."""
    pinterest_ads: NotRequired[AdsAdPinterestAds]
    """Pinterest Ads ads only, in place of `facebook_ads`."""


class AdsAdChatgptAds(TypedDict):
    """ChatGPT Ads ads only, in place of `facebook_ads`. A new ad is reviewed before it can deliver."""

    file_id: NotRequired[Optional[str]]
    """The image, as `POST /ads/chatgpt_ads/media` named it."""
    review_status: NotRequired[Optional[Literal["in_review", "rejected", "approved"]]]


class AdsAdFacebookAds(TypedDict):
    creative_id: NotRequired[Optional[str]]
    page_id: NotRequired[Optional[str]]
    instagram_account_id: NotRequired[Optional[str]]
    post_id: NotRequired[Optional[str]]


class AdsAdGoogleAdwords(TypedDict):
    """Google Ads ads only, in place of `facebook_ads`."""

    approval_status: NotRequired[Optional[str]]
    """Google's policy review, e.g. `approved`, `approved_limited`, `disapproved`."""


class AdsAdInput(TypedDict):
    format: Literal["image", "video"]
    headline: NotRequired[Optional[str]]
    body: NotRequired[Optional[str]]
    description: NotRequired[Optional[str]]
    bodies: NotRequired[List[str]]
    """Primary text variations Meta rotates per person (up to 5). With more than one variation of any text, send a single media item named by `hash` or `id` from `POST /ads/facebook_ads/media`: a feed and story pair takes one text of each kind. `body` comes first when both are sent."""
    titles: NotRequired[List[str]]
    """Headline variations (up to 5). `headline` comes first when both are sent."""
    descriptions: NotRequired[List[str]]
    """Description variations (up to 5). `description` comes first when both are sent."""
    link_url: str
    call_to_action: NotRequired[str]
    """Values in `GET /ads/options`."""
    media: List[AdsAdInputMediaItem]
    """One file for all placements, or two: the feed version and the story version of the same creative, each with `placements`. With two, each file is referenced by what the account already has (`hash` or `id`, from `POST /ads/facebook_ads/media`), never by `url`."""
    facebook_ads: AdsAdInputFacebookAds


class AdsAdInputFacebookAds(TypedDict):
    page_id: str
    """Must be a page of the connection's account."""
    instagram_account_id: NotRequired[str]
    url_tags: NotRequired[str]
    tracking_specs: NotRequired[List[Any]]


class AdsAdInputMediaItem(TypedDict):
    """An image by `url` or `hash`; a video by `url` or `id`, with `thumbnail_url`."""

    type: Literal["image", "video"]
    url: NotRequired[str]
    hash: NotRequired[str]
    """Image already uploaded to the account."""
    id: NotRequired[str]
    """Video already uploaded to the account."""
    thumbnail_url: NotRequired[str]
    placements: NotRequired[List[Literal["feed", "story"]]]
    """Only with two files: `feed` (Facebook and Instagram Feed) or `story` (Stories and Reels)."""


class AdsAdLinkedinAds(TypedDict):
    """LinkedIn Ads ads only, in place of `facebook_ads`. An ad here is a LinkedIn creative backed by a dark post."""

    native_status: NotRequired[Optional[str]]
    """LinkedIn's own status, lowercase: `draft` reads as `paused`."""
    review_status: NotRequired[Optional[str]]
    """LinkedIn's review of the ad, lowercase: `pending`, `approved`, `rejected` or `needs_review`. Absent while the ad is a draft. A creative under review cannot be paused (`422 creative_under_review`)."""
    is_serving: NotRequired[bool]
    serving_hold_reasons: NotRequired[List[str]]
    """Why the ad is not serving, lowercase, e.g. `under_review`, `campaign_stopped`."""
    image_urn: NotRequired[Optional[str]]
    """The image of an image ad. Only on a read of one ad."""
    video_urn: NotRequired[Optional[str]]
    """The video of a video ad. Only on a read of one ad."""


class AdsAdPinterestAds(TypedDict):
    """Pinterest Ads ads only, in place of `facebook_ads`."""

    pin_id: NotRequired[Optional[str]]
    """The Pin the ad promotes."""
    secondary_status: NotRequired[Optional[str]]
    """Pinterest's summary status, lowercase."""


class AdsAdset(TypedDict):
    id: NotRequired[str]
    """The object's id on the ad platform (on Meta, the same as in Ads Manager)."""
    uuid: NotRequired[Optional[str]]
    """The Connect id. `null` when the object isn't in the Connect database (only with `source=external`)."""
    customer_uuid: NotRequired[Optional[str]]
    """The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`)."""
    customer_integration_uuid: NotRequired[Optional[str]]
    """The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted."""
    origin: NotRequired[Optional[Literal["created", "imported"]]]
    """`created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect."""
    synced_at: NotRequired[Optional[str]]
    """The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it."""
    deleted_at: NotRequired[Optional[str]]
    """Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`."""
    campaign_id: NotRequired[Optional[str]]
    name: NotRequired[Optional[str]]
    status: NotRequired[Optional[Literal["active", "paused"]]]
    effective_status: NotRequired[Optional[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]]
    """The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`)."""
    issues: NotRequired[Optional[List[AdsIssue]]]
    """Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read."""
    budget: NotRequired[Optional[AdsBudget]]
    schedule: NotRequired[Optional[AdsAdsetSchedule]]
    targeting: NotRequired[Optional[AdsAdsetTargeting]]
    facebook_ads: NotRequired[AdsAdsetFacebookAds]
    created_at: NotRequired[Optional[str]]
    updated_at: NotRequired[Optional[str]]
    google_adwords: NotRequired[AdsAdsetGoogleAdwords]
    """Google Ads objects only, in place of `facebook_ads`. A `demand_gen` ad set is an ad group; a `performance_max` one is an asset group, which carries the creative itself and has no ads."""
    tiktok_ads: NotRequired[AdsAdsetTiktokAds]
    """TikTok Ads ad groups only, in place of `facebook_ads`. Places come back as TikTok location ids, countries included."""
    chatgpt_ads: NotRequired[AdsAdsetChatgptAds]
    """ChatGPT Ads ad groups only, in place of `facebook_ads`. An ad group has no budget, schedule or targeting of its own: they are the campaign's."""
    linkedin_ads: NotRequired[AdsAdsetLinkedinAds]
    """LinkedIn Ads ad sets only, in place of `facebook_ads`. An ad set here is a LinkedIn campaign. Places come back as LinkedIn geo ids."""
    pinterest_ads: NotRequired[AdsAdsetPinterestAds]
    """Pinterest Ads ad groups only, in place of `facebook_ads`. The budget and the schedule are the campaign's, so `budget` is `null`."""


class AdsAdsetChatgptAds(TypedDict):
    """ChatGPT Ads ad groups only, in place of `facebook_ads`. An ad group has no budget, schedule or targeting of its own: they are the campaign's."""

    bid_strategy: NotRequired[Optional[str]]
    """`fixed_bid` or `maximize_clicks`."""
    bid_amount: NotRequired[Optional[float]]
    """The most it pays per billing event (a click, or an impression), in the account's currency. `null` with `maximize_clicks`."""
    billing_event: NotRequired[Optional[str]]
    """`click` or `impression`, from the campaign's objective."""
    context_hints: NotRequired[List[str]]


class AdsAdsetDuplicateRequest(TypedDict):
    name: str
    status: NotRequired[Literal["paused", "active"]]
    """Default `paused`."""
    campaign_id: NotRequired[str]
    """The target campaign, by `id` or `uuid`. Without it, the copy stays in the source's campaign."""
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[AdsAdsetDuplicateRequestSchedule]


class AdsAdsetDuplicateRequestSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsAdsetFacebookAds(TypedDict):
    optimization_goal: NotRequired[Optional[str]]
    billing_event: NotRequired[Optional[str]]
    bid_strategy: NotRequired[Optional[str]]
    bid_amount: NotRequired[Optional[float]]
    daily_min_spend_target: NotRequired[Optional[float]]
    daily_spend_cap: NotRequired[Optional[float]]
    lifetime_min_spend_target: NotRequired[Optional[float]]
    lifetime_spend_cap: NotRequired[Optional[float]]
    placements: NotRequired[Optional[Dict[str, Any]]]
    targeting: NotRequired[Optional[AdsAdsetFacebookAdsTargeting]]


class AdsAdsetFacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]


class AdsAdsetGoogleAdwords(TypedDict):
    """Google Ads objects only, in place of `facebook_ads`. A `demand_gen` ad set is an ad group; a `performance_max` one is an asset group, which carries the creative itself and has no ads."""

    type: NotRequired[Optional[Literal["demand_gen", "performance_max"]]]


class AdsAdsetInput(TypedDict):
    """An ad set. On Meta, `targeting` and `facebook_ads` are required. On Google Ads it is a Demand Gen ad group and takes only `campaign_id`, `name` and `status`. On TikTok Ads it is an ad group of a Traffic, Reach or Video views campaign: `campaign_id`, `name`, `status`, a `budget` unless the campaign has one (CBO), `schedule` (`end` required with a lifetime budget), `targeting` (countries, age in TikTok's groups, genders) and `tiktok_ads`. On LinkedIn Ads it is a LinkedIn campaign: `campaign_id`, `name`, `status`, a daily `budget` (required), `schedule` and `linkedin_ads` (the organization, the…"""

    campaign_id: str
    """The campaign, by its `id` or by the Connect `uuid`."""
    name: str
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[AdsAdsetInputSchedule]
    targeting: NotRequired[AdsAdsetInputTargeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""
    facebook_ads: NotRequired[AdsAdsetInputFacebookAds]
    tiktok_ads: NotRequired[AdsTikTokAdsetInput]
    chatgpt_ads: NotRequired[AdsChatgptAdsetInput]
    linkedin_ads: NotRequired[AdsLinkedInAdsetInput]
    pinterest_ads: NotRequired[AdsPinterestAdsetInput]


class AdsAdsetInputFacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[AdsAdsetInputFacebookAdsPlacements]
    targeting: NotRequired[AdsAdsetInputFacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class AdsAdsetInputFacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class AdsAdsetInputFacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class AdsAdsetInputSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsAdsetInputTargeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class AdsAdsetLinkedinAds(TypedDict):
    """LinkedIn Ads ad sets only, in place of `facebook_ads`. An ad set here is a LinkedIn campaign. Places come back as LinkedIn geo ids."""

    organization_id: NotRequired[Optional[str]]
    """The organization the ads are published as."""
    objective: NotRequired[Optional[str]]
    """In the networks' common vocabulary: `traffic` (Website visit), `reach` (Brand awareness), `engagement` or `video_views`. Any other objective reads back as LinkedIn names it, in lowercase (e.g. `lead_generation`), and takes no ads here."""
    campaign_type: NotRequired[Optional[str]]
    """Lowercase, e.g. `sponsored_updates`. Only `sponsored_updates` takes ads here."""
    ad_format: NotRequired[Optional[str]]
    """The ads the campaign runs: `image` or `video`. LinkedIn fixes it when the campaign is created, so an ad of the other format is refused. Another format reads back as LinkedIn names it, in lowercase; `null` when LinkedIn has not set one yet."""
    native_status: NotRequired[Optional[str]]
    """LinkedIn's own status, lowercase: `draft` reads as `paused`."""
    cost_type: NotRequired[Optional[str]]
    """`cpc`, `cpm`, `cpv`, or LinkedIn's own value, lowercase, for a cost type Connect does not create."""
    optimization_goal: NotRequired[Optional[str]]
    """`manual`, `max_clicks`, `max_impressions`, `max_video_views`, or LinkedIn's own value, lowercase, for a goal Connect does not create."""
    bid_amount: NotRequired[Optional[float]]
    """The manual bid, in the account's currency."""
    location_ids: NotRequired[List[str]]
    excluded_location_ids: NotRequired[List[str]]
    locale: NotRequired[Optional[AdsAdsetLinkedinAdsLocale]]
    political_intent: NotRequired[Optional[str]]
    """`not_political`, `political` or `not_declared`."""
    audience_expansion: NotRequired[bool]
    audience_network: NotRequired[bool]
    serving_statuses: NotRequired[List[str]]


class AdsAdsetLinkedinAdsLocale(TypedDict):
    country: NotRequired[Optional[str]]
    language: NotRequired[Optional[str]]


class AdsAdsetPinterestAds(TypedDict):
    """Pinterest Ads ad groups only, in place of `facebook_ads`. The budget and the schedule are the campaign's, so `budget` is `null`."""

    bid_strategy: NotRequired[Optional[Literal["automatic", "max_bid"]]]
    bid_amount: NotRequired[Optional[float]]
    placement_group: NotRequired[Optional[Literal["all", "search", "browse", "other"]]]
    regions: NotRequired[List[str]]
    locales: NotRequired[List[str]]
    interest_ids: NotRequired[List[str]]
    audience_ids: NotRequired[List[str]]
    excluded_audience_ids: NotRequired[List[str]]
    secondary_status: NotRequired[Optional[str]]
    """Pinterest's summary status, lowercase."""


class AdsAdsetSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsAdsetTargeting(TypedDict):
    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[str]]


class AdsAdsetTiktokAds(TypedDict):
    """TikTok Ads ad groups only, in place of `facebook_ads`. Places come back as TikTok location ids, countries included."""

    optimization_goal: NotRequired[Optional[str]]
    bid_strategy: NotRequired[Optional[Literal["lowest_cost", "cost_cap"]]]
    bid_amount: NotRequired[Optional[float]]
    frequency: NotRequired[Optional[AdsAdsetTiktokAdsFrequency]]
    audience_ids: NotRequired[List[str]]
    excluded_audience_ids: NotRequired[List[str]]
    placements: NotRequired[List[str]]
    location_ids: NotRequired[List[str]]
    secondary_status: NotRequired[Optional[str]]
    """TikTok's detail of the status, lowercase, e.g. `adgroup_status_not_start`."""


class AdsAdsetTiktokAdsFrequency(TypedDict):
    impressions: NotRequired[int]
    days: NotRequired[int]


class AdsAdsetUpdate(TypedDict):
    """Only what is sent changes. A partial targeting is merged with the current one. On ChatGPT Ads an ad group takes `name`, `status` and `chatgpt_ads` (its bid); the budget, schedule and targeting are the campaign's."""

    chatgpt_ads: NotRequired[AdsAdsetUpdateChatgptAds]
    """ChatGPT Ads only. The bid, in the account's currency per billing event."""
    name: NotRequired[str]
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[AdsAdsetUpdateSchedule]
    targeting: NotRequired[AdsAdsetUpdateTargeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""
    facebook_ads: NotRequired[AdsAdsetUpdateFacebookAds]


class AdsAdsetUpdateChatgptAds(TypedDict):
    """ChatGPT Ads only. The bid, in the account's currency per billing event."""

    bid_strategy: NotRequired[Literal["fixed_bid", "maximize_clicks"]]
    bid_amount: NotRequired[float]
    """Not with `maximize_clicks`."""


class AdsAdsetUpdateFacebookAds(TypedDict):
    optimization_goal: NotRequired[str]
    """Required on create. Values in `GET /ads/options`."""
    billing_event: NotRequired[str]
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[AdsAdsetUpdateFacebookAdsPlacements]
    targeting: NotRequired[AdsAdsetUpdateFacebookAdsTargeting]


class AdsAdsetUpdateFacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class AdsAdsetUpdateFacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class AdsAdsetUpdateSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsAdsetUpdateTargeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class AdsAdTiktokAds(TypedDict):
    """TikTok Ads ads only, in place of `facebook_ads`."""

    identity_id: NotRequired[Optional[str]]
    identity_type: NotRequired[Optional[str]]
    """Lowercase: `tt_user`, `bc_auth_tt`, `customized_user`."""
    video_id: NotRequired[Optional[str]]
    cover_image_id: NotRequired[Optional[str]]
    secondary_status: NotRequired[Optional[str]]
    """TikTok's review and delivery detail, lowercase, e.g. `ad_status_audit`, `ad_status_audit_deny`."""


class AdsAdUpdate(TypedDict):
    """Only what is sent changes. Changing a text swaps the creative and sends the ad back to review. `headline` and `description` accept `null` to clear."""

    name: NotRequired[str]
    status: NotRequired[Literal["active", "paused"]]
    headline: NotRequired[Optional[str]]
    body: NotRequired[str]
    description: NotRequired[Optional[str]]
    link_url: NotRequired[str]
    call_to_action: NotRequired[str]


class AdsBoostAdInput(TypedDict):
    """The creative comes from the post. Texts and media aren't part of a boost."""

    post_id: str
    """The post to boost, from `GET /ads/facebook_ads/posts`."""
    link_url: NotRequired[str]
    call_to_action: NotRequired[str]
    facebook_ads: AdsBoostAdInputFacebookAds


class AdsBoostAdInputFacebookAds(TypedDict):
    instagram_account_id: str
    """The account that owns the post. Post ownership is proven through it."""
    page_id: NotRequired[str]
    url_tags: NotRequired[str]
    tracking_specs: NotRequired[List[Any]]


class AdsBoostRequest(TypedDict):
    name: str
    """The ad's name, and that of the created levels that don't have one."""
    status: NotRequired[Literal["active", "paused"]]
    """The tree's final state. Everything is created paused and activated in the last step."""
    campaign: NotRequired[Union[AdsBoostRequestCampaignVariant1, AdsBoostRequestCampaignVariant2]]
    """`{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent."""
    adset: Union[AdsBoostRequestAdsetVariant1, AdsBoostRequestAdsetVariant2]
    """`{"id": …}` uses an existing ad set; without `id`, describes the one to be created."""
    ad: AdsBoostAdInput


class AdsBoostRequestAdsetVariant1(TypedDict):
    id: str


class AdsBoostRequestAdsetVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[AdsBoostRequestAdsetVariant2Schedule]
    targeting: NotRequired[AdsBoostRequestAdsetVariant2Targeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""
    facebook_ads: NotRequired[AdsBoostRequestAdsetVariant2FacebookAds]


class AdsBoostRequestAdsetVariant2FacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[AdsBoostRequestAdsetVariant2FacebookAdsPlacements]
    targeting: NotRequired[AdsBoostRequestAdsetVariant2FacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class AdsBoostRequestAdsetVariant2FacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class AdsBoostRequestAdsetVariant2FacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class AdsBoostRequestAdsetVariant2Schedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsBoostRequestAdsetVariant2Targeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class AdsBoostRequestCampaignVariant1(TypedDict):
    id: str


class AdsBoostRequestCampaignVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[AdsBoostRequestCampaignVariant2FacebookAds]


class AdsBoostRequestCampaignVariant2FacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class AdsBudget(TypedDict):
    """Budget in the **ad account's currency**, never in cents: `50` is fifty reais in a BRL account."""

    amount: NotRequired[float]
    type: NotRequired[Literal["daily", "lifetime"]]
    level: NotRequired[Literal["campaign", "adset"]]
    """Where the budget lives. Read-only."""
    currency: NotRequired[Optional[str]]


class AdsBudgetInput(TypedDict):
    """Budget in the **ad account's currency**, never in cents. The level is where it sits: on the campaign it's CBO, on the ad set it's ABO. In `facebook_ads` it can sit on either one, never on both."""

    amount: float
    type: NotRequired[Literal["daily", "lifetime"]]
    """`lifetime` requires `schedule.end` on the ad set."""


class AdsCampaign(TypedDict):
    id: NotRequired[str]
    """The object's id on the ad platform (on Meta, the same as in Ads Manager)."""
    uuid: NotRequired[Optional[str]]
    """The Connect id. `null` when the object isn't in the Connect database (only with `source=external`)."""
    customer_uuid: NotRequired[Optional[str]]
    """The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`)."""
    customer_integration_uuid: NotRequired[Optional[str]]
    """The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted."""
    origin: NotRequired[Optional[Literal["created", "imported"]]]
    """`created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect."""
    synced_at: NotRequired[Optional[str]]
    """The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it."""
    deleted_at: NotRequired[Optional[str]]
    """Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`."""
    name: NotRequired[Optional[str]]
    status: NotRequired[Optional[Literal["active", "paused"]]]
    effective_status: NotRequired[Optional[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]]
    """The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`)."""
    issues: NotRequired[Optional[List[AdsIssue]]]
    """Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read."""
    budget: NotRequired[Optional[AdsBudget]]
    adsets_count: NotRequired[Optional[int]]
    facebook_ads: NotRequired[AdsCampaignFacebookAds]
    created_at: NotRequired[Optional[str]]
    updated_at: NotRequired[Optional[str]]
    google_adwords: NotRequired[AdsCampaignGoogleAdwords]
    """Google Ads objects only, in place of `facebook_ads`."""
    tiktok_ads: NotRequired[AdsCampaignTiktokAds]
    """TikTok Ads objects only, in place of `facebook_ads`."""
    chatgpt_ads: NotRequired[AdsCampaignChatgptAds]
    """ChatGPT Ads campaigns only, in place of `facebook_ads`. The budget is always the campaign's, so `budget` is never `null`."""
    linkedin_ads: NotRequired[AdsCampaignLinkedinAds]
    """LinkedIn Ads objects only, in place of `facebook_ads`. A campaign here is a LinkedIn campaign group: it has no budget of its own (`budget` is always `null`), and `paused` also covers a draft, an archived and a completed group."""
    pinterest_ads: NotRequired[AdsCampaignPinterestAds]
    """Pinterest Ads objects only, in place of `facebook_ads`."""


class AdsCampaignChatgptAds(TypedDict):
    """ChatGPT Ads campaigns only, in place of `facebook_ads`. The budget is always the campaign's, so `budget` is never `null`."""

    objective: NotRequired[Optional[str]]
    """Lowercase: `traffic`, `reach`, or `conversions` for a campaign created outside Connect."""
    schedule: NotRequired[AdsCampaignChatgptAdsSchedule]
    location_ids: NotRequired[List[str]]
    """Every place the campaign runs in, by id. A country sent in `countries` is stored by ChatGPT Ads as its location id and comes back here (`BR` is `1000030`). Empty when the campaign runs everywhere."""
    platforms: NotRequired[List[str]]
    """Empty when the campaign has no platform restriction."""


class AdsCampaignChatgptAdsSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsCampaignDuplicateRequest(TypedDict):
    name: str
    status: NotRequired[Literal["paused", "active"]]
    """Default `paused`."""
    budget: NotRequired[Optional[AdsBudgetInput]]


class AdsCampaignFacebookAds(TypedDict):
    objective: NotRequired[Optional[str]]
    spend_cap: NotRequired[Optional[float]]
    bid_strategy: NotRequired[Optional[str]]


class AdsCampaignGoogleAdwords(TypedDict):
    """Google Ads objects only, in place of `facebook_ads`."""

    type: NotRequired[Optional[Literal["demand_gen", "performance_max"]]]


class AdsCampaignInput(TypedDict):
    """A campaign. `facebook_ads` is required on Meta, `google_adwords` and a daily `budget` on Google Ads. On TikTok Ads, `tiktok_ads`, and a `budget` only for CBO. On ChatGPT Ads, `chatgpt_ads` and a `budget` (daily or lifetime, in the account's currency), always the campaign's. ChatGPT Ads sets the minimum by currency (25 a day in BRL) and says it only when the campaign is written: below it, the create or edit answers `422 budget_below_minimum`, and `POST /ads/validate` does not catch it. On LinkedIn Ads, only `name` and `status`: it is a campaign group, and the budget is the ad set's."""

    name: str
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[AdsCampaignInputFacebookAds]
    google_adwords: NotRequired[AdsGoogleCampaignInput]
    tiktok_ads: NotRequired[AdsTikTokCampaignInput]
    chatgpt_ads: NotRequired[AdsChatgptCampaignInput]
    pinterest_ads: NotRequired[AdsPinterestCampaignInput]


class AdsCampaignInputFacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class AdsCampaignLinkedinAds(TypedDict):
    """LinkedIn Ads objects only, in place of `facebook_ads`. A campaign here is a LinkedIn campaign group: it has no budget of its own (`budget` is always `null`), and `paused` also covers a draft, an archived and a completed group."""

    spend_cap: NotRequired[Optional[float]]
    """A total budget given to the group outside Connect: a cap on what its ad sets spend, in the account's currency. The ad sets keep their own daily budgets, so `budget` is `null`."""
    native_status: NotRequired[Optional[str]]
    """LinkedIn's own status, lowercase: `draft`, `active`, `paused`, `archived`, `completed`, `canceled`, `pending_deletion` or `removed`."""
    schedule_start: NotRequired[Optional[str]]
    schedule_end: NotRequired[Optional[str]]
    serving_statuses: NotRequired[List[str]]
    """Why the group is or is not serving, lowercase, e.g. `billing_hold`."""


class AdsCampaignPinterestAds(TypedDict):
    """Pinterest Ads objects only, in place of `facebook_ads`."""

    objective: NotRequired[Optional[str]]
    """Pinterest's objective, lowercase: `traffic`, `reach` or `video_views`. A campaign of another objective answers it lowercase, as Pinterest names it (e.g. `web_conversion`, or `video_view` for one made before Pinterest retired it)."""
    campaign_budget_optimization: NotRequired[bool]
    """Whether the campaign shares its budget among its ad groups (CBO). Always `true` on what Connect creates."""
    spend_cap: NotRequired[Optional[float]]
    """A budget set on Pinterest without CBO: a cap on the campaign's spending, in the account's currency. The ad groups keep their own budgets, so `budget` is `null`."""
    schedule: NotRequired[AdsCampaignPinterestAdsSchedule]
    """Where the schedule lives: the campaign's, since an ad group of a CBO campaign takes none."""
    secondary_status: NotRequired[Optional[str]]
    """Pinterest's summary status, lowercase, e.g. `running`, `not_started`, `completed`."""


class AdsCampaignPinterestAdsSchedule(TypedDict):
    """Where the schedule lives: the campaign's, since an ad group of a CBO campaign takes none."""

    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsCampaignTiktokAds(TypedDict):
    """TikTok Ads objects only, in place of `facebook_ads`."""

    objective: NotRequired[Optional[str]]
    """TikTok's objective, lowercase: `traffic`, `reach`, `video_views`…"""
    spend_cap: NotRequired[Optional[float]]
    """A budget set on TikTok without CBO: a cap on the campaign's spending, in the account's currency. The ad groups keep their own budgets, so `budget` is `null`."""
    secondary_status: NotRequired[Optional[str]]
    """TikTok's detail of the status, lowercase, e.g. `campaign_status_disable`."""


class AdsCampaignUpdate(TypedDict):
    """Only what is sent changes. At least one field."""

    name: NotRequired[str]
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[AdsCampaignUpdateFacebookAds]


class AdsCampaignUpdateFacebookAds(TypedDict):
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class AdsChatgptAccount(TypedDict):
    """A ChatGPT Ads ad account."""

    id: NotRequired[Optional[str]]
    name: NotRequired[Optional[str]]
    currency: NotRequired[Optional[str]]
    """The currency of every amount in this account (budgets and bids)."""
    timezone: NotRequired[Optional[str]]
    status: NotRequired[Optional[str]]
    """Lowercase: `active` or `paused`."""
    review: NotRequired[Optional[AdsChatgptAccountReview]]
    """The review of the account's brand."""


class AdsChatgptAccountReview(TypedDict):
    """The review of the account's brand."""

    status: NotRequired[Optional[Literal["in_review", "rejected", "approved"]]]
    reason: NotRequired[Optional[str]]
    """Why, when ChatGPT Ads says, e.g. `missing_favicon`."""


class AdsChatgptAdInput(TypedDict):
    """The ad on a ChatGPT Ads connection: a chat card with one image. It is reviewed before it can deliver (`chatgpt_ads.review_status`)."""

    format: Literal["image"]
    headline: str
    body: str
    link_url: str
    """Landing page. It has to be reachable: ChatGPT Ads crawls it."""
    chatgpt_ads: AdsChatgptAdInputChatgptAds


class AdsChatgptAdInputChatgptAds(TypedDict):
    file_id: str
    """`file_id` of an image from `POST /ads/chatgpt_ads/media`."""


class AdsChatgptAdsetInput(TypedDict):
    """ChatGPT Ads ad groups only: the bid and the context hints. Optional: a Traffic campaign with a daily budget maximizes clicks by default."""

    bid_strategy: NotRequired[Literal["fixed_bid", "maximize_clicks"]]
    """`fixed_bid` takes `bid_amount`. `maximize_clicks` lets ChatGPT Ads adjust the bid, and needs a Traffic campaign with a daily budget. Without it: `fixed_bid` when there is a `bid_amount`, otherwise `maximize_clicks`."""
    bid_amount: NotRequired[float]
    """In the account's currency per billing event: per click on Traffic, **per impression** on Reach (a CPM of 60 is 0.06). Required on Reach and with `fixed_bid`."""
    context_hints: NotRequired[List[str]]
    """Free-form keywords or descriptions of when the ad is useful, which guide when it shows."""


class AdsChatgptCampaignInput(TypedDict):
    """A new ChatGPT Ads campaign. The budget (in `budget`), the schedule and the places are the campaign's, and every ad group under it shares them. Without a place, it runs everywhere ChatGPT Ads does. Created paused."""

    objective: Literal["traffic", "reach"]
    """`traffic` (optimizes for clicks, billed per click) or `reach` (billed per impression, with a fixed bid). It does not change afterwards."""
    schedule: NotRequired[AdsChatgptCampaignInputSchedule]
    countries: NotRequired[List[str]]
    """Countries by ISO code, a shortcut on create: ChatGPT Ads stores each one as its location id, and reads answer it in `location_ids`, never here. To know the id beforehand, `GET /ads/targeting/search?type=geo` answers it with `type` and `country_code`."""
    location_ids: NotRequired[List[str]]
    """Regions and markets by id, from `GET /ads/targeting/search?type=geo`. Summed with `countries`."""
    platforms: NotRequired[List[Literal["ios_app", "android_app", "web", "desktop_web", "ios_web", "android_web"]]]
    """Where in ChatGPT the ads show. Without it, everywhere."""


class AdsChatgptCampaignInputSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]
    """In the future, after `start`."""


class AdsChatgptMediaResponse(TypedDict):
    data: AdsChatgptMediaResponseData


class AdsChatgptMediaResponseData(TypedDict):
    type: Literal["image"]
    status: Literal["ready"]
    file_id: str
    """What `ad.chatgpt_ads.file_id` names the image by."""


class AdsDeleted(TypedDict):
    data: AdsDeletedData


class AdsDeletedData(TypedDict):
    id: NotRequired[str]
    deleted: NotRequired[bool]


class AdsDuplicateRequest(TypedDict):
    name: NotRequired[str]
    """Without a name, the integration assigns one. The copy is always created paused."""


class AdsError(TypedDict):
    """The ads module's single error envelope. Branch on `error_code`, never on the message."""

    message: str
    error_code: str
    """`validation_error`, `forbidden`, `idempotency_key_required`, `idempotency_key_invalid`, `idempotency_key_reused`, `operation_in_progress`, `budget_level_mismatch`, `boosted_creative_not_replaceable`, `asset_feed_creative_not_replaceable`, `ads_connection_expired`, `integration_revoked`, `ads_unsupported_integration`, `ads_object_not_found`, `ads_video_not_ready`, `ads_video_upload_timeout`, `ads_…"""
    errors: NotRequired[Dict[str, List[str]]]
    """Only in `validation_error`: field → messages."""
    supported_values: NotRequired[Dict[str, List[str]]]
    """Only in `validation_error`, when a refused field is an enum: what was accepted."""
    integration_error: NotRequired[Optional[AdsErrorIntegrationError]]
    """The integration's raw error, when the refusal came from it."""
    integration_status: NotRequired[str]
    """In `ads_connection_expired`: the connection's new status. In `integration_revoked`: `revoked`."""
    created: NotRequired[List[AdsErrorCreatedItem]]
    """What the operation created and **couldn't** undo, for you to remove. Everything is created paused, so it doesn't spend."""
    video_id: NotRequired[str]
    """In `ads_video_not_ready`: the already uploaded video. Repeat the call with the same `Idempotency-Key`: the video is reused."""
    budget_level: NotRequired[Literal["campaign", "adset"]]
    """In `budget_level_mismatch`: where this campaign's budget lives."""
    ad_format: NotRequired[str]
    """In `ad_format_mismatch`: the format of the ads the existing ad set runs."""
    retry_after: NotRequired[int]
    """In `operation_in_progress`: seconds until you can retry."""


class AdsErrorCreatedItem(TypedDict):
    level: NotRequired[Literal["campaign", "adset", "ad"]]
    id: NotRequired[str]


class AdsErrorIntegrationError(TypedDict):
    """The integration's raw error, when the refusal came from it."""

    integration: NotRequired[str]
    code: NotRequired[Optional[Union[int, str]]]
    """The integration's own error code: a number on Meta, Google Ads and TikTok Ads, a word (`invalid_request`) on ChatGPT Ads."""
    subcode: NotRequired[Optional[int]]
    user_message: NotRequired[Optional[str]]


class AdsGoogleAdInput(TypedDict):
    """The ad on a Google Ads connection. Under Performance Max the assets go into a new asset group or into the existing one the ad set names; under Demand Gen they make a new ad in the ad group named or created. Google's per-type limits apply (PMax: 3–15 titles of 30 characters, 1–5 long headlines, 2–5 descriptions; Demand Gen: 1–5 titles of 40, 1–5 descriptions, `business_name` and a logo)."""

    format: Literal["image", "video"]
    titles: List[str]
    """Headlines."""
    descriptions: List[str]
    link_url: str
    """Final URL."""
    google_adwords: NotRequired[AdsGoogleAdInputGoogleAdwords]


class AdsGoogleAdInputGoogleAdwords(TypedDict):
    long_headlines: NotRequired[List[str]]
    business_name: NotRequired[str]
    images: NotRequired[List[AdsGoogleAdInputGoogleAdwordsImagesItem]]
    video_asset_ids: NotRequired[List[str]]
    """`asset_id` of ready videos."""
    logo_asset_ids: NotRequired[List[str]]


class AdsGoogleAdInputGoogleAdwordsImagesItem(TypedDict):
    field: Literal["marketing", "square", "portrait", "logo", "landscape_logo"]
    asset_id: str
    """From `POST /ads/google_adwords/media`."""


class AdsGoogleCampaignInput(TypedDict):
    """A new Google Ads campaign. Its budget is the campaign's `budget`, daily only, and required."""

    type: Literal["demand_gen", "performance_max"]
    bidding: NotRequired[AdsGoogleCampaignInputBidding]
    """How the campaign bids. Without it, `maximize_conversions`."""


class AdsGoogleCampaignInputBidding(TypedDict):
    """How the campaign bids. Without it, `maximize_conversions`."""

    strategy: NotRequired[Literal["maximize_conversions", "maximize_conversion_value"]]
    target_cpa: NotRequired[float]
    """With `maximize_conversions`: the cost per conversion to aim at, in the account's currency."""
    target_roas: NotRequired[float]
    """With `maximize_conversion_value`: the return on ad spend to aim at (4 = 400%)."""


class AdsIdentity(TypedDict):
    """A TikTok account an ad can run as."""

    id: NotRequired[str]
    type: NotRequired[Optional[str]]
    """Lowercase: `tt_user`, `bc_auth_tt` (a TikTok account authorized through Business Center) or `customized_user`."""
    name: NotRequired[Optional[str]]
    image_url: NotRequired[Optional[str]]


class AdsIssue(TypedDict):
    code: Optional[str]
    """The problem code on the platform. `ad_review` when it comes from the ad review."""
    message: Optional[str]


class AdsLinkedInAdInput(TypedDict):
    """The ad on a LinkedIn Ads connection: one image or one video in a dark post of the campaign's organization. The organization comes from the ad set, and the format has to be the ad set's (`adset.linkedin_ads.ad_format`)."""

    format: Literal["image", "video"]
    body: str
    """The text above the image or video."""
    link_url: NotRequired[str]
    """Landing page. Required in a `traffic` ad set; optional in the others."""
    call_to_action: NotRequired[Literal["learn_more", "sign_up", "download", "register", "request_demo", "apply", "subscribe", "shop_now", "buy_now", "see_more", "join", "attend", "get_quote"]]
    """The button. Required with `link_url`, and refused without it."""
    linkedin_ads: AdsLinkedInAdInputLinkedinAds


class AdsLinkedInAdInputLinkedinAds(TypedDict):
    image_urn: NotRequired[str]
    """Required with `format: image`, refused otherwise. `image_urn` of an image from `POST /ads/linkedin_ads/media`, or from `GET /ads/linkedin_ads/library`. LinkedIn only takes an image the ad set's organization owns."""
    video_urn: NotRequired[str]
    """Required with `format: video`, refused otherwise. `video_urn` of a video from `POST /ads/linkedin_ads/media`, or from `GET /ads/linkedin_ads/library`, once `GET /ads/linkedin_ads/videos/{id}` says `ready` (else `409 ads_video_not_ready`). LinkedIn only takes a video the ad set's organization owns."""
    alt_text: NotRequired[str]
    """Image ads only."""


class AdsLinkedInAdsetInput(TypedDict):
    """LinkedIn Ads ad sets only (a LinkedIn campaign of sponsored content): the objective, the format of its ads, the organization, the places, the language, the political declaration, the cost type and the bid. Values in `GET /ads/options`."""

    objective: NotRequired[Literal["traffic", "reach", "engagement", "video_views"]]
    """`traffic` is LinkedIn's Website visit, `reach` its Brand awareness, `engagement` its Engagement and `video_views` its Video views."""
    ad_format: NotRequired[Literal["image", "video"]]
    """The ads the campaign runs. LinkedIn fixes it when the campaign is created. `video_views` takes `video` only; the others take either, `image` by default. Inside `POST /ads` it is the format of `ad`, and a different one is refused."""
    organization_id: str
    """The organization the ads are published as, from `GET /ads/linkedin_ads/organizations`. LinkedIn only takes one the connected member administers or posts sponsored content for."""
    location_ids: List[str]
    """Where the ads run, by LinkedIn geo id, from `GET /ads/targeting/search?type=geo`."""
    excluded_location_ids: NotRequired[List[str]]
    """Places to leave out, by geo id."""
    locale: AdsLinkedInAdsetInputLocale
    """The locale of the campaign. LinkedIn only takes the combinations it supports."""
    interface_locales: NotRequired[List[str]]
    """The interface languages of the members reached, like `pt_BR`. Without it, the one of `locale`."""
    cost_type: NotRequired[Literal["cpc", "cpm", "cpv"]]
    """How LinkedIn charges, by objective and goal (default first): `traffic` and `engagement`: `max_clicks` takes `cpm`, `manual` takes `cpc` or `cpm`; `reach`: `max_impressions` and `manual` take `cpm`; `video_views`: `max_video_views` takes `cpv`, `manual` takes `cpv` or `cpm`. Anything else is refused (`422`)."""
    optimization_goal: NotRequired[Literal["manual", "max_clicks", "max_impressions", "max_video_views"]]
    """By objective (default first): `traffic` and `engagement`: `max_clicks` or `manual`; `reach`: `max_impressions` or `manual`; `video_views`: `max_video_views` or `manual`. `manual` bids `bid_amount` per event; the others let LinkedIn bid for the goal."""
    bid_amount: NotRequired[float]
    """Required with `manual`, and refused otherwise, in the account's currency."""
    political_intent: Literal["not_political", "political", "not_declared"]
    """The political declaration LinkedIn requires. It is the merchant's to make: Connect never fills it in."""
    audience_expansion: NotRequired[bool]
    audience_network: NotRequired[bool]
    """Delivery on LinkedIn's Audience Network."""


class AdsLinkedInAdsetInputLocale(TypedDict):
    """The locale of the campaign. LinkedIn only takes the combinations it supports."""

    country: str
    """ISO 3166 country, e.g. `BR`."""
    language: str
    """ISO 639 language, e.g. `pt`."""


class AdsOptions(TypedDict):
    data: AdsOptionsData


class AdsOptionsData(TypedDict):
    integration_slug: NotRequired[Literal["facebook_ads", "google_adwords", "tiktok_ads", "chatgpt_ads", "linkedin_ads", "pinterest_ads"]]
    budget: NotRequired[Dict[str, Any]]
    """Which levels the budget can sit on, and of which types."""
    common: NotRequired[Dict[str, Any]]
    """The values of the fields every ads integration has."""
    facebook_ads: NotRequired[Dict[str, Any]]
    """This integration's block, level by level: the accepted fields and the values for each."""
    google_adwords: NotRequired[AdsOptionsDataGoogleAdwords]
    """Google Ads' block: the campaign types an ad goes into and the fields of its `ad.google_adwords`."""
    tiktok_ads: NotRequired[AdsOptionsDataTiktokAds]
    """TikTok Ads' block: the objectives a campaign takes, the optimization goals of each, the bid strategies, the age edges and genders of `targeting`, the identity types and the fields of `ad.tiktok_ads`."""
    chatgpt_ads: NotRequired[AdsOptionsDataChatgptAds]
    """ChatGPT Ads' block: the objectives a campaign takes, the bid strategies of an ad group, the platforms a campaign can be limited to and the fields of `ad.chatgpt_ads`."""
    linkedin_ads: NotRequired[AdsOptionsDataLinkedinAds]
    """LinkedIn Ads' block: the objectives an ad set takes, the ad formats, optimization goals and cost types of each, the political intents and the fields of `adset.linkedin_ads` and `ad.linkedin_ads`."""
    pinterest_ads: NotRequired[AdsOptionsDataPinterestAds]
    """Pinterest Ads' block: the objectives a campaign takes, the bid strategies (and which each objective takes), the formats each objective promotes, the placement groups, the age edges and genders of `targeting` and the fields of `ad.pinterest_ads`."""


class AdsOptionsDataChatgptAds(TypedDict):
    """ChatGPT Ads' block: the objectives a campaign takes, the bid strategies of an ad group, the platforms a campaign can be limited to and the fields of `ad.chatgpt_ads`."""

    objectives: NotRequired[List[str]]
    bid_strategies: NotRequired[List[str]]
    platforms: NotRequired[List[str]]
    ad: NotRequired[AdsOptionsDataChatgptAdsAd]


class AdsOptionsDataChatgptAdsAd(TypedDict):
    fields: NotRequired[List[str]]
    """The keys `ad.chatgpt_ads` takes."""


class AdsOptionsDataGoogleAdwords(TypedDict):
    """Google Ads' block: the campaign types an ad goes into and the fields of its `ad.google_adwords`."""

    campaign_types: NotRequired[List[Literal["demand_gen", "performance_max"]]]
    ad: NotRequired[AdsOptionsDataGoogleAdwordsAd]


class AdsOptionsDataGoogleAdwordsAd(TypedDict):
    fields: NotRequired[List[str]]
    """The keys `ad.google_adwords` takes."""
    image_fields: NotRequired[List[Literal["marketing", "square", "portrait", "logo", "landscape_logo"]]]
    """Where an image goes, in `ad.google_adwords.images[].field`."""


class AdsOptionsDataLinkedinAds(TypedDict):
    """LinkedIn Ads' block: the objectives an ad set takes, the ad formats, optimization goals and cost types of each, the political intents and the fields of `adset.linkedin_ads` and `ad.linkedin_ads`."""

    objectives: NotRequired[List[str]]
    ad_formats: NotRequired[Dict[str, List[str]]]
    """The ad formats each objective takes, its default first."""
    optimization_goals: NotRequired[Dict[str, List[str]]]
    """The goals each objective takes, its default first."""
    cost_types: NotRequired[Dict[str, Dict[str, List[str]]]]
    """By objective and goal, the cost types LinkedIn charges it with, the default first."""
    political_intents: NotRequired[List[str]]
    adset: NotRequired[AdsOptionsDataLinkedinAdsAdset]
    ad: NotRequired[AdsOptionsDataLinkedinAdsAd]


class AdsOptionsDataLinkedinAdsAd(TypedDict):
    fields: NotRequired[List[str]]
    """The keys `ad.linkedin_ads` takes."""


class AdsOptionsDataLinkedinAdsAdset(TypedDict):
    fields: NotRequired[List[str]]
    """The keys `adset.linkedin_ads` takes."""


class AdsOptionsDataPinterestAds(TypedDict):
    """Pinterest Ads' block: the objectives a campaign takes, the bid strategies (and which each objective takes), the formats each objective promotes, the placement groups, the age edges and genders of `targeting` and the fields of `ad.pinterest_ads`."""

    objectives: NotRequired[List[str]]
    bid_strategies: NotRequired[List[str]]
    bid_strategies_by_objective: NotRequired[Dict[str, List[str]]]
    """The bid strategies each objective takes: `video_views` bids automatically only."""
    formats_by_objective: NotRequired[Dict[str, List[str]]]
    """The `ad.format` each objective promotes: `video_views` takes video only."""
    placement_groups: NotRequired[List[str]]
    age_min: NotRequired[int]
    age_max: NotRequired[int]
    genders: NotRequired[List[str]]
    ad: NotRequired[AdsOptionsDataPinterestAdsAd]


class AdsOptionsDataPinterestAdsAd(TypedDict):
    fields: NotRequired[List[str]]
    """The keys `ad.pinterest_ads` takes."""


class AdsOptionsDataTiktokAds(TypedDict):
    """TikTok Ads' block: the objectives a campaign takes, the optimization goals of each, the bid strategies, the age edges and genders of `targeting`, the identity types and the fields of `ad.tiktok_ads`."""

    objectives: NotRequired[List[str]]
    optimization_goals: NotRequired[Dict[str, List[str]]]
    """The goals each objective takes, its default first."""
    bid_strategies: NotRequired[List[str]]
    age_min: NotRequired[List[int]]
    age_max: NotRequired[List[int]]
    genders: NotRequired[List[str]]
    identity_types: NotRequired[List[str]]
    ad: NotRequired[AdsOptionsDataTiktokAdsAd]


class AdsOptionsDataTiktokAdsAd(TypedDict):
    fields: NotRequired[List[str]]
    """The keys `ad.tiktok_ads` takes."""


class AdsOrganization(TypedDict):
    """A LinkedIn organization (company page) an ad can be published as."""

    id: NotRequired[str]
    """What `adset.linkedin_ads.organization_id` names it by."""
    urn: NotRequired[Optional[str]]
    name: NotRequired[Optional[str]]
    logo_url: NotRequired[Optional[str]]


class AdsPageLinks(TypedDict):
    first: NotRequired[Optional[str]]
    last: NotRequired[Optional[str]]
    prev: NotRequired[Optional[str]]
    next: NotRequired[Optional[str]]


class AdsPageMetaLinksItem(TypedDict):
    url: NotRequired[Optional[str]]
    label: NotRequired[str]
    active: NotRequired[bool]


class AdsPinterestAdInput(TypedDict):
    """The ad on a Pinterest Ads connection: a standard image or video Pin of the account, promoted. The text of the ad is the Pin's own title and description, so there is no `body`. The Pin is one of the account (`pin_id`, from the library or an image delivered by `POST /ads/pinterest_ads/media`) or a video delivered there (`video_id`), which the ad turns into an ad-only video Pin with the cover named here, before creating the ad."""

    format: Literal["image", "video"]
    """The Pin's media: `image` or `video`."""
    link_url: str
    """Destination of the ad."""
    call_to_action: NotRequired[Literal["learn_more", "shop_now", "sign_up", "subscribe", "download", "book_now", "contact_us", "get_quote", "apply_now", "order_now", "buy_now", "get_offer", "visit_site", "request_demo", "register_now", "watch_now", "read_more"]]
    pinterest_ads: AdsPinterestAdInputPinterestAds
    """One of `pin_id` or `video_id`. With `video_id`, one cover: `cover_image_url` or `cover_frame_time`; `title` and `description` go on the new Pin and are refused with `pin_id`."""


class AdsPinterestAdInputPinterestAds(TypedDict):
    """One of `pin_id` or `video_id`. With `video_id`, one cover: `cover_image_url` or `cover_frame_time`; `title` and `description` go on the new Pin and are refused with `pin_id`."""

    pin_id: NotRequired[str]
    """An image or video Pin of the account's owner, from `POST /ads/pinterest_ads/media` (image) or `GET /ads/pinterest_ads/library`."""
    video_id: NotRequired[str]
    """`format: video` only: a video from `POST /ads/pinterest_ads/media`, once `GET /ads/pinterest_ads/videos/{id}` says `ready`. Only a video this account delivered: any other id answers `404 ads_object_not_found`, on the create and on the validation."""
    cover_image_url: NotRequired[str]
    """The cover of the new video Pin: a public JPEG or PNG address."""
    cover_frame_time: NotRequired[int]
    """The cover of the new video Pin: the frame at these seconds into the video (past the end, the last frame)."""
    title: NotRequired[str]
    """The new video Pin's title, shown with the ad."""
    description: NotRequired[str]
    """The new video Pin's description."""


class AdsPinterestAdsetInput(TypedDict):
    """Pinterest Ads ad groups only: the audience, the placement and the bid. The place is `targeting.countries` or `pinterest_ads.regions`, at least one. The budget and the schedule are the campaign's. Values in `GET /ads/options`."""

    regions: NotRequired[List[str]]
    """Regions by Pinterest code (`US-CA`), from `GET /ads/targeting/search?type=geo`. Summed with `targeting.countries`."""
    locales: NotRequired[List[str]]
    """Languages by two-letter code, from `GET /ads/targeting/search?type=language`."""
    interest_ids: NotRequired[List[str]]
    """Interests, from `GET /ads/targeting/search?type=interest`."""
    audience_ids: NotRequired[List[str]]
    """Audiences of the account to reach, from `GET /ads/audiences`. One that is not the account's answers `404 ads_object_not_found`."""
    excluded_audience_ids: NotRequired[List[str]]
    """Audiences to leave out, from `GET /ads/audiences`."""
    bid_strategy: NotRequired[Literal["automatic", "max_bid"]]
    """`automatic` (default) or `max_bid`, which needs `bid_amount`. `video_views` campaigns take `automatic` only, and no `bid_amount`: anything else answers `422`."""
    bid_amount: NotRequired[float]
    """The maximum bid in the account's currency: for a click on `traffic`, for a thousand impressions on `reach`."""
    placement_group: NotRequired[Literal["all", "search", "browse", "other"]]


class AdsPinterestCampaignInput(TypedDict):
    """A new Pinterest Ads campaign. It always carries the budget and the schedule its ad groups share (CBO), so the ad groups take none: an ad group that brings a `budget` or `schedule` answers `409 budget_level_mismatch`. The budget is `budget` on the level above; a lifetime budget needs `schedule.end`."""

    objective: Literal["traffic", "reach", "video_views"]
    """`traffic` (clicks to a site): Pinterest's CONSIDERATION objective. `reach` (impressions): AWARENESS. `video_views` (completed views of a video): VIDEO_COMPLETION, which Pinterest offers in place of VIDEO_VIEW, retired on 2025-05-27; it promotes video Pins only and bids automatically only. All three share the budget among the ad groups (CBO). It does not change afterwards."""
    schedule: NotRequired[AdsPinterestCampaignInputSchedule]
    """When the campaign runs. Without `start`, now; without `end`, no end (not allowed with a lifetime budget)."""


class AdsPinterestCampaignInputSchedule(TypedDict):
    """When the campaign runs. Without `start`, now; without `end`, no end (not allowed with a lifetime budget)."""

    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsTikTokAdInput(TypedDict):
    """The ad on a TikTok Ads connection: one video with its cover image, running as one of the account's identities. TikTok has no image ads on its own placement."""

    format: Literal["video"]
    body: str
    """The ad text."""
    link_url: str
    """Landing page."""
    call_to_action: Literal["learn_more", "shop_now", "sign_up", "subscribe", "download", "book_now", "contact_us", "get_quote", "apply_now", "order_now", "call_now", "watch_more", "send_message"]
    tiktok_ads: AdsTikTokAdInputTiktokAds


class AdsTikTokAdInputTiktokAds(TypedDict):
    identity_id: str
    """From `GET /ads/tiktok_ads/identities`."""
    identity_type: Literal["tt_user", "bc_auth_tt", "customized_user"]
    """The `type` the identity is listed with."""
    video_id: str
    """From `POST /ads/tiktok_ads/media`, once `GET /ads/tiktok_ads/videos/{id}` says `ready`."""
    cover_image_id: str
    """`image_id` of an image from `POST /ads/tiktok_ads/media`, in the aspect ratio of the video."""


class AdsTikTokAdsetInput(TypedDict):
    """TikTok Ads ad groups only: places, audiences, optimization and bid. Values in `GET /ads/options`."""

    location_ids: NotRequired[List[str]]
    """States, provinces or countries by TikTok location id, from `GET /ads/targeting/search?type=geo`. Summed with `targeting.countries`; at least one of the two is required. TikTok refuses a place inside another one sent too, like a state and its country."""
    audience_ids: NotRequired[List[str]]
    """Custom audiences to reach, from `GET /ads/audiences`."""
    excluded_audience_ids: NotRequired[List[str]]
    """Custom audiences to leave out, from `GET /ads/audiences`."""
    optimization_goal: NotRequired[Literal["click", "landing_page_view", "reach", "engaged_view", "engaged_view_15s"]]
    """Per objective: `click` (default) or `landing_page_view` on Traffic; `reach` on Reach; `engaged_view` (6-second focused view, default) or `engaged_view_15s` on Video views."""
    bid_strategy: NotRequired[Literal["lowest_cost", "cost_cap"]]
    """`lowest_cost` spends the budget for the most results; `cost_cap` keeps the cost per result around `bid_amount`. Every ad group of a campaign with a budget (CBO) bids the way its first one does."""
    bid_amount: NotRequired[float]
    """Required with `cost_cap`, in the account's currency: per click, per thousand impressions, per view or per landing page view, following the goal."""
    frequency: NotRequired[AdsTikTokAdsetInputFrequency]
    """Reach only: how many times one person sees the ad in `days`. Without it, 3 times every 7 days."""


class AdsTikTokAdsetInputFrequency(TypedDict):
    """Reach only: how many times one person sees the ad in `days`. Without it, 3 times every 7 days."""

    impressions: int
    """At most 3 a day."""
    days: int


class AdsTikTokCampaignInput(TypedDict):
    """A new TikTok Ads campaign. With `budget` (daily or lifetime), TikTok shares it among the ad groups (CBO) and they take none; without it, each ad group carries its own."""

    objective: Literal["traffic", "reach", "video_views"]
    """`traffic` (clicks to a site), `reach` (people reached) or `video_views` (focused views). It does not change afterwards."""


class AdsTreeRequest(TypedDict):
    name: str
    """The ad's name, and that of the created levels that don't have one."""
    status: NotRequired[Literal["active", "paused"]]
    """The tree's final state. Everything is created paused and activated in the last step."""
    campaign: NotRequired[Union[AdsTreeRequestCampaignVariant1, AdsTreeRequestCampaignVariant2]]
    """`{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget`. On LinkedIn Ads a new campaign (group) takes a `name` of up to 200 characters, which is required."""
    adset: Union[AdsTreeRequestAdsetVariant1, AdsTreeRequestAdsetVariant2]
    """`{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the ad, `{"name": …}` (or `{}`) creates one first. On TikTok Ads a new ad group takes a `budget` unless…"""
    ad: Union[AdsAdInput, AdsGoogleAdInput, AdsTikTokAdInput, AdsChatgptAdInput, AdsLinkedInAdInput, AdsPinterestAdInput]
    """`AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads, `AdsChatgptAdInput` on ChatGPT Ads, `AdsLinkedInAdInput` on LinkedIn Ads, `AdsPinterestAdInput` on Pinterest Ads."""


class AdsTreeRequestAdsetVariant1(TypedDict):
    id: str


class AdsTreeRequestAdsetVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[AdsTreeRequestAdsetVariant2Schedule]
    targeting: NotRequired[AdsTreeRequestAdsetVariant2Targeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""
    facebook_ads: NotRequired[AdsTreeRequestAdsetVariant2FacebookAds]
    tiktok_ads: NotRequired[AdsTikTokAdsetInput]
    chatgpt_ads: NotRequired[AdsChatgptAdsetInput]
    linkedin_ads: NotRequired[AdsLinkedInAdsetInput]
    pinterest_ads: NotRequired[AdsPinterestAdsetInput]


class AdsTreeRequestAdsetVariant2FacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[AdsTreeRequestAdsetVariant2FacebookAdsPlacements]
    targeting: NotRequired[AdsTreeRequestAdsetVariant2FacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class AdsTreeRequestAdsetVariant2FacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class AdsTreeRequestAdsetVariant2FacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class AdsTreeRequestAdsetVariant2Schedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class AdsTreeRequestAdsetVariant2Targeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class AdsTreeRequestCampaignVariant1(TypedDict):
    id: str


class AdsTreeRequestCampaignVariant2(TypedDict):
    name: NotRequired[str]
    """On LinkedIn Ads, the name of a campaign group goes up to 200 characters."""
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[AdsTreeRequestCampaignVariant2FacebookAds]
    google_adwords: NotRequired[AdsGoogleCampaignInput]
    tiktok_ads: NotRequired[AdsTikTokCampaignInput]
    chatgpt_ads: NotRequired[AdsChatgptCampaignInput]
    pinterest_ads: NotRequired[AdsPinterestCampaignInput]


class AdsTreeRequestCampaignVariant2FacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class AdsValidation(TypedDict):
    data: AdsValidationData


class AdsValidationData(TypedDict):
    results: NotRequired[List[AdsValidationDataResultsItem]]
    integration_dry_run: NotRequired[bool]
    """`false` on TikTok Ads and LinkedIn Ads and Pinterest Ads, which have no dry run: each level is checked against the account without writing anything. Absent where the integration ran its own dry run."""


class AdsValidationDataResultsItem(TypedDict):
    level: NotRequired[Literal["campaign", "adset", "ad"]]
    status: NotRequired[Literal["validated", "skipped"]]
    """`skipped`: the level depends on a parent that doesn't exist at the integration yet, and is only validated on the real creation."""


class AllowedTools(TypedDict):
    """What a toolkit connection lets a tool execution do. A tool is allowed when its `access` is in `access`, or its slug is in `tools`, or `recommended` is `true` and the tool is one of the toolkit's `recommended`. The three keys are optional, but at least one has to allow something: `{ "recommended": false }` alone is refused. Connections made before `allowed_tools` existed allow every tool, with the five values in `access`; to restrict one of them, use `PATCH /customer-toolkits/{uuid}`."""

    access: NotRequired[List[Literal["read", "create", "update", "send", "delete"]]]
    """Allows every tool whose `access` is in the list. The five values together allow every tool of the toolkit."""
    tools: NotRequired[List[str]]
    """Slugs of tools of the connection's toolkit, each allowed whatever its `access`. A `deprecated` tool is accepted; a tool of another toolkit is refused with 422."""
    recommended: NotRequired[bool]
    """`true` allows the tools the toolkit marks as `recommended`: the reading of its main resources and the action that is the reason to use the app, which can be a sending one (`gmail_send_message` is recommended). The set follows the toolkit's spec and can change when the spec is updated; to fix it, list the tools in `tools`."""


class Audience(TypedDict):
    """A custom audience of the account. The `id` goes in `targeting.custom_audiences`."""

    id: NotRequired[str]
    name: NotRequired[Optional[str]]
    subtype: NotRequired[Optional[str]]
    approximate_size: NotRequired[AudienceApproximateSize]


class AudienceApproximateSize(TypedDict):
    lower: NotRequired[Optional[int]]
    upper: NotRequired[Optional[int]]


class BoostAdsPostParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    """The ad's name, and that of the created levels that don't have one."""
    status: NotRequired[Literal["active", "paused"]]
    """The tree's final state. Everything is created paused and activated in the last step."""
    campaign: NotRequired[Union[BoostAdsPostParamsCampaignVariant1, BoostAdsPostParamsCampaignVariant2]]
    """`{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent."""
    adset: Union[BoostAdsPostParamsAdsetVariant1, BoostAdsPostParamsAdsetVariant2]
    """`{"id": …}` uses an existing ad set; without `id`, describes the one to be created."""
    ad: AdsBoostAdInput


class BoostAdsPostParamsAdsetVariant1(TypedDict):
    id: str


class BoostAdsPostParamsAdsetVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[BoostAdsPostParamsAdsetVariant2Schedule]
    targeting: NotRequired[BoostAdsPostParamsAdsetVariant2Targeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""
    facebook_ads: NotRequired[BoostAdsPostParamsAdsetVariant2FacebookAds]


class BoostAdsPostParamsAdsetVariant2FacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements]
    targeting: NotRequired[BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class BoostAdsPostParamsAdsetVariant2Schedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class BoostAdsPostParamsAdsetVariant2Targeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class BoostAdsPostParamsCampaignVariant1(TypedDict):
    id: str


class BoostAdsPostParamsCampaignVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[BoostAdsPostParamsCampaignVariant2FacebookAds]


class BoostAdsPostParamsCampaignVariant2FacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class BoostAdsPostResponse(TypedDict):
    data: AdsAd


class CompleteMediaUploadResponse(TypedDict):
    media: MediaMedia


class ConnectIntegrationSessionAccountsParams(TypedDict):
    source_ids: List[str]
    """The `source_id` of each chosen account, as listed by `GET` on this path. Up to 20 per call."""


class ConnectIntegrationSessionAccountsResponse(TypedDict):
    data: List[CustomerIntegration]


class ConversionAction(TypedDict):
    """A conversion action of the Google Ads account, enabled. Bidding optimizes for the ones with `primary_for_goal`."""

    id: NotRequired[str]
    name: NotRequired[Optional[str]]
    category: NotRequired[Optional[str]]
    """Google's category, lowercase: `purchase`, `lead`, `page_view`…"""
    type: NotRequired[Optional[str]]
    """Where it is measured, lowercase: `webpage`, `upload_clicks`, `google_analytics_4_custom`…"""
    primary_for_goal: NotRequired[Optional[bool]]


class CreateAdsAdsetParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    campaign_id: str
    """The campaign, by its `id` or by the Connect `uuid`."""
    name: str
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[CreateAdsAdsetParamsSchedule]
    targeting: NotRequired[CreateAdsAdsetParamsTargeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""
    facebook_ads: NotRequired[CreateAdsAdsetParamsFacebookAds]
    tiktok_ads: NotRequired[AdsTikTokAdsetInput]
    chatgpt_ads: NotRequired[AdsChatgptAdsetInput]
    linkedin_ads: NotRequired[AdsLinkedInAdsetInput]
    pinterest_ads: NotRequired[AdsPinterestAdsetInput]


class CreateAdsAdsetParamsFacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[CreateAdsAdsetParamsFacebookAdsPlacements]
    targeting: NotRequired[CreateAdsAdsetParamsFacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class CreateAdsAdsetParamsFacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class CreateAdsAdsetParamsFacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class CreateAdsAdsetParamsSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class CreateAdsAdsetParamsTargeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class CreateAdsAdsetResponse(TypedDict):
    data: AdsAdset


class CreateAdsCampaignParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[CreateAdsCampaignParamsFacebookAds]
    google_adwords: NotRequired[AdsGoogleCampaignInput]
    tiktok_ads: NotRequired[AdsTikTokCampaignInput]
    chatgpt_ads: NotRequired[AdsChatgptCampaignInput]
    pinterest_ads: NotRequired[AdsPinterestCampaignInput]


class CreateAdsCampaignParamsFacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class CreateAdsCampaignResponse(TypedDict):
    data: AdsCampaign


class CreateAdsCustomConversionParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    pixel_id: str
    """Required: the integration refuses the creation without the pixel behind the rule."""
    rule: Any
    """Exactly one of the two keys."""
    event_type: NotRequired[Literal["add_payment_info", "add_to_cart", "add_to_wishlist", "complete_registration", "contact", "content_view", "customize_product", "donate", "find_location", "initiated_checkout", "lead", "other", "purchase", "schedule", "search", "start_trial", "submit_application", "subscribe"]]
    """The conversion category, from `custom_event_types` in `GET /ads/options`. The integration accepts a closed set, so a value outside it is refused with `422` and the list, instead of refused by the integration with no explanation. Omitted, the integration receives `OTHER`."""


class CreateAdsCustomConversionResponse(TypedDict):
    data: CustomConversion


class CreateAdsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    """The ad's name, and that of the created levels that don't have one."""
    status: NotRequired[Literal["active", "paused"]]
    """The tree's final state. Everything is created paused and activated in the last step."""
    campaign: NotRequired[Union[CreateAdsParamsCampaignVariant1, CreateAdsParamsCampaignVariant2]]
    """`{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget`. On LinkedIn Ads a new campaign (group) takes a `name` of up to 200 characters, which is required."""
    adset: Union[CreateAdsParamsAdsetVariant1, CreateAdsParamsAdsetVariant2]
    """`{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the ad, `{"name": …}` (or `{}`) creates one first. On TikTok Ads a new ad group takes a `budget` unless…"""
    ad: Union[AdsAdInput, AdsGoogleAdInput, AdsTikTokAdInput, AdsChatgptAdInput, AdsLinkedInAdInput, AdsPinterestAdInput]
    """`AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads, `AdsChatgptAdInput` on ChatGPT Ads, `AdsLinkedInAdInput` on LinkedIn Ads, `AdsPinterestAdInput` on Pinterest Ads."""


class CreateAdsParamsAdsetVariant1(TypedDict):
    id: str


class CreateAdsParamsAdsetVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[CreateAdsParamsAdsetVariant2Schedule]
    targeting: NotRequired[CreateAdsParamsAdsetVariant2Targeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""
    facebook_ads: NotRequired[CreateAdsParamsAdsetVariant2FacebookAds]
    tiktok_ads: NotRequired[AdsTikTokAdsetInput]
    chatgpt_ads: NotRequired[AdsChatgptAdsetInput]
    linkedin_ads: NotRequired[AdsLinkedInAdsetInput]
    pinterest_ads: NotRequired[AdsPinterestAdsetInput]


class CreateAdsParamsAdsetVariant2FacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[CreateAdsParamsAdsetVariant2FacebookAdsPlacements]
    targeting: NotRequired[CreateAdsParamsAdsetVariant2FacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class CreateAdsParamsAdsetVariant2FacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class CreateAdsParamsAdsetVariant2FacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class CreateAdsParamsAdsetVariant2Schedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class CreateAdsParamsAdsetVariant2Targeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class CreateAdsParamsCampaignVariant1(TypedDict):
    id: str


class CreateAdsParamsCampaignVariant2(TypedDict):
    name: NotRequired[str]
    """On LinkedIn Ads, the name of a campaign group goes up to 200 characters."""
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[CreateAdsParamsCampaignVariant2FacebookAds]
    google_adwords: NotRequired[AdsGoogleCampaignInput]
    tiktok_ads: NotRequired[AdsTikTokCampaignInput]
    chatgpt_ads: NotRequired[AdsChatgptCampaignInput]
    pinterest_ads: NotRequired[AdsPinterestCampaignInput]


class CreateAdsParamsCampaignVariant2FacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class CreateAdsResponse(TypedDict):
    data: Union[AdsAd, AdsAdset]


class CreateCustomerParams(TypedDict):
    name: str
    """Customer name. Doesn't need to be unique."""


class CreateCustomerResponse(TypedDict):
    customer: CustomerCreated


class CreateCustomerToolkitParams(TypedDict):
    toolkit_slug: str
    """An enabled toolkit with an `api_key` or `basic` mode."""
    key: NotRequired[str]
    """The end customer's API key. Only in `api_key` mode."""
    username: NotRequired[str]
    """The first part of the credential (an email, in Jira). Only in `basic` mode."""
    password: NotRequired[str]
    """The second part of the credential (the API token, in Jira). Only in `basic` mode."""
    base_url_params: NotRequired[Dict[str, str]]
    """Each host variable's value, by name. A single subdomain label: `^[a-z0-9][a-z0-9-]{0,62}$`."""
    source_name: NotRequired[Optional[str]]
    """The name of the connection, for a toolkit whose app does not identify the account: the connection's `source_id` is then `fp_` and a fingerprint of the credential. Without it, the connection takes the toolkit's name followed by `····` and the last 4 characters of the key, or of the password in `basic`, when it has 16 characters or more (`OpenAI ····a1b2`), and only the toolkit's name below that. A…"""
    allowed_tools: NotRequired[AllowedTools]


class CreateCustomerToolkitResponse(TypedDict):
    customer_toolkit: CustomerToolkit


class CreateIntegrationSessionParams(TypedDict):
    redirect_url: NotRequired[str]
    """Where to send the customer at the end of authorization. Only `http` and `https`."""
    locale: NotRequired[Literal["pt_BR", "en", "es", "fr"]]
    """Language of the authorization screen."""
    expires_in_minutes: NotRequired[int]
    """Minutes the session link stays valid, up to 1440 (24 hours). A session also stops opening once the account loses API access."""
    close_on_finish: NotRequired[bool]
    """Closes the tab when finished, instead of redirecting."""
    enable_multi_account_selection: NotRequired[bool]
    limit_reached_url: NotRequired[str]
    """Only `http` and `https`."""
    limits: NotRequired[List[ResourceLimit]]
    """Restrictions applied during authorization. An unsupported name isn't refused here: it fails later, inside the screen."""
    toolkit_slug: NotRequired[str]
    """Opens the session on a toolkit (`slug` from `GET /toolkits`) instead of the platform catalog: the screen is the toolkit's credential form, or the app's consent when it connects via OAuth. Doesn't accept `source_slug` alongside. A toolkit with `oauth2` mode only connects through consent with your app registered for it in `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` ro…"""
    allowed_tools: NotRequired[AllowedTools]
    source_slug: NotRequired[str]
    """Opens the session directly on a platform. Only takes effect together with `source_ids` or with `skip_session_screen`."""
    skip_session_screen: NotRequired[bool]
    """Takes the customer from `session_link` straight to the consent of the `source_slug` platform, with no Connect screen. Requires `source_slug`, and doesn't accept `toolkit_slug` or `source_ids`. Only platforms whose whole connection is one OAuth that returns accounts accept it: the others answer 422 `skip_session_screen_not_supported`. The accounts are then listed and connected by your backend thro…"""
    source_ids: NotRequired[List[CreateIntegrationSessionParamsSourceIdsItem]]
    """Already known accounts, to reuse authorization across customers of the same merchant."""


class CreateIntegrationSessionParamsSourceIdsItem(TypedDict):
    customer_uuid: str
    source_id: str


class CreateIntegrationSessionResponse(TypedDict):
    integration_session: IntegrationSession


class CreateMediaParams(TypedDict):
    file: FileContent
    """Up to 8 MB. The type is read from the content."""


class CreateMediaResponse(TypedDict):
    media: MediaMedia


class CreateMerchantCredentialParamsBodyVariant1(TypedDict):
    client_id: str
    """Your app's client id (for Meta, the App ID; for `instagram`, the Instagram app's)."""
    client_secret: str
    """Your app's client secret (for Meta, the App Secret; for `instagram`, the Instagram app's). Stored encrypted and never returned."""
    redirect_url: NotRequired[Optional[str]]
    """Only if you prefer to receive the callback on your domain and redirect from there to the `callback_url`, with the query intact. Must be `https` and registered in your app. If blank, the provider redirects straight to the `callback_url`."""
    scopes: NotRequired[Optional[List[str]]]
    """Replaces the entire list of permissions requested at consent, including publishing ones. If blank, the default list applies."""


class CreateMerchantCredentialResponse(TypedDict):
    credential: NotRequired[Union[MerchantCredential, MerchantLlmCredential]]


class CreatePinterestBoardParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """Required without `customer_integration`."""
    name: str
    description: NotRequired[Optional[str]]
    privacy: NotRequired[Optional[Literal["PUBLIC", "PROTECTED", "SECRET"]]]


class CreatePinterestBoardResponse(TypedDict):
    board: PostsPinterestBoard


class CreatePinterestBoardSectionParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """Required without `customer_integration`."""
    name: str


class CreatePinterestBoardSectionResponse(TypedDict):
    section: CreatePinterestBoardSectionResponseSection


class CreatePinterestBoardSectionResponseSection(TypedDict):
    id: str
    name: str


class CreatePostParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    integration_slug: NotRequired[Literal["instagram", "instagram_business", "facebook", "threads", "linkedin", "linkedin_personal", "pinterest", "youtube", "tiktok", "tiktok_business", "google_my_business"]]
    source_name: NotRequired[str]
    source_id: NotRequired[Optional[str]]
    """Disambiguates the account when it's connected and active under more than one login of the network (e.g. `instagram` and `instagram_business`). Without it, that case is refused with `integration_ambiguous`."""
    external_reference: str
    """The post's id in your system."""
    format: Literal["feed", "reels", "story", "shorts", "photo"]
    caption: NotRequired[Optional[str]]
    """Per-network limit above. Stories carry no caption."""
    media: NotRequired[List[CreatePostParamsMediaItem]]
    """Required, except for text feed posts on Facebook, Threads, LinkedIn and Google Business Profile."""
    instagram: NotRequired[CreatePostParamsInstagram]
    """Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`."""
    facebook: NotRequired[CreatePostParamsFacebook]
    """Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video)."""
    threads: NotRequired[CreatePostParamsThreads]
    """Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment`…"""
    linkedin: NotRequired[CreatePostParamsLinkedin]
    """LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the…"""
    pinterest: NotRequired[CreatePostParamsPinterest]
    """Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`."""
    youtube: NotRequired[CreatePostParamsYoutube]
    """YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks."""
    tiktok: NotRequired[CreatePostParamsTiktok]
    """TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent."""
    google_my_business: NotRequired[CreatePostParamsGoogleMyBusiness]
    """Google Business Profile options. The fields depend on `topic_type`."""


class CreatePostParamsFacebook(TypedDict):
    """Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video)."""

    link: NotRequired[str]
    title: NotRequired[str]
    cover_url: NotRequired[str]
    is_ai_generated: NotRequired[bool]
    """Shows the AI info label on the reel, or on the videos of a story. Reels and story only."""
    call_to_action: NotRequired[Literal["LEARN_MORE", "SIGN_UP", "DOWNLOAD", "BOOK_TRAVEL", "WATCH_MORE"]]
    """Button of a link post. It opens `link`, which is required. Feed only."""
    link_cards: NotRequired[List[CreatePostParamsFacebookLinkCardsItem]]
    """Carousel of links, in order. It does not go with media, `link` or `call_to_action`. Feed only."""
    targeting: NotRequired[CreatePostParamsFacebookTargeting]
    """Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only."""


class CreatePostParamsFacebookLinkCardsItem(TypedDict):
    link: str
    image_url: str
    """Public https URL of the card image. Square, from 458 x 458 pixels, looks best."""
    title: NotRequired[str]
    """The network usually cuts it after 35 characters."""


class CreatePostParamsFacebookTargeting(TypedDict):
    """Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only."""

    countries: NotRequired[List[str]]
    """ISO 3166-1 alpha-2 codes, such as BR."""
    age_min: NotRequired[int]


class CreatePostParamsGoogleMyBusiness(TypedDict):
    """Google Business Profile options. The fields depend on `topic_type`."""

    topic_type: NotRequired[Literal["STANDARD", "EVENT", "OFFER"]]
    """`STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused."""
    language_code: NotRequired[str]
    """BCP 47 tag of the text, such as `pt-BR`."""
    title: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there."""
    start_date: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there. `Y-m-d`."""
    start_time: NotRequired[str]
    """`EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day."""
    end_date: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start."""
    end_time: NotRequired[str]
    """`EVENT` and `OFFER` only. `H:i`, with `start_time`."""
    coupon_code: NotRequired[str]
    """`OFFER` only."""
    redeem_online_url: NotRequired[str]
    """`OFFER` only. Where the offer is redeemed."""
    terms_conditions: NotRequired[str]
    """`OFFER` only."""
    cta_type: NotRequired[Literal["BOOK", "ORDER", "SHOP", "LEARN_MORE", "SIGN_UP", "CALL"]]
    """`STANDARD` and `EVENT` only. The button, with `cta_url`; `CALL` dials the phone of the profile and takes no `cta_url`."""
    cta_url: NotRequired[str]
    """`STANDARD` and `EVENT` only. Where the button leads, with every `cta_type` but `CALL`."""


class CreatePostParamsInstagram(TypedDict):
    """Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`."""

    collaborators: NotRequired[List[str]]
    location_id: NotRequired[str]
    share_to_feed: NotRequired[bool]
    cover_url: NotRequired[str]
    audio_id: NotRequired[str]
    """Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound."""
    audio_volume: NotRequired[int]
    video_volume: NotRequired[int]
    trial_graduation_strategy: NotRequired[Literal["MANUAL", "SS_PERFORMANCE"]]
    first_comment: NotRequired[str]
    comments_disabled: NotRequired[bool]
    is_ai_generated: NotRequired[bool]
    """Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item."""


class CreatePostParamsLinkedin(TypedDict):
    """LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the ones the post has."""

    title: NotRequired[str]
    cover_url: NotRequired[str]
    """The cover of the video. If LinkedIn does not take it, the video goes out with the frame LinkedIn picks."""
    poll: NotRequired[CreatePostParamsLinkedinPoll]
    first_comment: NotRequired[str]
    """Published by the account right after the post. A failure does not fail the post."""
    comments_disabled: NotRequired[bool]
    """Closes the comments right after the post is published. A failure does not fail the post."""


class CreatePostParamsLinkedinPoll(TypedDict):
    question: str
    options: List[str]
    duration: Literal["ONE_DAY", "THREE_DAYS", "SEVEN_DAYS", "FOURTEEN_DAYS"]


class CreatePostParamsMediaItem(TypedDict):
    type: Literal["image", "video", "document"]
    url: str
    """`https://`, public, downloadable by the network."""
    alt_text: NotRequired[Optional[str]]
    user_tags: NotRequired[Optional[List[CreatePostParamsMediaItemUserTagsItem]]]
    """Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags."""


class CreatePostParamsMediaItemUserTagsItem(TypedDict):
    username: str
    """Without `@`. Letters, numbers, periods, and underscores."""
    x: NotRequired[float]
    y: NotRequired[float]


class CreatePostParamsPinterest(TypedDict):
    """Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`."""

    board_id: NotRequired[str]
    board_section_id: NotRequired[str]
    title: NotRequired[str]
    link: NotRequired[str]
    cover_url: NotRequired[str]
    is_ai_generated: NotRequired[bool]
    """Declares to Pinterest that the content was generated or modified with AI."""


class CreatePostParamsThreads(TypedDict):
    """Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment` and `text_attachment` go on a text post only, and not together."""

    reply_control: NotRequired[Literal["everyone", "accounts_you_follow", "mentioned_only", "parent_post_author_only", "followers_only"]]
    link_attachment: NotRequired[str]
    topic_tag: NotRequired[str]
    """No periods and no `&`."""
    first_comment: NotRequired[str]
    is_ghost_post: NotRequired[bool]
    """Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`."""
    is_made_with_ai: NotRequired[bool]
    """Shows the AI-generated label on the post. Not on a ghost post."""
    enable_reply_approvals: NotRequired[bool]
    """Replies wait for the account's approval before they show. Not on a ghost post."""
    is_spoiler_media: NotRequired[bool]
    """Hides the image, video or every carousel item behind a spoiler. Needs media."""
    allowlisted_country_codes: NotRequired[List[str]]
    """Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post."""
    text_entities: NotRequired[List[CreatePostParamsThreadsTextEntitiesItem]]
    """Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap."""
    poll_attachment: NotRequired[CreatePostParamsThreadsPollAttachment]
    """A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post."""
    text_attachment: NotRequired[CreatePostParamsThreadsTextAttachment]
    """Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`."""


class CreatePostParamsThreadsPollAttachment(TypedDict):
    """A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post."""

    option_a: str
    option_b: str
    option_c: NotRequired[str]
    option_d: NotRequired[str]


class CreatePostParamsThreadsTextAttachment(TypedDict):
    """Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`."""

    plaintext: str
    link_attachment_url: NotRequired[str]


class CreatePostParamsThreadsTextEntitiesItem(TypedDict):
    entity_type: NotRequired[Literal["SPOILER"]]
    offset: int
    length: int


class CreatePostParamsTiktok(TypedDict):
    """TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent."""

    privacy_level: NotRequired[Literal["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"]]
    """Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`."""
    disable_comment: NotRequired[bool]
    disable_duet: NotRequired[bool]
    """Video only."""
    disable_stitch: NotRequired[bool]
    """Video only."""
    brand_content: NotRequired[bool]
    """Branded content, for a third party. Cannot be `SELF_ONLY`."""
    brand_organic: NotRequired[bool]
    """Content of the account's own brand."""
    ai_generated: NotRequired[bool]
    """AI-generated content: TikTok labels the post as such. Video and photo."""
    title: NotRequired[str]
    """`photo` only."""
    cover_timestamp_ms: NotRequired[int]
    """Video only. The cover frame, in milliseconds."""
    cover_url: NotRequired[str]
    """Video on `tiktok_business` only. Cover image."""
    auto_add_music: NotRequired[bool]
    """`photo` only."""
    photo_cover_index: NotRequired[int]
    """`photo` only. Position of the cover image in `media`."""
    music_sound_id: NotRequired[str]
    """Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`."""
    music_sound_volume: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`."""
    original_sound_volume: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`."""
    music_sound_start: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds."""
    music_sound_end: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`."""


class CreatePostParamsYoutube(TypedDict):
    """YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks."""

    title: NotRequired[str]
    """No `<` and `>`."""
    privacy_status: NotRequired[Literal["public", "unlisted", "private"]]
    category_id: NotRequired[str]
    tags: NotRequired[List[str]]
    made_for_kids: NotRequired[bool]
    notify_subscribers: NotRequired[bool]
    cover_url: NotRequired[str]
    contains_synthetic_media: NotRequired[bool]
    """Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video."""
    license: NotRequired[Literal["youtube", "creativeCommon"]]
    """Without it, YouTube uses the standard license (`youtube`)."""
    embeddable: NotRequired[bool]
    """Whether other sites may embed the video. YouTube defaults to true."""
    public_stats_viewable: NotRequired[bool]
    """Whether anyone sees the extended statistics of the video. YouTube defaults to true."""
    has_paid_product_placement: NotRequired[bool]
    """Declares a paid promotion in the video."""
    default_language: NotRequired[str]
    """BCP-47 code of the language of `title` and `caption`, such as `pt-BR`. Required with `localizations`."""
    recording_date: NotRequired[str]
    """`Y-m-d`."""
    localizations: NotRequired[Dict[str, CreatePostParamsYoutubeLocalizationsValue]]
    """Title and description in other languages, keyed by the BCP-47 code. The `default_language` is not one of them."""


class CreatePostParamsYoutubeLocalizationsValue(TypedDict):
    title: str
    """No `<` and `>`."""
    description: NotRequired[str]
    """Up to 5000 bytes, no `<` and `>`."""


class CreatePostResponse(TypedDict):
    post: PostsPost


class CreateSharedIntegrationSessionParams(TypedDict):
    redirect_url: str
    """Where your customer returns when done."""
    source_slug: str
    """The integration slug, as in `GET /merchants/settings`."""
    source_ids: List[CreateSharedIntegrationSessionParamsSourceIdsItem]
    """One pair per customer of yours."""


class CreateSharedIntegrationSessionParamsSourceIdsItem(TypedDict):
    customer_uuid: str
    source_id: str
    """The source account id to link to that customer."""


class CreateSharedIntegrationSessionResponse(TypedDict):
    integration_session: NotRequired[IntegrationSession]


class CreateWebhookEndpointParams(TypedDict):
    url: str
    """`https` address that will receive the events. We refuse `http`, internal or private-network addresses, and the same address twice in the same account."""
    events: List[WebhookEventType]
    """Which events this address receives."""
    description: NotRequired[Optional[str]]
    """A name so you can recognize the endpoint."""


class CreateWebhookEndpointResponse(TypedDict):
    webhook_endpoint: WebhookEndpoint


class CreateWebhookSubscriptionParams(TypedDict):
    url: str
    """`https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account."""
    events: List[Literal["customer_integration.status_updated", "customer_integration.deleted", "oauth_started", "oauth_saved", "session_completed"]]
    """Which events this address receives."""
    is_active: NotRequired[bool]
    """An inactive registration still exists and stops receiving."""


class CreateWebhookSubscriptionResponse(TypedDict):
    webhook_subscription: NotRequired[WebhookSubscription]


class CreativeLibraryItem(TypedDict):
    type: Literal["image", "video"]
    hash: NotRequired[str]
    """Image hash, for `media[].hash`."""
    id: NotRequired[str]
    """Video id, for `media[].id`."""
    name: NotRequired[str]
    url: NotRequired[str]
    thumbnail_url: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    length: NotRequired[float]
    created_time: NotRequired[str]
    asset_id: NotRequired[str]
    """Google Ads: the asset id, for `ad.google_adwords.images[].asset_id` or `video_asset_ids`."""
    image_id: NotRequired[str]
    """TikTok Ads: the image id, for `ad.tiktok_ads.cover_image_id`."""
    image_urn: NotRequired[str]
    """LinkedIn Ads: the image urn, for `ad.linkedin_ads.image_urn`."""
    video_urn: NotRequired[str]
    """LinkedIn Ads: the video urn, for `ad.linkedin_ads.video_urn`."""
    video_id: NotRequired[str]
    """Google Ads: the YouTube video id. TikTok Ads: the video id, for `ad.tiktok_ads.video_id`."""
    pin_id: NotRequired[str]
    """Pinterest Ads: the Pin id, for `ad.pinterest_ads.pin_id`."""
    is_ad_only: NotRequired[bool]
    """Pinterest Ads: the Pin was made for ads and is on no board."""


class CustomConversion(TypedDict):
    """A custom conversion. The `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`."""

    id: NotRequired[str]
    name: NotRequired[Optional[str]]
    event_type: NotRequired[Optional[str]]
    """Always lowercase, like every enum in this API."""
    pixel_id: NotRequired[Optional[str]]
    is_unavailable: NotRequired[bool]


class CustomConversionCreateRequest(TypedDict):
    """A custom conversion is defined by the **rule** that decides when it fires, and the rule is what you send. One of the two forms at a time."""

    name: str
    pixel_id: str
    """Required: the integration refuses the creation without the pixel behind the rule."""
    rule: Any
    """Exactly one of the two keys."""
    event_type: NotRequired[Literal["add_payment_info", "add_to_cart", "add_to_wishlist", "complete_registration", "contact", "content_view", "customize_product", "donate", "find_location", "initiated_checkout", "lead", "other", "purchase", "schedule", "search", "start_trial", "submit_application", "subscribe"]]
    """The conversion category, from `custom_event_types` in `GET /ads/options`. The integration accepts a closed set, so a value outside it is refused with `422` and the list, instead of refused by the integration with no explanation. Omitted, the integration receives `OTHER`."""


class Customer(TypedDict):
    uuid: str
    name: str
    created_at: str
    updated_at: str
    trial_ends_at: Optional[str]
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    is_paying: bool
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    merchant: str
    """Merchant name, not an object."""


class CustomerCreated(TypedDict):
    uuid: str
    name: str
    created_at: str
    updated_at: str
    trial_ends_at: Optional[str]
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    is_paying: bool
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    merchant: str
    """Merchant name, not an object."""
    api_token: str
    """64 hexadecimal characters. The value of this customer's `x-customer-token` header. **Returned only here, and unrecoverable.**"""


class CustomerIntegration(TypedDict):
    uuid: str
    source_id: str
    """Account identifier on the source platform."""
    source_name: str
    """Connected account name."""
    status: IntegrationStatus
    created_at: str
    updated_at: str
    currency: NotRequired[str]
    """Present only on ad platforms that report currency."""
    email: NotRequired[Optional[str]]
    profile_picture_url: NotRequired[Optional[str]]
    """The account's profile picture, ready to use in an <img>. Filled for Facebook Pages and for Meta Ads accounts, which use the picture of the Page they advertise. It's null on other platforms and in the first moments after integrating, while the picture is fetched."""
    integration: CustomerIntegrationIntegration


class CustomerIntegrationIntegration(TypedDict):
    name: str
    slug: str


class CustomerToolkit(TypedDict):
    """An app account linked through a toolkit. The stored credential never shows up. `allowed_tools` is what the connection lets a tool execution do, always present, and `PATCH /customer-toolkits/{uuid}` changes it."""

    uuid: str
    toolkit: CustomerToolkitToolkit
    source_id: str
    """The account's identifier in the app, prefixed by the host variable's value when there is one (`acme:5b10ac8d`). When the app does not identify the account, `fp_` and a fingerprint of the credential: another key is another connection."""
    source_name: str
    """The account name, as the app identified it. When the app does not identify the account, the `source_name` typed in the session or sent to `POST /customer-toolkits`, or else the toolkit's name followed by `····` and the last 4 characters of the key or password when it has 16 characters or more."""
    status: Literal["active", "expired"]
    """`expired`: the merchant credential that authorized it was changed or removed, the app refused to renew the token, or the app refused the credential in Connect's daily check, in the check queued after a 401, or, for an OAuth connection Connect cannot check, in the execute itself. Reconnecting brings it back to `active`."""
    base_url_params: Dict[str, str]
    """The host variables filled in on the connection. Empty when the host is fixed."""
    allowed_tools: AllowedTools
    expires_at: Optional[str]
    """When the token expires, in ISO-8601. Null when the app didn't report a validity, and always in `api_key` and `basic` modes."""
    created_at: str
    updated_at: str


class CustomerToolkitRequest(TypedDict):
    """The fields depend on the toolkit's auth mode, in `auth[].fields` of `GET /toolkits/{toolkit_slug}`: `key` for `api_key`; `username` and `password` for `basic`. `base_url_params` takes one entry per `base_url_params` variable of the toolkit. `allowed_tools` is optional: without it, a new connection allows reading only (`{ "access": ["read"] }`), and an account that connects again keeps what its connection already allowed. `source_name` is optional, and only for a toolkit whose app does not identify the account."""

    toolkit_slug: str
    """An enabled toolkit with an `api_key` or `basic` mode."""
    key: NotRequired[str]
    """The end customer's API key. Only in `api_key` mode."""
    username: NotRequired[str]
    """The first part of the credential (an email, in Jira). Only in `basic` mode."""
    password: NotRequired[str]
    """The second part of the credential (the API token, in Jira). Only in `basic` mode."""
    base_url_params: NotRequired[Dict[str, str]]
    """Each host variable's value, by name. A single subdomain label: `^[a-z0-9][a-z0-9-]{0,62}$`."""
    source_name: NotRequired[Optional[str]]
    """The name of the connection, for a toolkit whose app does not identify the account: the connection's `source_id` is then `fp_` and a fingerprint of the credential. Without it, the connection takes the toolkit's name followed by `····` and the last 4 characters of the key, or of the password in `basic`, when it has 16 characters or more (`OpenAI ····a1b2`), and only the toolkit's name below that. A…"""
    allowed_tools: NotRequired[AllowedTools]


class CustomerToolkitToolkit(TypedDict):
    slug: str
    name: str


class CustomerWithIntegrations(TypedDict):
    uuid: str
    name: str
    created_at: str
    updated_at: str
    trial_ends_at: Optional[str]
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    is_paying: bool
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    merchant: str
    """Merchant name, not an object."""
    integrations: List[CustomerWithIntegrationsIntegrationsItem]


class CustomerWithIntegrationsAndToolkits(TypedDict):
    """A customer as `GET /customers/integrations` lists it: its integrations and the toolkits it connected."""

    uuid: str
    name: str
    trial_ends_at: Optional[str]
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    is_paying: bool
    """Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes."""
    created_at: str
    integrations: List[CustomerWithIntegrationsAndToolkitsIntegrationsItem]
    toolkits: List[CustomerWithIntegrationsAndToolkitsToolkitsItem]
    """The customer's toolkit connections, an empty list when it connected none."""


class CustomerWithIntegrationsAndToolkitsIntegrationsItem(TypedDict):
    uuid: str
    """This is the uuid the metrics endpoints ask for."""
    integration: Optional[str]
    """Platform name."""
    name: str
    """Connected account name."""
    slug: Optional[str]
    status: IntegrationStatus
    deactivated_at: Optional[str]
    """When you last changed this connection from `active` to another status. It stays set after the connection is active again, and is null if you never did."""
    icon: Optional[CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon]


class CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon(TypedDict):
    name: NotRequired[str]
    color: NotRequired[str]


class CustomerWithIntegrationsAndToolkitsToolkitsItem(TypedDict):
    uuid: str
    """The connection's `uuid`: the `customer_toolkit` of `POST /tools/{tool_slug}/execute` and the `{uuid}` of `/customer-toolkits/{uuid}`."""
    slug: str
    """The toolkit's `slug`."""
    name: str
    """The toolkit's name."""
    source_name: str
    """The connection's `source_name`, as in `GET /customer-toolkits/{uuid}`."""
    status: Literal["active", "expired"]
    """The connection's `status`, as in `GET /customer-toolkits/{uuid}`."""
    allowed_tools: AllowedTools


class CustomerWithIntegrationsIntegrationsItem(TypedDict):
    uuid: str
    """This is the uuid the metrics endpoints ask for."""
    integration: Optional[str]
    """Platform name."""
    name: str
    """Connected account name."""
    slug: Optional[str]
    status: IntegrationStatus
    icon: NotRequired[Optional[CustomerWithIntegrationsIntegrationsItemIcon]]


class CustomerWithIntegrationsIntegrationsItemIcon(TypedDict):
    name: NotRequired[str]
    color: NotRequired[str]


class DeleteAdParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class DeleteAdsAdsetParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class DeleteAdsCampaignParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class DeleteCustomerIntegrationParams(TypedDict):
    session_id: str
    """`session_uuid` of a valid, unexpired integration session."""


class DeleteMerchantCredentialResponse(TypedDict):
    message: str
    invalidated_connections: NotRequired[int]
    """How many active connections issued by the app were marked `expired`."""


class DeleteWebhookEndpointResponse(TypedDict):
    success: bool


class DeliverAdsMediaParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    url: str
    """Public https address. Image: JPEG or PNG."""
    name: NotRequired[str]
    """Name in the account's library. Without it, the file name in the URL."""


class DeliverAdsMediaResponse(TypedDict):
    data: DeliverAdsMediaResponseData


class DeliverAdsMediaResponseData(TypedDict):
    type: Literal["image", "video"]
    status: Literal["ready", "processing"]
    hash: NotRequired[str]
    """Image only."""
    id: NotRequired[str]
    """Video only."""


class DeliverChatgptAdsMediaParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    """Only `image` is delivered; `video` is accepted by the request and refused with `422 ads_unsupported_operation`."""
    url: str
    """Public https address."""
    name: NotRequired[str]


class DeliverGoogleAdsMediaParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    url: str
    """Public https address. Image: JPEG or PNG."""
    name: NotRequired[str]
    """Name in the account's library. Without it, the file name in the URL."""


class DeliverGoogleAdsMediaResponse(TypedDict):
    data: DeliverGoogleAdsMediaResponseData


class DeliverGoogleAdsMediaResponseData(TypedDict):
    type: Literal["image", "video"]
    status: Literal["ready", "processing"]
    id: NotRequired[str]
    """Video only: the upload to poll, or the asset of an imported YouTube video."""
    asset_id: NotRequired[str]
    """What ads name the file by. Absent for a video still processing."""
    video_id: NotRequired[str]
    """Imported YouTube videos only."""


class DeliverLinkedInAdsMediaParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    url: str
    """Public https address of a JPEG or PNG image, or of an MP4 video."""
    name: NotRequired[str]
    """Name in the account's library. Without it, the file name in the URL."""


class DeliverLinkedInAdsMediaResponse(TypedDict):
    data: DeliverLinkedInAdsMediaResponseData


class DeliverLinkedInAdsMediaResponseData(TypedDict):
    type: Literal["image", "video"]
    status: Literal["ready", "processing"]
    """`ready` for an image; `processing` for a video, until `GET /ads/linkedin_ads/videos/{id}` says otherwise."""
    image_urn: NotRequired[str]
    """What `ad.linkedin_ads.image_urn` names the image by."""
    video_urn: NotRequired[str]
    """What `ad.linkedin_ads.video_urn` and `GET /ads/linkedin_ads/videos/{id}` name the video by."""


class DeliverPinterestAdsMediaParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    """`image` becomes a Pin now; `video` is processed by Pinterest before an ad can name it."""
    url: str
    """Public https address. Image: JPEG or PNG. Video: MP4, MOV or M4V, up to 2 GB, 4 s to 15 min (Pinterest's ad video specs), and the host must send its size."""
    name: NotRequired[str]
    """Image: the Pin's title (100 characters at most are kept). Without it, the file name in the URL. Video: kept on the operation only; the Pin's title comes with the ad."""


class DeliverPinterestAdsMediaResponse(TypedDict):
    data: DeliverPinterestAdsMediaResponseData


class DeliverPinterestAdsMediaResponseData(TypedDict):
    type: Literal["image", "video"]
    status: Literal["ready", "processing"]
    pin_id: NotRequired[str]
    """Image: what `ad.pinterest_ads.pin_id` names it by, the ad-only Pin made from it."""
    id: NotRequired[str]
    """Video: Pinterest's media id, for `GET /ads/pinterest_ads/videos/{id}` and `ad.pinterest_ads.video_id`."""


class DeliverTikTokAdsMediaParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    url: str
    """Public https address. Image: JPEG or PNG."""
    name: NotRequired[str]
    """Name in the account's library. Without it, the file name in the URL."""


class DeliverTikTokAdsMediaResponse(TypedDict):
    data: DeliverTikTokAdsMediaResponseData


class DeliverTikTokAdsMediaResponseData(TypedDict):
    type: Literal["image", "video"]
    status: Literal["ready", "processing"]
    id: NotRequired[str]
    """Video only: the TikTok video id, to poll and then to name in ads."""
    image_id: NotRequired[str]
    """Image only: what `ad.tiktok_ads.cover_image_id` names it by."""


class DiscoveryListMeta(TypedDict):
    cached: bool
    """Whether this response came from Connect's cache. Discovery is the module's longest cache (600 s), and `refresh=true` bypasses it."""
    cached_at: Optional[str]
    """When the read was fetched from the integration. A newly published post only appears after this."""


class DuplicateAdParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: NotRequired[str]
    """Without a name, the integration assigns one. The copy is always created paused."""


class DuplicateAdResponse(TypedDict):
    data: AdsAd


class DuplicateAdsetParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    status: NotRequired[Literal["paused", "active"]]
    """Default `paused`."""
    campaign_id: NotRequired[str]
    """The target campaign, by `id` or `uuid`. Without it, the copy stays in the source's campaign."""
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[DuplicateAdsetParamsSchedule]


class DuplicateAdsetParamsSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class DuplicateAdsetResponse(TypedDict):
    data: AdsAdset


class DuplicateCampaignParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    status: NotRequired[Literal["paused", "active"]]
    """Default `paused`."""
    budget: NotRequired[Optional[AdsBudgetInput]]


class DuplicateCampaignResponse(TypedDict):
    data: AdsCampaign


class ExecuteToolParams(TypedDict):
    customer_toolkit: str
    """The customer's connection, from `GET /customer-toolkits`. Must belong to the tool's toolkit and be `active`."""
    arguments: NotRequired[Dict[str, Any]]
    """The tool's arguments, per its `input`. An object up to 64 KB; it goes to the app as it came."""
    view: NotRequired[Literal["summary"]]
    """`summary` answers a successful JSON or text response as `{ summary, body }`, with the tool's `essentials` read on the app's body. A body larger than 2 MB (2,097,152 bytes) is not summarized: it is relayed as it came. Without `view`, the response is the app's body as it came."""


class ExecuteToolResponseVariant1(TypedDict):
    """With `view: "summary"`."""

    summary: Optional[ToolExecutionSummary]
    """`null` when the tool has no `essentials` or the body is not a JSON object or list."""
    body: Any
    """The app's body, untransformed: the JSON it sent, or a string when it sent text. An integer beyond 64 bits comes as a string."""


class FailureMessage(TypedDict):
    success: bool
    message: str
    error: NotRequired[str]


class FormValidationError(TypedDict):
    """The most common validation envelope: a map of field to list of messages."""

    message: str
    error_code: str
    errors: Dict[str, List[str]]
    supported_values: NotRequired[Dict[str, List[str]]]
    """Present when a refused field is an enum: lists, for each failed field, what was accepted. A nested field responds under its prefix: `targeting.genders` shows up as `targeting`."""


class GetAdParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["connect", "external"]]
    """`connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect."""
    refresh: NotRequired[bool]
    """With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache."""


class GetAdResponse(TypedDict):
    data: AdsAd


class GetAdsAdsetParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["connect", "external"]]
    """`connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect."""
    refresh: NotRequired[bool]
    """With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache."""


class GetAdsAdsetResponse(TypedDict):
    data: AdsAdset


class GetAdsCampaignParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["connect", "external"]]
    """`connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect."""
    refresh: NotRequired[bool]
    """With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache."""


class GetAdsCampaignResponse(TypedDict):
    data: AdsCampaign


class GetAdsOptionsParams(TypedDict):
    integration_slug: Literal["facebook_ads", "google_adwords", "tiktok_ads", "chatgpt_ads", "linkedin_ads", "pinterest_ads"]


class GetChatgptAdsAccountParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class GetChatgptAdsAccountResponse(TypedDict):
    data: AdsChatgptAccount
    meta: DiscoveryListMeta


class GetCustomerIntegrationResponse(TypedDict):
    customer_integration: CustomerIntegration


class GetCustomerResponse(TypedDict):
    customer: Customer


class GetCustomerSettingsResponse(TypedDict):
    customer: CustomerWithIntegrations
    include_settings: bool


class GetCustomerToolkitResponse(TypedDict):
    customer_toolkit: CustomerToolkit


class GetMerchantCredentialResponse(TypedDict):
    credential: NotRequired[Union[MerchantCredential, MerchantLlmCredential]]


class GetMerchantSettingsResponse(TypedDict):
    merchant: MerchantSettings
    include_settings: bool
    """Constant. Signals that the payload carries the settings block; not a decision field."""


class GetMerchantStatsResponse(TypedDict):
    data: MerchantStats


class GetMerchantToolExecutionResponse(TypedDict):
    execution: ToolkitExecution


class GetMetricsAsyncParams(TypedDict):
    customer_integration: str
    """The connection to read. `uuid` from `/customers/settings`."""
    start: str
    """Must be less than or equal to `end`."""
    end: str
    comparison_start: NotRequired[str]
    """Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`."""
    comparison_end: NotRequired[str]
    """End of the comparison period. Send it together with `comparison_start`."""
    client_timezone: NotRequired[str]
    """Timezone identifier, such as `America/Sao_Paulo`."""
    metrics: List[MetricRequestItem]
    """Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests."""
    metrics_webhook_url: NotRequired[str]
    """Deprecated: leave it out. When sent, it must be the URL of an active webhook endpoint of the account that listens to `metrics.completed`."""


class GetMetricsAsyncResponse(TypedDict):
    success: bool
    message: str
    request_id: str
    """Identifies this request. It comes back as `data.object.request_id` in `metrics.completed` or `metrics.failed`."""


class GetMetricsParams(TypedDict):
    customer_integration: str
    """The connection to read. `uuid` from `/customers/settings`."""
    start: str
    """Must be less than or equal to `end`."""
    end: str
    comparison_start: NotRequired[str]
    """Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`."""
    comparison_end: NotRequired[str]
    """End of the comparison period. Send it together with `comparison_start`."""
    client_timezone: NotRequired[str]
    """Timezone identifier, such as `America/Sao_Paulo`."""
    metrics: List[MetricRequestItem]
    """Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests."""


class GetMetricsResponse(TypedDict):
    data: Dict[str, Any]
    """Map from metric `id` to its result. The result's shape depends on the `component`. When a single metric fails on its own, the value is an error object instead of the result (see MetricFailure)."""


class GetTikTokCreatorInfoParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """The connected account's name (the connection's `source_name`). Required without `customer_integration`."""


class GetTikTokCreatorInfoResponse(TypedDict):
    creator_info: GetTikTokCreatorInfoResponseCreatorInfo


class GetTikTokCreatorInfoResponseCreatorInfo(TypedDict):
    privacy_level_options: List[str]
    """The `privacy_level` values the account accepts."""
    comment_disabled: bool
    """The account turned comments off: the post goes out with them off."""
    duet_disabled: bool
    stitch_disabled: bool
    max_video_post_duration_sec: Optional[int]
    """The longest video the account may post."""


class GetToolkitExecutionResponse(TypedDict):
    execution: ToolkitExecution


class GetToolkitResponse(TypedDict):
    toolkit: Toolkit


class GetToolResponse(TypedDict):
    tool: Tool


class GetWebhookEndpointResponse(TypedDict):
    webhook_endpoint: WebhookEndpoint


class GetWebhookSubscriptionResponse(TypedDict):
    webhook_subscription: NotRequired[WebhookSubscription]


class InstagramAccount(TypedDict):
    """An Instagram account the ad account can use."""

    id: NotRequired[str]
    username: NotRequired[Optional[str]]


class Integration(TypedDict):
    """A platform in the Connect catalog."""

    id: int
    name: str
    slug: str
    """The identifier used in `available_integrations`, in sessions, and in `GET /metrics/{integration_slug}`."""
    type: int
    """Internal platform code. Of no use to the merchant."""
    color: str
    """Brand color, in hexadecimal."""
    icon: IntegrationIcon
    enabled: bool
    """`false` is a platform Connect doesn't offer to any merchant yet."""
    created_at: Optional[str]
    """`null` on the oldest platforms, recorded before the catalogue kept timestamps."""
    updated_at: Optional[str]
    """`null` on the oldest platforms, recorded before the catalogue kept timestamps."""


class IntegrationIcon(TypedDict):
    name: str
    color: str


class IntegrationSession(TypedDict):
    session_uuid: str
    session_link: str
    """The URL to send the customer to. It's the only field your application needs to use."""
    expires_at: str
    """ISO-8601."""
    merchant: str
    merchant_uuid: str
    customer: str
    customer_uuid: str
    redirect_url: NotRequired[Optional[str]]
    close_on_finish: bool
    locale: NotRequired[Optional[str]]
    limits: NotRequired[Optional[List[ResourceLimit]]]
    limit_reached_url: NotRequired[Optional[str]]
    enable_multi_account_selection: bool
    toolkit_slug: NotRequired[str]
    """Present only in a toolkit session. `allowed_tools` comes with it when the session was opened with one."""
    allowed_tools: NotRequired[AllowedTools]
    skip_session_screen: bool
    """Whether `session_link` goes straight to the platform's consent, with no Connect screen."""
    source_slug: NotRequired[str]
    """Present only when sent together with `source_ids` or with `skip_session_screen`."""
    source_ids: NotRequired[List[Dict[str, Any]]]


class IntegrationSessionAccounts(TypedDict):
    """The accounts of the authorization of a session created with `skip_session_screen`. It never carries a credential."""

    integration: IntegrationSessionAccountsIntegration
    accounts: List[IntegrationSessionAccountsAccountsItem]


class IntegrationSessionAccountsAccountsItem(TypedDict):
    source_id: str
    """The account's id on the platform. It's what `source_ids` takes when connecting, and the `source_id` the connection will have. On `instagram` it already carries the `_user` suffix the connection is stored with."""
    source_name: Optional[str]
    subtitle: Optional[str]
    """A second line to tell accounts with the same name apart: the account's URL or handle when the platform has one, otherwise its id."""
    currency: Optional[str]


class IntegrationSessionAccountsIntegration(TypedDict):
    name: str
    slug: str


class IntegrationSessionRequest(TypedDict):
    redirect_url: NotRequired[str]
    """Where to send the customer at the end of authorization. Only `http` and `https`."""
    locale: NotRequired[Literal["pt_BR", "en", "es", "fr"]]
    """Language of the authorization screen."""
    expires_in_minutes: NotRequired[int]
    """Minutes the session link stays valid, up to 1440 (24 hours). A session also stops opening once the account loses API access."""
    close_on_finish: NotRequired[bool]
    """Closes the tab when finished, instead of redirecting."""
    enable_multi_account_selection: NotRequired[bool]
    limit_reached_url: NotRequired[str]
    """Only `http` and `https`."""
    limits: NotRequired[List[ResourceLimit]]
    """Restrictions applied during authorization. An unsupported name isn't refused here: it fails later, inside the screen."""
    toolkit_slug: NotRequired[str]
    """Opens the session on a toolkit (`slug` from `GET /toolkits`) instead of the platform catalog: the screen is the toolkit's credential form, or the app's consent when it connects via OAuth. Doesn't accept `source_slug` alongside. A toolkit with `oauth2` mode only connects through consent with your app registered for it in `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` ro…"""
    allowed_tools: NotRequired[AllowedTools]
    source_slug: NotRequired[str]
    """Opens the session directly on a platform. Only takes effect together with `source_ids` or with `skip_session_screen`."""
    skip_session_screen: NotRequired[bool]
    """Takes the customer from `session_link` straight to the consent of the `source_slug` platform, with no Connect screen. Requires `source_slug`, and doesn't accept `toolkit_slug` or `source_ids`. Only platforms whose whole connection is one OAuth that returns accounts accept it: the others answer 422 `skip_session_screen_not_supported`. The accounts are then listed and connected by your backend thro…"""
    source_ids: NotRequired[List[IntegrationSessionRequestSourceIdsItem]]
    """Already known accounts, to reuse authorization across customers of the same merchant."""


class IntegrationSessionRequestSourceIdsItem(TypedDict):
    customer_uuid: str
    source_id: str


class ListAdsAdsetsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["connect", "external"]]
    """`connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect."""
    effective_status: NotRequired[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]
    """Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`."""
    status: NotRequired[Literal["active", "paused"]]
    """With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`."""
    campaign_id: NotRequired[str]
    """The campaign `id` or the Connect `uuid`."""
    include_deleted: NotRequired[bool]
    """Includes deleted ones, with `deleted_at`."""
    page: NotRequired[int]
    per_page: NotRequired[int]
    refresh: NotRequired[bool]
    """With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache."""


class ListAdsAdsetsResponse(TypedDict):
    data: List[AdsAdset]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListAdsAudiencesParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsAudiencesResponse(TypedDict):
    data: List[Audience]
    meta: DiscoveryListMeta


class ListAdsCampaignsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["connect", "external"]]
    """`connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect."""
    effective_status: NotRequired[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]
    """Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`."""
    status: NotRequired[Literal["active", "paused"]]
    """With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`."""
    include_deleted: NotRequired[bool]
    """Includes deleted ones, with `deleted_at`."""
    page: NotRequired[int]
    per_page: NotRequired[int]
    refresh: NotRequired[bool]
    """With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache."""


class ListAdsCampaignsResponse(TypedDict):
    data: List[AdsCampaign]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListAdsCreativeLibraryParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    after: NotRequired[str]
    """Cursor from the previous page."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsCreativeLibraryResponse(TypedDict):
    data: List[CreativeLibraryItem]
    paging: ListAdsCreativeLibraryResponsePaging
    meta: DiscoveryListMeta


class ListAdsCreativeLibraryResponsePaging(TypedDict):
    after: NotRequired[Optional[str]]


class ListAdsCustomConversionsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsCustomConversionsResponse(TypedDict):
    data: List[CustomConversion]
    meta: DiscoveryListMeta


class ListAdsInstagramAccountsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsInstagramAccountsResponse(TypedDict):
    data: List[InstagramAccount]
    meta: DiscoveryListMeta


class ListAdsPagesParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsPagesResponse(TypedDict):
    data: List[Page]
    meta: DiscoveryListMeta


class ListAdsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["connect", "external"]]
    """`connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect."""
    effective_status: NotRequired[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]
    """Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`."""
    status: NotRequired[Literal["active", "paused"]]
    """With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`."""
    campaign_id: NotRequired[str]
    """The campaign `id` or the Connect `uuid`."""
    adset_id: NotRequired[str]
    """The ad set `id` or the Connect `uuid`."""
    include_deleted: NotRequired[bool]
    """Includes deleted ones, with `deleted_at`."""
    page: NotRequired[int]
    per_page: NotRequired[int]
    refresh: NotRequired[bool]
    """With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache."""


class ListAdsPixelEventsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsPixelEventsResponse(TypedDict):
    data: List[PixelEvent]
    meta: DiscoveryListMeta


class ListAdsPixelsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsPixelsResponse(TypedDict):
    data: List[Pixel]
    meta: DiscoveryListMeta


class ListAdsPostsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    source: NotRequired[Literal["instagram", "facebook"]]
    """Default `instagram`."""
    instagram_account_id: NotRequired[str]
    """Required with `source=instagram`."""
    page_id: NotRequired[str]
    """Required with `source=facebook`."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListAdsPostsResponse(TypedDict):
    data: List[Post]
    meta: DiscoveryListMeta


class ListAdsResponse(TypedDict):
    data: List[AdsAd]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListCustomerIntegrationsParams(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    """The API doesn't enforce a maximum. Request reasonable pages."""
    sortBy: NotRequired[str]
    """Column name. The value `rand` sorts randomly."""
    descending: NotRequired[bool]
    source_name: NotRequired[str]
    """Partial filter by the connected account's name."""
    status: NotRequired[IntegrationStatus]
    """Filter by connection state."""


class ListCustomerIntegrationsResponse(TypedDict):
    data: List[CustomerIntegration]
    meta: PaginationMeta


class ListCustomersParams(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    """The API doesn't enforce a maximum. Request reasonable pages."""
    sortBy: NotRequired[str]
    """Column name. The value `rand` sorts randomly."""
    descending: NotRequired[bool]
    name: NotRequired[str]
    """Partial filter by customer name."""


class ListCustomersResponse(TypedDict):
    data: List[Customer]
    meta: PaginationMeta


class ListCustomersWithIntegrationsParams(TypedDict):
    name: NotRequired[str]
    """Filters by customer name."""
    integrations: NotRequired[Literal["expired", "none"]]
    """`expired`: only customers with at least one `expired` integration. `none`: only customers with no integration. Both look at integrations only, never at `toolkits`. The response's `meta.total` is the filtered count."""


class ListCustomersWithIntegrationsResponse(TypedDict):
    data: NotRequired[List[CustomerWithIntegrationsAndToolkits]]
    meta: NotRequired[PaginationMeta]


class ListCustomerToolkitsResponse(TypedDict):
    data: List[CustomerToolkit]


class ListGoogleAdsConversionActionsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListGoogleAdsConversionActionsResponse(TypedDict):
    data: List[ConversionAction]
    meta: DiscoveryListMeta


class ListGoogleAdsCreativeLibraryParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    after: NotRequired[str]
    """Cursor from the previous page."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListGoogleAdsCreativeLibraryResponse(TypedDict):
    data: List[CreativeLibraryItem]
    paging: ListGoogleAdsCreativeLibraryResponsePaging
    meta: DiscoveryListMeta


class ListGoogleAdsCreativeLibraryResponsePaging(TypedDict):
    after: NotRequired[Optional[str]]


class ListInstagramAudiosParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """The connected account's name (the connection's `source_name`). Required without `customer_integration`."""
    search: NotRequired[str]
    """Title or artist. Without it, Instagram's suggestions for the account."""
    after: NotRequired[str]
    """`next_cursor` of the previous page."""


class ListInstagramAudiosResponse(TypedDict):
    audios: List[ListInstagramAudiosResponseAudiosItem]
    next_cursor: Optional[str]
    """Goes in `after` for the next page. `null` on an empty page."""


class ListInstagramAudiosResponseAudiosItem(TypedDict):
    id: str
    """Goes in `instagram.audio_id` of `POST /posts`."""
    title: Optional[str]
    artist: Optional[str]
    duration_ms: Optional[int]
    cover_url: Optional[str]
    """Cover thumbnail. Signed by Instagram: it expires."""
    preview_url: Optional[str]
    """The audio file, to play before choosing. Signed by Instagram: it expires."""


class ListIntegrationsResponse(TypedDict):
    data: List[Integration]


class ListLinkedInAdsCreativeLibraryParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    after: NotRequired[str]
    """Cursor from the previous page."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListLinkedInAdsCreativeLibraryResponse(TypedDict):
    data: List[CreativeLibraryItem]
    paging: ListLinkedInAdsCreativeLibraryResponsePaging
    meta: DiscoveryListMeta


class ListLinkedInAdsCreativeLibraryResponsePaging(TypedDict):
    after: NotRequired[Optional[str]]


class ListLinkedInAdsOrganizationsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListLinkedInAdsOrganizationsResponse(TypedDict):
    data: List[AdsOrganization]
    meta: DiscoveryListMeta


class ListMediaParams(TypedDict):
    status: NotRequired[Literal["uploading", "ready"]]
    per_page: NotRequired[int]
    page: NotRequired[int]


class ListMediaResponse(TypedDict):
    data: List[MediaMedia]
    meta: PaginationMeta


class ListMerchantAdsAdsetsParams(TypedDict):
    customer: NotRequired[str]
    """The `uuid` of one of your customers. Without it, the response includes all customers."""
    customer_integration: NotRequired[str]
    """The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer."""
    status: NotRequired[Literal["active", "paused"]]
    """Filters by the last known status."""
    effective_status: NotRequired[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]
    """Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`."""
    campaign_id: NotRequired[str]
    """The campaign `id` or the Connect `uuid`."""
    include_deleted: NotRequired[bool]
    """Includes deleted ones, with `deleted_at`."""
    page: NotRequired[int]
    per_page: NotRequired[int]
    refresh: NotRequired[bool]
    """Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read."""


class ListMerchantAdsAdsetsResponse(TypedDict):
    data: List[AdsAdset]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListMerchantAdsCampaignsParams(TypedDict):
    customer: NotRequired[str]
    """The `uuid` of one of your customers. Without it, the response includes all customers."""
    customer_integration: NotRequired[str]
    """The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer."""
    status: NotRequired[Literal["active", "paused"]]
    """Filters by the last known status."""
    effective_status: NotRequired[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]
    """Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`."""
    include_deleted: NotRequired[bool]
    """Includes deleted ones, with `deleted_at`."""
    page: NotRequired[int]
    per_page: NotRequired[int]
    refresh: NotRequired[bool]
    """Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read."""


class ListMerchantAdsCampaignsResponse(TypedDict):
    data: List[AdsCampaign]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListMerchantAdsParams(TypedDict):
    customer: NotRequired[str]
    """The `uuid` of one of your customers. Without it, the response includes all customers."""
    customer_integration: NotRequired[str]
    """The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer."""
    status: NotRequired[Literal["active", "paused"]]
    """Filters by the last known status."""
    effective_status: NotRequired[Literal["active", "paused", "deleted", "archived", "in_process", "with_issues", "campaign_paused", "adset_paused", "disapproved", "pending_review", "preapproved", "pending_billing_info"]]
    """Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`."""
    campaign_id: NotRequired[str]
    """The campaign `id` or the Connect `uuid`."""
    adset_id: NotRequired[str]
    """The ad set `id` or the Connect `uuid`."""
    include_deleted: NotRequired[bool]
    """Includes deleted ones, with `deleted_at`."""
    page: NotRequired[int]
    per_page: NotRequired[int]
    refresh: NotRequired[bool]
    """Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read."""


class ListMerchantAdsResponse(TypedDict):
    data: List[AdsAd]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListMerchantMediaParams(TypedDict):
    customer: NotRequired[str]
    """The `uuid` of one of your customers. Without it, the response includes all customers."""
    status: NotRequired[Literal["uploading", "ready"]]
    per_page: NotRequired[int]
    page: NotRequired[int]


class ListMerchantMediaResponse(TypedDict):
    data: List[MediaMedia]
    meta: PaginationMeta


class ListMerchantPostsParams(TypedDict):
    customer: NotRequired[str]
    """The `uuid` of one of your customers. Without it, the response includes all customers."""
    customer_integration: NotRequired[str]
    """The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer."""
    external_reference: NotRequired[str]
    status: NotRequired[Literal["created", "publishing", "published", "failed"]]
    per_page: NotRequired[int]
    page: NotRequired[int]


class ListMerchantPostsResponse(TypedDict):
    data: List[PostsPost]
    meta: PaginationMeta


class ListMerchantToolExecutionsParams(TypedDict):
    customer: NotRequired[str]
    """The `uuid` of one of your customers. Without it, the response includes all customers."""
    customer_toolkit: NotRequired[str]
    """Only this connection's executions."""
    toolkit_slug: NotRequired[str]
    tool_slug: NotRequired[str]
    per_page: NotRequired[int]
    page: NotRequired[int]


class ListMerchantToolExecutionsResponse(TypedDict):
    data: List[ToolkitExecution]
    links: AdsPageLinks
    meta: AdsPageMeta


class ListMetricDefinitionsParams(TypedDict):
    language: NotRequired[Literal["en", "pt_br", "es", "fr", "it", "de"]]
    """Language of `references` and of the `label` values in `meta.setup`. Does not change any key."""
    recommended: NotRequired[bool]
    """`true` for only the main metrics of the platform, most relevant first, `false` for only the others. `1` and `0` are accepted too. Without it, the whole catalog is listed. A platform without main metrics answers an empty list with `true`: choose from the whole catalog then."""


class ListMetricDefinitionsResponse(TypedDict):
    data: List[MetricDefinition]
    meta: ListMetricDefinitionsResponseMeta


class ListMetricDefinitionsResponseMeta(TypedDict):
    integration_slug: str
    language: str
    setup: MetricDefinitionsSetup


class ListPinterestAdsCreativeLibraryParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    after: NotRequired[str]
    """Cursor from the previous page."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListPinterestAdsCreativeLibraryResponse(TypedDict):
    data: List[CreativeLibraryItem]
    paging: ListPinterestAdsCreativeLibraryResponsePaging
    meta: DiscoveryListMeta


class ListPinterestAdsCreativeLibraryResponsePaging(TypedDict):
    after: NotRequired[Optional[str]]


class ListPinterestBoardSectionsParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """The connected account's name (the connection's `source_name`). Required without `customer_integration`."""


class ListPinterestBoardSectionsResponse(TypedDict):
    sections: List[ListPinterestBoardSectionsResponseSectionsItem]


class ListPinterestBoardSectionsResponseSectionsItem(TypedDict):
    id: str
    name: str


class ListPinterestBoardsParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """The connected account's name (the connection's `source_name`). Required without `customer_integration`."""


class ListPinterestBoardsResponse(TypedDict):
    boards: List[PostsPinterestBoard]


class ListPostsParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    external_reference: NotRequired[str]
    status: NotRequired[Literal["created", "publishing", "published", "failed"]]
    per_page: NotRequired[int]
    page: NotRequired[int]


class ListPostsResponse(TypedDict):
    data: List[PostsPost]
    meta: PaginationMeta


class ListTikTokAdsCreativeLibraryParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["image", "video"]
    after: NotRequired[str]
    """Cursor from the previous page."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListTikTokAdsCreativeLibraryResponse(TypedDict):
    data: List[CreativeLibraryItem]
    paging: ListTikTokAdsCreativeLibraryResponsePaging
    meta: DiscoveryListMeta


class ListTikTokAdsCreativeLibraryResponsePaging(TypedDict):
    after: NotRequired[Optional[str]]


class ListTikTokAdsIdentitiesParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class ListTikTokAdsIdentitiesResponse(TypedDict):
    data: List[AdsIdentity]
    meta: DiscoveryListMeta


class ListTikTokBusinessMusicParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """The connected account's name (the connection's `source_name`). Required without `customer_integration`."""
    genre: NotRequired[str]
    """Genre, as TikTok names it (e.g. `ALL`)."""
    country_code: NotRequired[str]
    """Country, ISO 3166-1 alpha-2."""
    date_range: NotRequired[str]
    """Window of the trending tracks, as TikTok names it (e.g. `7DAY`)."""


class ListTikTokBusinessMusicResponse(TypedDict):
    music: List[ListTikTokBusinessMusicResponseMusicItem]


class ListTikTokBusinessMusicResponseMusicItem(TypedDict):
    commercial_music_id: NotRequired[str]
    full_duration_song_clip: NotRequired[ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip]


class ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip(TypedDict):
    song_clip_id: NotRequired[str]
    """The `music_sound_id` of `POST /posts`."""


class ListToolkitsParams(TypedDict):
    category: NotRequired[Literal["ai_ml", "analytics", "communication", "crm", "design", "developer_tools", "ecommerce", "education", "email_marketing", "file_storage", "finance", "hr", "marketing", "media", "productivity", "project_management", "scheduling", "security", "social_media", "support"]]
    """Only toolkits in this category."""
    search: NotRequired[str]
    """Text searched in the `slug`, the name and the English description, case-insensitive."""
    ready: NotRequired[bool]
    """`true` for only the toolkits your account can connect right now, `false` for only the ones waiting for your OAuth app. `1` and `0` are accepted too."""


class ListToolkitsResponse(TypedDict):
    data: List[Toolkit]


class ListToolkitToolsParams(TypedDict):
    access: NotRequired[str]
    """Only the tools with one of these accesses: a comma-separated list of `read`, `create`, `update`, `send` and `delete`."""
    group: NotRequired[str]
    """Only the tools of this group: a `key` from the toolkit's `groups`. A key the toolkit does not have answers an empty list."""
    recommended: NotRequired[bool]
    """`true` for only the recommended tools, `false` for only the others. `1` and `0` are accepted too."""
    deprecated: NotRequired[bool]
    """`false` hides the tools the app is retiring, `true` lists only them. Without it, every tool is listed. `1` and `0` are accepted too."""


class ListToolkitToolsResponse(TypedDict):
    data: List[Tool]


class ListWebhookDeliveriesResponse(TypedDict):
    data: List[WebhookDelivery]


class ListWebhookEndpointsResponse(TypedDict):
    data: List[WebhookEndpoint]
    available_events: List[str]
    """The event types this account can subscribe to."""
    limit: int
    """How many endpoints the account can have."""


class ListWebhookSubscriptionsParams(TypedDict):
    per_page: NotRequired[int]
    """How many per page."""


class ListWebhookSubscriptionsResponse(TypedDict):
    data: NotRequired[List[WebhookSubscription]]
    meta: NotRequired[PaginationMeta]


class ListYouTubeCategoriesParams(TypedDict):
    customer_integration: NotRequired[str]
    """The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`."""
    source_name: NotRequired[str]
    """The connected account's name (the connection's `source_name`). Required without `customer_integration`."""
    region_code: NotRequired[str]
    """Country, ISO 3166-1 alpha-2. Default `BR`."""
    hl: NotRequired[str]
    """Language of the titles, such as `pt-BR`."""


class ListYouTubeCategoriesResponse(TypedDict):
    categories: List[ListYouTubeCategoriesResponseCategoriesItem]


class ListYouTubeCategoriesResponseCategoriesItem(TypedDict):
    id: str
    title: str


class LlmChatCompletion(TypedDict):
    """The non-streamed response, in OpenAI's `chat.completion` format."""

    id: str
    object: Literal["chat.completion"]
    created: int
    model: str
    """The model that responded: `model`, or one of `models` if there was a fallback."""
    choices: List[LlmChatCompletionChoicesItem]
    usage: NotRequired[LlmUsage]


class LlmChatCompletionChoicesItem(TypedDict):
    index: NotRequired[int]
    message: NotRequired[LlmChatCompletionChoicesItemMessage]
    finish_reason: NotRequired[Optional[Literal["stop", "length", "tool_calls", "content_filter"]]]


class LlmChatCompletionChoicesItemMessage(TypedDict):
    role: NotRequired[Literal["assistant"]]
    content: NotRequired[Optional[str]]
    tool_calls: NotRequired[List[Dict[str, Any]]]


class LlmChatCompletionChunk(TypedDict):
    """A stream event, in OpenAI's `chat.completion.chunk` format."""

    id: str
    object: Literal["chat.completion.chunk"]
    created: int
    model: str
    choices: List[LlmChatCompletionChunkChoicesItem]
    usage: NotRequired[Optional[LlmUsage]]
    """Only in the last chunk, and only with `stream_options.include_usage`."""


class LlmChatCompletionChunkChoicesItem(TypedDict):
    index: NotRequired[int]
    delta: NotRequired[LlmChatCompletionChunkChoicesItemDelta]
    finish_reason: NotRequired[Optional[str]]


class LlmChatCompletionChunkChoicesItemDelta(TypedDict):
    role: NotRequired[str]
    content: NotRequired[Optional[str]]
    tool_calls: NotRequired[List[Dict[str, Any]]]


class LlmChatCompletionRequest(TypedDict):
    """The body of OpenAI's `POST /v1/chat/completions`. The fields below are the ones the gateway checks or handles; the body goes to the model exactly as sent."""

    model: str
    """The `id` of a model from `GET /llm/models`."""
    models: NotRequired[List[str]]
    """Fallback: up to 3 models from `GET /llm/models`, tried in order if `model` fails before the first token."""
    messages: List[LlmChatCompletionRequestMessagesItem]
    """The conversation, as in OpenAI. `role`: `system`, `developer`, `user`, `assistant`, or `tool`. `content`: text, or `text` and `image_url` parts."""
    max_tokens: NotRequired[int]
    """Required (or `max_completion_tokens`). Up to the account cap and the `max_output_tokens` of each model in the call."""
    max_completion_tokens: NotRequired[int]
    """The same as `max_tokens`, under OpenAI's new name. If you send both, both are checked."""
    stream: NotRequired[bool]
    stream_options: NotRequired[LlmChatCompletionRequestStreamOptions]
    temperature: NotRequired[float]
    stop: NotRequired[Union[str, List[str]]]
    tools: NotRequired[List[Dict[str, Any]]]
    """Functions the model can call, as in OpenAI, or the `mcp` tools `POST /llm/mcp/tools` returned (`LlmMcpTool`), never both in one call. A `function` tool comes back in `tool_calls` for you to run; an `mcp` tool is run by the gateway. Only on models with `supports_tools`: if a model in the call doesn't have it, the response is `400 llm_unsupported_field`."""
    mcp_authorization_token: NotRequired[Optional[str]]
    """With `mcp` tools: the token their MCP server asks for, sent to it as `Authorization: Bearer`. Never sent to the model. Not with `mcp_customer_integration`."""
    mcp_customer_integration: NotRequired[Optional[str]]
    """With `mcp` tools that `POST /llm/mcp/tools` returned for a `customer_integration`: the same uuid. Connect uses the token it stores for that connection, so you send none."""
    tool_choice: NotRequired[Union[str, Dict[str, Any]]]
    """`auto` or `none` on all models. With `mcp` tools, only `auto` or left out."""
    n: NotRequired[float]
    """Only `1`."""


class LlmChatCompletionRequestMessagesItem(TypedDict):
    role: Literal["system", "developer", "user", "assistant", "tool"]
    content: NotRequired[Optional[Union[str, List[Any]]]]
    tool_calls: NotRequired[List[Dict[str, Any]]]
    tool_call_id: NotRequired[str]


class LlmChatCompletionRequestStreamOptions(TypedDict):
    include_usage: NotRequired[bool]


class LlmError(TypedDict):
    """The OpenAI API error format. Branch on `error.code`."""

    error: LlmErrorError


class LlmErrorError(TypedDict):
    message: str
    type: Literal["invalid_request_error", "permission_error", "not_found_error", "rate_limit_error", "api_error"]
    code: str
    """`llm_not_enabled`, `llm_credential_missing`, `llm_provider_credential_invalid`, `llm_model_not_allowed`, `llm_max_tokens_required`, `llm_max_tokens_exceeded`, `llm_unsupported_field`, `llm_invalid_request`, `llm_mcp_tools_mixed`, `llm_mcp_server_mismatch`, `llm_mcp_url_not_allowed`, `llm_mcp_tool_choice_unsupported`, `llm_mcp_connection_server_mismatch`, `llm_mcp_round_limit`, `mcp_connection_not…"""
    window: NotRequired[Literal["second", "minute", "day"]]
    """Only with `too_many_requests`: the window that ran out."""
    limit: NotRequired[int]
    """Only with `too_many_requests`: how many calls that window allows."""
    retry_after: NotRequired[int]
    """Only with `too_many_requests`: seconds to wait before retrying. Same value as the `Retry-After` header."""


class LlmMcpTool(TypedDict):
    """A tool of an MCP server, as `POST /llm/mcp/tools` returns it and as `tools` of `POST /llm/chat/completions` takes it."""

    type: Literal["mcp"]
    server_url: str
    """The MCP server the tool runs on."""
    name: str
    description: NotRequired[str]
    parameters: NotRequired[Dict[str, Any]]
    """The JSON Schema of the tool's arguments."""


class LlmModel(TypedDict):
    id: str
    """The `model` value. Always `{provider}/{model}`."""
    object: Literal["model"]
    created: int
    """When the model entered the Connect catalog, in Unix seconds."""
    owned_by: Literal["openai", "anthropic", "meta"]
    """The provider."""
    context_window: int
    """Input and output tokens that fit in one call."""
    max_output_tokens: int
    """The largest `max_tokens` the model accepts."""
    supports_tools: bool
    """Whether the model handles `tools` and returns `tool_calls` in this API."""
    supports_vision: bool
    """Whether the model accepts `image_url` in messages."""
    pricing: LlmModelPricing
    """The price in dollars per 1 million tokens. Each call's cost is recorded with the price at that time."""


class LlmModelPricing(TypedDict):
    """The price in dollars per 1 million tokens. Each call's cost is recorded with the price at that time."""

    input_per_mtok: float
    output_per_mtok: float
    long_context: Optional[LlmModelPricingLongContext]
    """The long-prompt tier, when the provider charges more above an input size. A call with more than `above_input_tokens` input tokens is charged in full, input and output, at these prices. `null` when the model has a single price."""


class LlmModelPricingLongContext(TypedDict):
    """The long-prompt tier, when the provider charges more above an input size. A call with more than `above_input_tokens` input tokens is charged in full, input and output, at these prices. `null` when the model has a single price."""

    above_input_tokens: int
    input_per_mtok: float
    output_per_mtok: float


class LlmUsage(TypedDict):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class McpToolsError(TypedDict):
    message: str
    error_code: str
    """`llm_not_enabled`, `merchant_access_denied`, `customer_trial_ended`, `mcp_url_not_allowed`, `mcp_connection_not_found`, `mcp_integration_unsupported`, `mcp_connection_expired`, `mcp_server_unauthorized`, `mcp_server_timeout` or `mcp_server_error`. Branch on it, not on the message."""


class MediaMedia(TypedDict):
    uuid: str
    customer_uuid: str
    status: Literal["uploading", "ready"]
    """`uploading` while an upload in parts hasn't been completed; `ready` when the file is stored and has a `url`."""
    type: Optional[Literal["image", "video"]]
    """Read from the file. In an upload in parts, it only exists after part 1."""
    mime_type: Optional[Literal["image/jpeg", "image/png", "image/webp", "image/gif", "video/mp4", "video/quicktime"]]
    name: str
    """The name the file was uploaded with."""
    size_bytes: int
    url: Optional[str]
    """Where the file is read, until `expires_at`, on Connect's public domain. Only exists with `status` `ready`, and is the same on every read. Anyone with the link can read the file: treat it as a secret until you publish."""
    expires_at: Optional[str]
    """When the URL stops being valid and the file is deleted: 30 days after the media becomes ready."""
    upload: Optional[MediaMediaUpload]
    """The upload in parts that is still open. `null` for a single-request upload and after completion."""
    created_at: str


class MediaMediaUpload(TypedDict):
    """The upload in parts that is still open. `null` for a single-request upload and after completion."""

    part_size: int
    """Bytes per part. The last one carries the remainder."""
    parts: int
    """How many parts the file has, numbered from 1."""
    expires_at: str
    """Until when the upload can be completed. After that, the parts are discarded."""


class MerchantCredential(TypedDict):
    """The merchant's own OAuth app for an integration. The `client_secret` never leaves here."""

    integration: str
    """The integration slug: `facebook_ads`, `facebook`, `instagram_business`, `instagram`, or that of an OAuth toolkit."""
    client_id: str
    redirect_url: NotRequired[Optional[str]]
    """Callback on the merchant's domain, when registered. Null: Meta redirects straight to the `callback_url`."""
    scopes: NotRequired[Optional[List[str]]]
    """The permission list that replaces the default one. Null: the default applies."""
    callback_url: str
    """The address to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings")."""
    active_connections: int
    """Active connections issued by this app."""
    created_at: NotRequired[Optional[str]]
    updated_at: NotRequired[Optional[str]]


class MerchantLlmCredential(TypedDict):
    """Your API key at an LLM provider. The key never leaves here, only its last characters."""

    integration: Literal["openai", "anthropic", "meta"]
    """The provider."""
    api_key_hint: str
    """The key's last 4 characters, so you know which one is registered."""
    created_at: str
    updated_at: str


class MerchantLlmCredentialInput(TypedDict):
    api_key: str
    """Your API key at the provider (`openai`, `anthropic` or `meta`). Stored encrypted and never returned."""


class MerchantSettings(TypedDict):
    uuid: str
    name: str
    app_url: str
    redirect_url: str
    logo_url: Optional[str]
    trial_ends_at: Optional[str]
    """ISO-8601. Differs from `created_at`/`updated_at`, which come in `Y-m-d H:i:s` format."""
    is_paying: bool
    access_blocked_at: Optional[str]
    """When the account was blocked for pending payment. Null when it is not blocked."""
    plan: Literal["trial", "free", "paid", "internal", "blocked"]
    """The plan the account is on now. It follows the trial date and the payment, so it can change without any call of yours."""
    limits: MerchantSettingsLimits
    """The limits of the plan, with any exception agreed for the account. Null means no limit."""
    usage: MerchantSettingsUsage
    """What the account has connected right now, whatever the status. A free account above `limits` is refused with `free_plan_over_limit` until it removes connections."""
    created_at: str
    updated_at: str
    rate_limit_per_minute: NotRequired[str]
    """Absent when the account has no limits configuration. String, not number."""
    rate_limit_per_second: NotRequired[str]
    total_customers: int
    available_integrations: List[MerchantSettingsAvailableIntegrationsItem]
    """What the merchant's plan enables."""


class MerchantSettingsAvailableIntegrationsItem(TypedDict):
    name: str
    slug: str


class MerchantSettingsLimits(TypedDict):
    """The limits of the plan, with any exception agreed for the account. Null means no limit."""

    connections: Optional[int]
    """Accounts connected while not paying, removed ones included."""
    toolkits: Optional[int]
    """Toolkit accounts connected right now, active or expired."""
    history_days: Optional[int]
    """How many days back `start` and `comparison_start` of the metrics may go."""
    metrics_per_request: Optional[int]
    """How many items `metrics` may carry per request."""
    endpoints: Dict[str, MerchantSettingsLimitsEndpointsValue]
    """Endpoint limits per group (`metrics`, `llm`, `tools`, `posts_publish`, `posts_live`, `ads_write`, `ads_read`), each with `second`, `minute` and `day`. A row agreed for the account replaces these values."""


class MerchantSettingsLimitsEndpointsValue(TypedDict):
    second: NotRequired[Optional[int]]
    minute: NotRequired[Optional[int]]
    day: NotRequired[Optional[int]]


class MerchantSettingsUsage(TypedDict):
    """What the account has connected right now, whatever the status. A free account above `limits` is refused with `free_plan_over_limit` until it removes connections."""

    connections: int
    toolkits: int


class MerchantStats(TypedDict):
    customers: int
    """Customers in the account."""
    customer_integrations: int
    """Your customers' platform connections, in any status; toolkit connections are left out."""
    expired_customer_integrations: int
    """Your customers' platform connections with status `expired`: the customer needs to authorize the network again. Toolkit connections are left out."""
    posts: MerchantStatsPosts
    ads: MerchantStatsAds
    tools: MerchantStatsTools


class MerchantStatsAds(TypedDict):
    total: int
    """Ads Connect created, deleted ones included."""
    failed: int
    """Ad creations (`POST /ads`, `/ads/boost`, `/ads/{id}/duplicate`) that failed. An ad that failed doesn't exist in the account, so it doesn't count in `total`."""


class MerchantStatsPosts(TypedDict):
    total: int
    """Posts requested through the API, in any status."""
    published: int
    failed: int


class MerchantStatsTools(TypedDict):
    total: int
    """Tool executions of your customers, the same records `GET /merchants/tools/executions` lists, each counted by its `outcome`. `succeeded`, `failed` and `refused` add up to it."""
    succeeded: int
    """The app responded with a 2xx status."""
    failed: int
    """Every other execution: the app responded with an error or a redirect, didn't respond in time, the integration failed, or the arguments were refused."""
    refused: int
    """Refused with `tool_not_allowed`: the connection's `allowed_tools` didn't allow the tool, and nothing reached the app."""


class MessageError(TypedDict):
    message: str
    error_code: str
    """Stable identifier of the refusal. Every error response has one. Branch and translate on it, not on the message."""


class MetricDefinition(TypedDict):
    """A metric the platform offers. The first five fields are exactly a MetricRequestItem: copy them into `metrics[]` of `/metrics/get-data`. The rest describes the metric and can be ignored."""

    id: str
    """Generated on each response. Use it as the requested item's `id`, or generate your own."""
    reference_key: str
    component: str
    """The default format of this metric's result."""
    metrics: List[str]
    """The values the metric returns by default. Any key from `meta.setup.metrics` can replace them."""
    dimensions: List[Union[str, MetricDefinitionDimensionsItemVariant2]]
    """The default breakdown. Tables bring `{"field": ...}` objects; send them as they came. Any key from `meta.setup.dimensions` can replace them."""
    recommended: bool
    """Whether this is one of the main metrics of the platform, the ones `recommended=true` returns."""
    references: MetricDefinitionReferences
    """How the metric presents itself to a person, in the requested language."""


class MetricDefinitionDimensionsItemVariant2(TypedDict):
    field: str


class MetricDefinitionReferences(TypedDict):
    """How the metric presents itself to a person, in the requested language."""

    title: NotRequired[Optional[str]]
    description: NotRequired[Optional[str]]
    tags: NotRequired[Dict[str, Any]]


class MetricDefinitionsSetup(TypedDict):
    """Everything the platform accepts in `metrics` and `dimensions`, keyed by the value to send. `label` is the readable name, in the requested language."""

    metrics: Dict[str, MetricDefinitionsSetupMetricsValue]
    dimensions: Dict[str, MetricDefinitionsSetupDimensionsValue]


class MetricDefinitionsSetupDimensionsValue(TypedDict):
    label: NotRequired[str]


class MetricDefinitionsSetupMetricsValue(TypedDict):
    label: NotRequired[str]


class MetricFailure(TypedDict):
    """Replaces the result of a metric that failed on its own. The request stays 200: the other metrics in the batch come normally."""

    message: str
    type: Literal["invalid_metrics_combination", "no_data_in_period", "internal_error", "expired_token"]


class MetricRequestItem(TypedDict):
    id: str
    """**Must be a uuid.** It's the key under which the result comes back, so generate one per requested metric."""
    reference_key: str
    """The metric's identifier on the platform, such as `ig:story_replies`. Find the available ones in Connect Explorer."""
    component: str
    """Result format. Determines the shape of the returned value."""
    metrics: List[str]
    """The values requested within that metric."""
    dimensions: NotRequired[List[str]]
    """Result breakdown."""
    entity_id: NotRequired[str]
    entity_type: NotRequired[str]


class MetricsRequest(TypedDict):
    customer_integration: str
    """The connection to read. `uuid` from `/customers/settings`."""
    start: str
    """Must be less than or equal to `end`."""
    end: str
    comparison_start: NotRequired[str]
    """Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`."""
    comparison_end: NotRequired[str]
    """End of the comparison period. Send it together with `comparison_start`."""
    client_timezone: NotRequired[str]
    """Timezone identifier, such as `America/Sao_Paulo`."""
    metrics: List[MetricRequestItem]
    """Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests."""


class MetricsValidationError(TypedDict):
    """The other 422 envelope, used by the metrics endpoints' refusals."""

    message: str
    error_code: str
    """Stable identifier of the refusal: `validation_error`, `integration_expired` (expired connection), `integration_revoked` (revoked connection), `trial_history_limit`, `trial_metrics_limit` and, on the async request, `metrics_webhook_not_configured` or `metrics_webhook_not_registered`."""
    extra: NotRequired[Optional[Dict[str, Any]]]
    """Context of the refusal. For an expired connection, carries `integration_status`."""
    integration_status: NotRequired[str]
    """Only on `integration_revoked`: the connection's status."""
    plan: NotRequired[Literal["trial", "free"]]
    """Only on `trial_history_limit` and `trial_metrics_limit`: the plan whose limit refused the request."""
    max_history_days: NotRequired[int]
    """Only on `trial_history_limit`: how many days back the plan reads."""
    oldest_start: NotRequired[str]
    """Only on `trial_history_limit`: the oldest `start` accepted."""
    max_metrics: NotRequired[int]
    """Only on `trial_metrics_limit`: how many `metrics` items are accepted per request."""


class OpenMediaUploadParams(TypedDict):
    file_name: str
    size: int
    """The exact file size, in bytes."""


class OpenMediaUploadResponse(TypedDict):
    media: MediaMedia


class Page(TypedDict):
    """A Facebook Page the token manages. The `id` is an ad's `creative.page_id`."""

    id: NotRequired[str]
    name: NotRequired[Optional[str]]
    picture_url: NotRequired[Optional[str]]
    can_post: NotRequired[bool]
    """Whether the token can post as this Page."""
    instagram_account_id: NotRequired[Optional[str]]
    """The Instagram account linked to this Page, when there is one. It's the `creative.instagram_account_id`."""


class PatchCustomerParams(TypedDict):
    name: str


class PatchCustomerResponse(TypedDict):
    customer: Customer


class PatchWebhookSubscriptionParams(TypedDict):
    url: NotRequired[str]
    """`https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account."""
    events: NotRequired[List[Literal["customer_integration.status_updated", "customer_integration.deleted", "oauth_started", "oauth_saved", "session_completed"]]]
    """Which events this address receives."""
    is_active: NotRequired[bool]
    """An inactive registration still exists and stops receiving."""


class PatchWebhookSubscriptionResponse(TypedDict):
    webhook_subscription: NotRequired[WebhookSubscription]


class Pixel(TypedDict):
    """A pixel of the ad account. The `id` goes in an ad set's `adset.facebook_ads.promoted_object.pixel_id`."""

    id: NotRequired[str]
    name: NotRequired[Optional[str]]
    last_fired_at: NotRequired[Optional[str]]
    created_at: NotRequired[Optional[str]]
    is_unavailable: NotRequired[bool]


class PixelEvent(TypedDict):
    """An event the pixel recorded in the last 90 days, with the period's count."""

    event_name: NotRequired[Optional[str]]
    count: NotRequired[Optional[int]]


class PlanLimitError(TypedDict):
    message: str
    error_code: str
    """Stable identifier of the refusal: `merchant_access_denied`, `free_plan_over_limit`, `trial_connection_limit`, `free_connection_limit`, `toolkit_connection_limit` or `trial_account_in_use`."""
    limit: NotRequired[int]
    """Only on `trial_connection_limit`, `free_connection_limit` and `toolkit_connection_limit`: how many connections or toolkit accounts the plan allows."""
    active: NotRequired[int]
    """Only on `free_connection_limit`: the accounts that hold a slot."""


class Post(TypedDict):
    """Organic content an ad can boost. Both sources arrive in the same shape, but **only a `source: instagram` post can go in `creative.source_post_id`**."""

    id: NotRequired[str]
    source: NotRequired[Literal["instagram", "facebook"]]
    type: NotRequired[Optional[str]]
    """`image`, `video`, `carousel_album`, … as the integration classifies it."""
    caption: NotRequired[Optional[str]]
    permalink: NotRequired[Optional[str]]
    thumbnail_url: NotRequired[Optional[str]]
    published_at: NotRequired[Optional[str]]


class PostsCreateRequest(TypedDict):
    """Sem `customer_integration` na query, `integration_slug` e `source_name` são obrigatórios. Com ele, não mande nenhum dos dois."""

    integration_slug: NotRequired[Literal["instagram", "instagram_business", "facebook", "threads", "linkedin", "linkedin_personal", "pinterest", "youtube", "tiktok", "tiktok_business", "google_my_business"]]
    source_name: NotRequired[str]
    source_id: NotRequired[Optional[str]]
    """Disambiguates the account when it's connected and active under more than one login of the network (e.g. `instagram` and `instagram_business`). Without it, that case is refused with `integration_ambiguous`."""
    external_reference: str
    """The post's id in your system."""
    format: Literal["feed", "reels", "story", "shorts", "photo"]
    caption: NotRequired[Optional[str]]
    """Per-network limit above. Stories carry no caption."""
    media: NotRequired[List[PostsCreateRequestMediaItem]]
    """Required, except for text feed posts on Facebook, Threads, LinkedIn and Google Business Profile."""
    instagram: NotRequired[PostsCreateRequestInstagram]
    """Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`."""
    facebook: NotRequired[PostsCreateRequestFacebook]
    """Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video)."""
    threads: NotRequired[PostsCreateRequestThreads]
    """Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment`…"""
    linkedin: NotRequired[PostsCreateRequestLinkedin]
    """LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the…"""
    pinterest: NotRequired[PostsCreateRequestPinterest]
    """Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`."""
    youtube: NotRequired[PostsCreateRequestYoutube]
    """YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks."""
    tiktok: NotRequired[PostsCreateRequestTiktok]
    """TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent."""
    google_my_business: NotRequired[PostsCreateRequestGoogleMyBusiness]
    """Google Business Profile options. The fields depend on `topic_type`."""


class PostsCreateRequestFacebook(TypedDict):
    """Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video)."""

    link: NotRequired[str]
    title: NotRequired[str]
    cover_url: NotRequired[str]
    is_ai_generated: NotRequired[bool]
    """Shows the AI info label on the reel, or on the videos of a story. Reels and story only."""
    call_to_action: NotRequired[Literal["LEARN_MORE", "SIGN_UP", "DOWNLOAD", "BOOK_TRAVEL", "WATCH_MORE"]]
    """Button of a link post. It opens `link`, which is required. Feed only."""
    link_cards: NotRequired[List[PostsCreateRequestFacebookLinkCardsItem]]
    """Carousel of links, in order. It does not go with media, `link` or `call_to_action`. Feed only."""
    targeting: NotRequired[PostsCreateRequestFacebookTargeting]
    """Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only."""


class PostsCreateRequestFacebookLinkCardsItem(TypedDict):
    link: str
    image_url: str
    """Public https URL of the card image. Square, from 458 x 458 pixels, looks best."""
    title: NotRequired[str]
    """The network usually cuts it after 35 characters."""


class PostsCreateRequestFacebookTargeting(TypedDict):
    """Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only."""

    countries: NotRequired[List[str]]
    """ISO 3166-1 alpha-2 codes, such as BR."""
    age_min: NotRequired[int]


class PostsCreateRequestGoogleMyBusiness(TypedDict):
    """Google Business Profile options. The fields depend on `topic_type`."""

    topic_type: NotRequired[Literal["STANDARD", "EVENT", "OFFER"]]
    """`STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused."""
    language_code: NotRequired[str]
    """BCP 47 tag of the text, such as `pt-BR`."""
    title: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there."""
    start_date: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there. `Y-m-d`."""
    start_time: NotRequired[str]
    """`EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day."""
    end_date: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start."""
    end_time: NotRequired[str]
    """`EVENT` and `OFFER` only. `H:i`, with `start_time`."""
    coupon_code: NotRequired[str]
    """`OFFER` only."""
    redeem_online_url: NotRequired[str]
    """`OFFER` only. Where the offer is redeemed."""
    terms_conditions: NotRequired[str]
    """`OFFER` only."""
    cta_type: NotRequired[Literal["BOOK", "ORDER", "SHOP", "LEARN_MORE", "SIGN_UP", "CALL"]]
    """`STANDARD` and `EVENT` only. The button, with `cta_url`; `CALL` dials the phone of the profile and takes no `cta_url`."""
    cta_url: NotRequired[str]
    """`STANDARD` and `EVENT` only. Where the button leads, with every `cta_type` but `CALL`."""


class PostsCreateRequestInstagram(TypedDict):
    """Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`."""

    collaborators: NotRequired[List[str]]
    location_id: NotRequired[str]
    share_to_feed: NotRequired[bool]
    cover_url: NotRequired[str]
    audio_id: NotRequired[str]
    """Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound."""
    audio_volume: NotRequired[int]
    video_volume: NotRequired[int]
    trial_graduation_strategy: NotRequired[Literal["MANUAL", "SS_PERFORMANCE"]]
    first_comment: NotRequired[str]
    comments_disabled: NotRequired[bool]
    is_ai_generated: NotRequired[bool]
    """Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item."""


class PostsCreateRequestLinkedin(TypedDict):
    """LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the ones the post has."""

    title: NotRequired[str]
    cover_url: NotRequired[str]
    """The cover of the video. If LinkedIn does not take it, the video goes out with the frame LinkedIn picks."""
    poll: NotRequired[PostsCreateRequestLinkedinPoll]
    first_comment: NotRequired[str]
    """Published by the account right after the post. A failure does not fail the post."""
    comments_disabled: NotRequired[bool]
    """Closes the comments right after the post is published. A failure does not fail the post."""


class PostsCreateRequestLinkedinPoll(TypedDict):
    question: str
    options: List[str]
    duration: Literal["ONE_DAY", "THREE_DAYS", "SEVEN_DAYS", "FOURTEEN_DAYS"]


class PostsCreateRequestMediaItem(TypedDict):
    type: Literal["image", "video", "document"]
    url: str
    """`https://`, public, downloadable by the network."""
    alt_text: NotRequired[Optional[str]]
    user_tags: NotRequired[Optional[List[PostsCreateRequestMediaItemUserTagsItem]]]
    """Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags."""


class PostsCreateRequestMediaItemUserTagsItem(TypedDict):
    username: str
    """Without `@`. Letters, numbers, periods, and underscores."""
    x: NotRequired[float]
    y: NotRequired[float]


class PostsCreateRequestPinterest(TypedDict):
    """Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`."""

    board_id: NotRequired[str]
    board_section_id: NotRequired[str]
    title: NotRequired[str]
    link: NotRequired[str]
    cover_url: NotRequired[str]
    is_ai_generated: NotRequired[bool]
    """Declares to Pinterest that the content was generated or modified with AI."""


class PostsCreateRequestThreads(TypedDict):
    """Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment` and `text_attachment` go on a text post only, and not together."""

    reply_control: NotRequired[Literal["everyone", "accounts_you_follow", "mentioned_only", "parent_post_author_only", "followers_only"]]
    link_attachment: NotRequired[str]
    topic_tag: NotRequired[str]
    """No periods and no `&`."""
    first_comment: NotRequired[str]
    is_ghost_post: NotRequired[bool]
    """Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`."""
    is_made_with_ai: NotRequired[bool]
    """Shows the AI-generated label on the post. Not on a ghost post."""
    enable_reply_approvals: NotRequired[bool]
    """Replies wait for the account's approval before they show. Not on a ghost post."""
    is_spoiler_media: NotRequired[bool]
    """Hides the image, video or every carousel item behind a spoiler. Needs media."""
    allowlisted_country_codes: NotRequired[List[str]]
    """Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post."""
    text_entities: NotRequired[List[PostsCreateRequestThreadsTextEntitiesItem]]
    """Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap."""
    poll_attachment: NotRequired[PostsCreateRequestThreadsPollAttachment]
    """A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post."""
    text_attachment: NotRequired[PostsCreateRequestThreadsTextAttachment]
    """Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`."""


class PostsCreateRequestThreadsPollAttachment(TypedDict):
    """A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post."""

    option_a: str
    option_b: str
    option_c: NotRequired[str]
    option_d: NotRequired[str]


class PostsCreateRequestThreadsTextAttachment(TypedDict):
    """Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`."""

    plaintext: str
    link_attachment_url: NotRequired[str]


class PostsCreateRequestThreadsTextEntitiesItem(TypedDict):
    entity_type: NotRequired[Literal["SPOILER"]]
    offset: int
    length: int


class PostsCreateRequestTiktok(TypedDict):
    """TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent."""

    privacy_level: NotRequired[Literal["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"]]
    """Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`."""
    disable_comment: NotRequired[bool]
    disable_duet: NotRequired[bool]
    """Video only."""
    disable_stitch: NotRequired[bool]
    """Video only."""
    brand_content: NotRequired[bool]
    """Branded content, for a third party. Cannot be `SELF_ONLY`."""
    brand_organic: NotRequired[bool]
    """Content of the account's own brand."""
    ai_generated: NotRequired[bool]
    """AI-generated content: TikTok labels the post as such. Video and photo."""
    title: NotRequired[str]
    """`photo` only."""
    cover_timestamp_ms: NotRequired[int]
    """Video only. The cover frame, in milliseconds."""
    cover_url: NotRequired[str]
    """Video on `tiktok_business` only. Cover image."""
    auto_add_music: NotRequired[bool]
    """`photo` only."""
    photo_cover_index: NotRequired[int]
    """`photo` only. Position of the cover image in `media`."""
    music_sound_id: NotRequired[str]
    """Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`."""
    music_sound_volume: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`."""
    original_sound_volume: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`."""
    music_sound_start: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds."""
    music_sound_end: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`."""


class PostsCreateRequestYoutube(TypedDict):
    """YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks."""

    title: NotRequired[str]
    """No `<` and `>`."""
    privacy_status: NotRequired[Literal["public", "unlisted", "private"]]
    category_id: NotRequired[str]
    tags: NotRequired[List[str]]
    made_for_kids: NotRequired[bool]
    notify_subscribers: NotRequired[bool]
    cover_url: NotRequired[str]
    contains_synthetic_media: NotRequired[bool]
    """Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video."""
    license: NotRequired[Literal["youtube", "creativeCommon"]]
    """Without it, YouTube uses the standard license (`youtube`)."""
    embeddable: NotRequired[bool]
    """Whether other sites may embed the video. YouTube defaults to true."""
    public_stats_viewable: NotRequired[bool]
    """Whether anyone sees the extended statistics of the video. YouTube defaults to true."""
    has_paid_product_placement: NotRequired[bool]
    """Declares a paid promotion in the video."""
    default_language: NotRequired[str]
    """BCP-47 code of the language of `title` and `caption`, such as `pt-BR`. Required with `localizations`."""
    recording_date: NotRequired[str]
    """`Y-m-d`."""
    localizations: NotRequired[Dict[str, PostsCreateRequestYoutubeLocalizationsValue]]
    """Title and description in other languages, keyed by the BCP-47 code. The `default_language` is not one of them."""


class PostsCreateRequestYoutubeLocalizationsValue(TypedDict):
    title: str
    """No `<` and `>`."""
    description: NotRequired[str]
    """Up to 5000 bytes, no `<` and `>`."""


class PostsError(TypedDict):
    """The posts module's business refusals. Branch on `error_code`."""

    message: str
    error_code: str
    """`idempotency_key_reused`, `integration_not_found`, `integration_ambiguous` (more than one active connection with that name: use `customer_integration`), `integration_inactive`, `carousel_tags_not_supported`, `comments_disabled_not_supported` (`linkedin.comments_disabled` on a `linkedin_personal` connection), `audio_search_not_supported` (audio search on an `instagram` connection), `post_in_progre…"""
    post_uuid: NotRequired[str]
    """Only on `409`: the post that already holds that `external_reference` in the account."""


class PostsMedia(TypedDict):
    position: int
    type: Literal["image", "video", "document"]
    url: str
    alt_text: Optional[str]
    user_tags: Optional[List[PostsMediaUserTagsItem]]
    """Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags."""
    publishing: Optional[PostsPublishing]


class PostsMediaUserTagsItem(TypedDict):
    username: str
    """Without `@`. Letters, numbers, periods, and underscores."""
    x: NotRequired[float]
    y: NotRequired[float]


class PostsPinterestBoard(TypedDict):
    id: str
    name: str
    description: Optional[str]
    privacy: Optional[str]


class PostsPost(TypedDict):
    uuid: str
    customer_uuid: NotRequired[Optional[str]]
    """The customer that owns the post."""
    external_reference: str
    integration_slug: str
    """The integration of the connection that published. By name, `instagram` and `instagram_business` are the same network: the active connection found is used."""
    source_id: str
    source_name: str
    format: Literal["feed", "reels", "story", "shorts", "photo"]
    caption: Optional[str]
    status: Literal["created", "publishing", "published", "failed"]
    permalink: Optional[str]
    publishing: Optional[PostsPublishing]
    media: List[PostsMedia]
    instagram: NotRequired[Optional[PostsPostInstagram]]
    """Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`."""
    facebook: NotRequired[Optional[PostsPostFacebook]]
    """Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video)."""
    threads: NotRequired[Optional[PostsPostThreads]]
    """Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment`…"""
    linkedin: NotRequired[Optional[PostsPostLinkedin]]
    """LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the…"""
    pinterest: NotRequired[Optional[PostsPostPinterest]]
    """Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`."""
    youtube: NotRequired[Optional[PostsPostYoutube]]
    """YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks."""
    created_at: str
    """`Y-m-d H:i:s`."""
    tiktok: NotRequired[Optional[PostsPostTiktok]]
    """TikTok options sent on creation, without the empty fields."""
    google_my_business: NotRequired[Optional[PostsPostGoogleMyBusiness]]
    """Google Business Profile options sent on creation, without the empty fields."""


class PostsPostFacebook(TypedDict):
    """Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video)."""

    link: NotRequired[str]
    title: NotRequired[str]
    cover_url: NotRequired[str]
    is_ai_generated: NotRequired[bool]
    """Shows the AI info label on the reel, or on the videos of a story. Reels and story only."""
    call_to_action: NotRequired[Literal["LEARN_MORE", "SIGN_UP", "DOWNLOAD", "BOOK_TRAVEL", "WATCH_MORE"]]
    """Button of a link post. It opens `link`, which is required. Feed only."""
    link_cards: NotRequired[List[PostsPostFacebookLinkCardsItem]]
    """Carousel of links, in order. It does not go with media, `link` or `call_to_action`. Feed only."""
    targeting: NotRequired[PostsPostFacebookTargeting]
    """Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only."""


class PostsPostFacebookLinkCardsItem(TypedDict):
    link: str
    image_url: str
    """Public https URL of the card image. Square, from 458 x 458 pixels, looks best."""
    title: NotRequired[str]
    """The network usually cuts it after 35 characters."""


class PostsPostFacebookTargeting(TypedDict):
    """Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only."""

    countries: NotRequired[List[str]]
    """ISO 3166-1 alpha-2 codes, such as BR."""
    age_min: NotRequired[int]


class PostsPostGoogleMyBusiness(TypedDict):
    """Google Business Profile options sent on creation, without the empty fields."""

    topic_type: NotRequired[Literal["STANDARD", "EVENT", "OFFER"]]
    """`STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused."""
    language_code: NotRequired[str]
    """BCP 47 tag of the text, such as `pt-BR`."""
    title: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there."""
    start_date: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there. `Y-m-d`."""
    start_time: NotRequired[str]
    """`EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day."""
    end_date: NotRequired[str]
    """`EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start."""
    end_time: NotRequired[str]
    """`EVENT` and `OFFER` only. `H:i`, with `start_time`."""
    coupon_code: NotRequired[str]
    """`OFFER` only."""
    redeem_online_url: NotRequired[str]
    """`OFFER` only. Where the offer is redeemed."""
    terms_conditions: NotRequired[str]
    """`OFFER` only."""
    cta_type: NotRequired[Literal["BOOK", "ORDER", "SHOP", "LEARN_MORE", "SIGN_UP", "CALL"]]
    """`STANDARD` and `EVENT` only. The button, with `cta_url`; `CALL` dials the phone of the profile and takes no `cta_url`."""
    cta_url: NotRequired[str]
    """`STANDARD` and `EVENT` only. Where the button leads, with every `cta_type` but `CALL`."""


class PostsPostInstagram(TypedDict):
    """Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`."""

    collaborators: NotRequired[List[str]]
    location_id: NotRequired[str]
    share_to_feed: NotRequired[bool]
    cover_url: NotRequired[str]
    audio_id: NotRequired[str]
    """Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound."""
    audio_volume: NotRequired[int]
    video_volume: NotRequired[int]
    trial_graduation_strategy: NotRequired[Literal["MANUAL", "SS_PERFORMANCE"]]
    first_comment: NotRequired[str]
    comments_disabled: NotRequired[bool]
    is_ai_generated: NotRequired[bool]
    """Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item."""


class PostsPostLinkedin(TypedDict):
    """LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the ones the post has."""

    title: NotRequired[str]
    cover_url: NotRequired[str]
    """The cover of the video. If LinkedIn does not take it, the video goes out with the frame LinkedIn picks."""
    poll: NotRequired[PostsPostLinkedinPoll]
    first_comment: NotRequired[str]
    """Published by the account right after the post. A failure does not fail the post."""
    comments_disabled: NotRequired[bool]
    """Closes the comments right after the post is published. A failure does not fail the post."""


class PostsPostLinkedinPoll(TypedDict):
    question: str
    options: List[str]
    duration: Literal["ONE_DAY", "THREE_DAYS", "SEVEN_DAYS", "FOURTEEN_DAYS"]


class PostsPostPinterest(TypedDict):
    """Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`."""

    board_id: NotRequired[str]
    board_section_id: NotRequired[str]
    title: NotRequired[str]
    link: NotRequired[str]
    cover_url: NotRequired[str]
    is_ai_generated: NotRequired[bool]
    """Declares to Pinterest that the content was generated or modified with AI."""


class PostsPostThreads(TypedDict):
    """Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment` and `text_attachment` go on a text post only, and not together."""

    reply_control: NotRequired[Literal["everyone", "accounts_you_follow", "mentioned_only", "parent_post_author_only", "followers_only"]]
    link_attachment: NotRequired[str]
    topic_tag: NotRequired[str]
    """No periods and no `&`."""
    first_comment: NotRequired[str]
    is_ghost_post: NotRequired[bool]
    """Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`."""
    is_made_with_ai: NotRequired[bool]
    """Shows the AI-generated label on the post. Not on a ghost post."""
    enable_reply_approvals: NotRequired[bool]
    """Replies wait for the account's approval before they show. Not on a ghost post."""
    is_spoiler_media: NotRequired[bool]
    """Hides the image, video or every carousel item behind a spoiler. Needs media."""
    allowlisted_country_codes: NotRequired[List[str]]
    """Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post."""
    text_entities: NotRequired[List[PostsPostThreadsTextEntitiesItem]]
    """Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap."""
    poll_attachment: NotRequired[PostsPostThreadsPollAttachment]
    """A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post."""
    text_attachment: NotRequired[PostsPostThreadsTextAttachment]
    """Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`."""


class PostsPostThreadsPollAttachment(TypedDict):
    """A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post."""

    option_a: str
    option_b: str
    option_c: NotRequired[str]
    option_d: NotRequired[str]


class PostsPostThreadsTextAttachment(TypedDict):
    """Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`."""

    plaintext: str
    link_attachment_url: NotRequired[str]


class PostsPostThreadsTextEntitiesItem(TypedDict):
    entity_type: NotRequired[Literal["SPOILER"]]
    offset: int
    length: int


class PostsPostTiktok(TypedDict):
    """TikTok options sent on creation, without the empty fields."""

    privacy_level: NotRequired[Literal["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"]]
    """Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`."""
    disable_comment: NotRequired[bool]
    disable_duet: NotRequired[bool]
    """Video only."""
    disable_stitch: NotRequired[bool]
    """Video only."""
    brand_content: NotRequired[bool]
    """Branded content, for a third party. Cannot be `SELF_ONLY`."""
    brand_organic: NotRequired[bool]
    """Content of the account's own brand."""
    ai_generated: NotRequired[bool]
    """AI-generated content: TikTok labels the post as such. Video and photo."""
    title: NotRequired[str]
    """`photo` only."""
    cover_timestamp_ms: NotRequired[int]
    """Video only. The cover frame, in milliseconds."""
    cover_url: NotRequired[str]
    """Video on `tiktok_business` only. Cover image."""
    auto_add_music: NotRequired[bool]
    """`photo` only."""
    photo_cover_index: NotRequired[int]
    """`photo` only. Position of the cover image in `media`."""
    music_sound_id: NotRequired[str]
    """Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`."""
    music_sound_volume: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`."""
    original_sound_volume: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`."""
    music_sound_start: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds."""
    music_sound_end: NotRequired[int]
    """Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`."""


class PostsPostYoutube(TypedDict):
    """YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks."""

    title: NotRequired[str]
    """No `<` and `>`."""
    privacy_status: NotRequired[Literal["public", "unlisted", "private"]]
    category_id: NotRequired[str]
    tags: NotRequired[List[str]]
    made_for_kids: NotRequired[bool]
    notify_subscribers: NotRequired[bool]
    cover_url: NotRequired[str]
    contains_synthetic_media: NotRequired[bool]
    """Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video."""
    license: NotRequired[Literal["youtube", "creativeCommon"]]
    """Without it, YouTube uses the standard license (`youtube`)."""
    embeddable: NotRequired[bool]
    """Whether other sites may embed the video. YouTube defaults to true."""
    public_stats_viewable: NotRequired[bool]
    """Whether anyone sees the extended statistics of the video. YouTube defaults to true."""
    has_paid_product_placement: NotRequired[bool]
    """Declares a paid promotion in the video."""
    default_language: NotRequired[str]
    """BCP-47 code of the language of `title` and `caption`, such as `pt-BR`. Required with `localizations`."""
    recording_date: NotRequired[str]
    """`Y-m-d`."""
    localizations: NotRequired[Dict[str, PostsPostYoutubeLocalizationsValue]]
    """Title and description in other languages, keyed by the BCP-47 code. The `default_language` is not one of them."""


class PostsPostYoutubeLocalizationsValue(TypedDict):
    title: str
    """No `<` and `>`."""
    description: NotRequired[str]
    """Up to 5000 bytes, no `<` and `>`."""


class PostsPublishing(TypedDict):
    """The publishing state. `error` is filled in when it failed."""

    status: Literal["pending", "processing", "ready", "publishing", "published", "partially_published", "failed"]
    external_id: Optional[str]
    """The id the network gave the post or the media."""
    error: Optional[PostsPublishingError]
    published_at: NotRequired[Optional[str]]
    """Post only. `Y-m-d H:i:s`."""


class PostsPublishingError(TypedDict):
    code: str
    message: Optional[str]


class RateLimitError(TypedDict):
    message: str
    error_code: Literal["too_many_requests"]
    window: Literal["second", "minute", "day"]
    """The window that ran out."""
    limit: int
    """How many calls that window allows."""
    retry_after: int
    """Seconds to wait before retrying. Same value as the `Retry-After` header."""


class RedeliverWebhookDeliveryResponse(TypedDict):
    webhook_delivery: WebhookDelivery


class ReplaceMerchantCredentialParamsBodyVariant1(TypedDict):
    client_id: str
    """Your app's client id (for Meta, the App ID; for `instagram`, the Instagram app's)."""
    client_secret: str
    """Your app's client secret (for Meta, the App Secret; for `instagram`, the Instagram app's). Stored encrypted and never returned."""
    redirect_url: NotRequired[Optional[str]]
    """Only if you prefer to receive the callback on your domain and redirect from there to the `callback_url`, with the query intact. Must be `https` and registered in your app. If blank, the provider redirects straight to the `callback_url`."""
    scopes: NotRequired[Optional[List[str]]]
    """Replaces the entire list of permissions requested at consent, including publishing ones. If blank, the default list applies."""


class ReplaceMerchantCredentialResponse(TypedDict):
    credential: NotRequired[Union[MerchantCredential, MerchantLlmCredential]]
    invalidated_connections: NotRequired[int]
    """How many active connections issued by the previous app were marked `expired`."""


class ResourceLimit(TypedDict):
    name: Literal["integration_count", "same_type_integration", "same_integration_across_customers", "available_integrations"]
    value: Union[int, List[str]]
    """An integer for the first three; an array of slugs for `available_integrations`."""


class RotateWebhookEndpointSecretResponse(TypedDict):
    webhook_endpoint: WebhookEndpoint


class SearchAdsTargetingParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    type: Literal["interest", "geo", "behavior", "language"]
    """Meta Ads: `interest`, `geo`, `behavior`. Google Ads and TikTok Ads: `geo`, `language`. ChatGPT Ads: `geo` (regions and markets, for `ad.chatgpt_ads` campaign `location_ids`). LinkedIn Ads: `geo`. Pinterest Ads: `geo` (regions like `US-CA`), `interest`, `language`."""
    q: NotRequired[str]
    """Required for `interest` and `geo`."""
    country_code: NotRequired[str]
    """Only takes effect on `geo`. LinkedIn Ads has no country filter and refuses it (`422`)."""
    limit: NotRequired[int]
    refresh: NotRequired[bool]
    """Bypasses the cache and fetches from the integration."""


class SearchAdsTargetingResponse(TypedDict):
    data: List[TargetingResult]
    meta: DiscoveryListMeta


class ShowAdsVideoParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class ShowAdsVideoResponse(TypedDict):
    data: ShowAdsVideoResponseData


class ShowAdsVideoResponseData(TypedDict):
    id: str
    status: Literal["processing", "ready", "failed"]
    thumbnail_url: Optional[str]


class ShowGoogleAdsVideoParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class ShowGoogleAdsVideoResponse(TypedDict):
    data: ShowGoogleAdsVideoResponseData


class ShowGoogleAdsVideoResponseData(TypedDict):
    id: str
    status: Literal["processing", "ready", "failed"]
    thumbnail_url: Optional[str]
    asset_id: NotRequired[Optional[str]]
    video_id: NotRequired[Optional[str]]
    """The YouTube video id."""


class ShowLinkedInAdsVideoParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class ShowLinkedInAdsVideoResponse(TypedDict):
    data: ShowLinkedInAdsVideoResponseData


class ShowLinkedInAdsVideoResponseData(TypedDict):
    id: str
    video_urn: NotRequired[str]
    status: Literal["processing", "ready", "failed"]
    thumbnail_url: Optional[str]


class ShowMediaResponse(TypedDict):
    media: MediaMedia


class ShowMediaUploadResponse(TypedDict):
    media: MediaMedia
    received_parts: List[int]


class ShowPinterestAdsVideoParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class ShowPinterestAdsVideoResponse(TypedDict):
    data: ShowPinterestAdsVideoResponseData


class ShowPinterestAdsVideoResponseData(TypedDict):
    id: str
    status: Literal["processing", "ready", "failed"]
    thumbnail_url: Optional[str]


class ShowPostResponse(TypedDict):
    post: PostsPost


class ShowTikTokAdsVideoParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""


class ShowTikTokAdsVideoResponse(TypedDict):
    data: ShowTikTokAdsVideoResponseData


class ShowTikTokAdsVideoResponseData(TypedDict):
    id: str
    status: Literal["processing", "ready", "failed"]
    thumbnail_url: Optional[str]


class SuccessMessage(TypedDict):
    success: bool
    message: str


class TargetingResult(TypedDict):
    """A targeting search result, in the same shape for all three types: the integration responds in three different formats and identifies places by `key` instead of `id`."""

    id: NotRequired[str]
    """The id the targeting expects. For geo, it's the integration's `key`."""
    name: NotRequired[Optional[str]]
    type: NotRequired[Literal["interest", "geo", "behavior", "language"]]
    """The search type that produced the result."""
    subtype: NotRequired[Optional[str]]
    """Only in geo: `country`, `region`, `city`, `neighborhood`, `zip`. Without it the result isn't usable, because each goes in a different field."""
    path: NotRequired[List[str]]
    """The category hierarchy, from most general to most specific. Empty in geo."""
    description: NotRequired[Optional[str]]
    country_code: NotRequired[Optional[str]]
    """Geo only."""
    audience_size: NotRequired[Optional[TargetingResultAudienceSize]]
    """The range the integration estimates. It's a range, not a number, and geo doesn't have one."""


class TargetingResultAudienceSize(TypedDict):
    """The range the integration estimates. It's a range, not a number, and geo doesn't have one."""

    lower: NotRequired[Optional[int]]
    upper: NotRequired[Optional[int]]


class TestWebhookEndpointResponse(TypedDict):
    webhook_delivery: WebhookDelivery


class Tool(TypedDict):
    slug: str
    """Global, already with the toolkit prefix."""
    toolkit_slug: str
    name: str
    """In the language of `Accept-Language`, like the `description` and the descriptions inside `input` and `output`."""
    description: str
    """What the tool does and what the app expects, written for an agent to pick the right tool."""
    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]
    """The call's verb in the app. What the tool does to the account is in `access`: a search by `POST` reads."""
    group: Optional[ToolGroup]
    """The group of the toolkit the tool belongs to, one of the toolkit's `groups`. `null` in a toolkit without groups."""
    access: Optional[Literal["read", "create", "update", "send", "delete"]]
    """What the tool does to the account, written in the spec and never derived from `method`: `read` changes nothing, `create` adds a resource, `update` changes one that exists, `send` has an effect outside the account (a message, an email, a publication, a payment) and `delete` removes or cancels. `null` in a toolkit without groups."""
    recommended: bool
    """One of the tools to start with: the listing and the reading of the central resources, and the action the app is used for."""
    deprecated: bool
    """The app is retiring what this tool calls. It still executes, and it is never `recommended`."""
    input: Dict[str, Any]
    """JSON Schema of the execution's `arguments`: an object with `properties`, `required`, and `additionalProperties: false`."""
    output: Optional[Dict[str, Any]]
    """JSON Schema of the body the app answers on success, with a `description` on every first-level property: an `object`, an `array`, or `{ "type": "null" }` when the app answers without a body. `null` in a toolkit without groups."""
    essentials: List[ToolEssential]
    """The key fields of the app's answer, the ones `view: "summary"` of an execution reads. Empty when `output` is `null` or of type `null`."""


class ToolEssential(TypedDict):
    """A key field of the app's answer: the id the other tools ask for, or what a person reads first."""

    key: str
    """Stable identifier of the field, unique in the tool. It names the field in the `summary` of an execution."""
    label: str
    """In the language of `Accept-Language`."""
    path: str
    """Where the value is in the app's body: keys joined by `.`, each with at most one selector, `[]` (every element of a list), `[N]` (the element N, from 0) or `[key=value]` (the first element whose `key` equals `value`). A key with a dot or an at sign goes in brackets and quotes. A tool walks one list at most: the paths without `[]` are fields of the page, such as the cursor."""


class ToolExecuteRequest(TypedDict):
    customer_toolkit: str
    """The customer's connection, from `GET /customer-toolkits`. Must belong to the tool's toolkit and be `active`."""
    arguments: NotRequired[Dict[str, Any]]
    """The tool's arguments, per its `input`. An object up to 64 KB; it goes to the app as it came."""
    view: NotRequired[Literal["summary"]]
    """`summary` answers a successful JSON or text response as `{ summary, body }`, with the tool's `essentials` read on the app's body. A body larger than 2 MB (2,097,152 bytes) is not summarized: it is relayed as it came. Without `view`, the response is the app's body as it came."""


class ToolExecutionSummary(TypedDict):
    """The `essentials` of the tool read on the app's body. A tool whose essentials walk a list answers one record per element and its other essentials in `fields`; any other tool answers one record."""

    labels: Dict[str, str]
    """The label of each essential by its `key`, in the language of `Accept-Language`."""
    records: List[Dict[str, Any]]
    """Each record maps the `key` of an essential to the value its `path` reaches in the body, `null` when the body does not have it."""
    fields: Optional[Dict[str, Any]]
    """The essentials outside the list of a tool that lists, such as the cursor of the next page, by `key`. `null` when there are none."""


class ToolGroup(TypedDict):
    """The group of the toolkit the tool belongs to, one of the toolkit's `groups`. `null` in a toolkit without groups."""

    key: str
    name: str
    """In the language of `Accept-Language`."""


class Toolkit(TypedDict):
    slug: str
    """The toolkit identifier, the one the integration session and `/merchants/credentials/{integration_slug}` receive."""
    name: str
    description: str
    """In the language of `Accept-Language`."""
    category: Literal["ai_ml", "analytics", "communication", "crm", "design", "developer_tools", "ecommerce", "education", "email_marketing", "file_storage", "finance", "hr", "marketing", "media", "productivity", "project_management", "scheduling", "security", "social_media", "support"]
    category_name: str
    """The name of the category, in the language of `Accept-Language`."""
    version: str
    """The date of the spec's last change, as `YYYY-MM-DD`."""
    docs_url: str
    """The app's official documentation the spec was written from."""
    logo_url: Optional[str]
    """The app's official logo, served by Connect at `/img/toolkits/{toolkit_slug}.svg`, or `.png` when the brand only publishes the icon as PNG, for the merchant's catalog. `null` when the app has no logo; the session screen shows the name's initial in that case."""
    ready: bool
    """Whether your account can connect this toolkit right now: `true` when it has an `api_key` or `basic` mode, or an `oauth2` mode with your app registered."""
    auth: List[ToolkitAuth]
    base_url_params: Dict[str, ToolkitBaseUrlParamsValue]
    """The host variables the end customer fills in when connecting, by name. Empty for most apps."""
    groups: List[ToolkitGroup]
    """How the toolkit organizes its tools, in display order."""
    tools_count: int
    recommended_count: int
    """How many of the tools are `recommended`."""


class ToolkitAppError(TypedDict):
    """An app error, relayed with the app's status. `error` and `api_error` are what the integration and the app answered; `error_code` and `message` are how Connect names it."""

    message: str
    """What Connect says about the error, in English. It can change: branch on `error_code`."""
    error_code: Literal["app_redirect", "app_invalid_request", "app_unauthorized", "app_forbidden", "app_not_found", "app_conflict", "app_rate_limited", "app_error", "app_unavailable"]
    """What the app's status means: `app_redirect` (3xx), `app_invalid_request` (400 and 422), `app_unauthorized` (401, the app refused the credential of the connection: reconnect it), `app_forbidden` (403, missing permission or scope), `app_not_found` (404), `app_conflict` (409), `app_rate_limited` (429, retry after `api_error.headers.retry-after`), `app_error` (any other 4xx) and `app_unavailable` (5x…"""
    error: str
    api_error: ToolkitAppErrorApiError
    execution_id: NotRequired[str]
    """The execution record at `GET /tools/executions/{uuid}`."""


class ToolkitAppErrorApiError(TypedDict):
    status_code: int
    headers: Dict[str, str]
    """`retry-after`, `x-ratelimit-limit`, `x-ratelimit-remaining`, `x-ratelimit-reset`, `x-request-id` and, on a redirect, `location`, when the app sent them."""
    body: Any
    """The app's error body, as it came. An integer beyond 64 bits comes as a string."""


class ToolkitAuth(TypedDict):
    """A toolkit connection mode. In `api_key` and `basic`, `fields` says what the end customer types (`key`, or `username` and `password`) and `steps` where they find it in the app. In `oauth2` there's no field: the connection goes through consent in the app, with the merchant's own app. `merchant_credential_registered` says whether it is already registered, `callback_url` is the redirect to register in it and `setup` says how to create it."""

    mode: Literal["api_key", "basic", "oauth2"]
    merchant_credential_required: bool
    """`true` only in `oauth2`: connecting through this mode requires your app registered for the toolkit at `POST /merchants/credentials/{integration_slug}`, with the toolkit slug in place of `integration_slug`."""
    fields: NotRequired[Dict[str, ToolkitFormField]]
    """The fields the end customer types, by name: `key`, or `username` and `password`. Only in `api_key` and `basic`."""
    steps: NotRequired[List[str]]
    """Where the end customer finds the credential in the app, step by step. Only in `api_key` and `basic`."""
    scopes: NotRequired[List[str]]
    """The scopes requested at consent. The merchant credential can replace the list. Only in `oauth2`."""
    merchant_credential_registered: NotRequired[bool]
    """Whether your account already registered its app for this toolkit. Only in `oauth2`."""
    callback_url: NotRequired[str]
    """The redirect URL to register in your OAuth app. Only in `oauth2`."""
    setup: NotRequired[Optional[ToolkitOauthSetup]]
    """How to create your OAuth app for this toolkit. Only in `oauth2`."""


class ToolkitBaseUrlParamsValue(TypedDict):
    label: str
    placeholder: NotRequired[str]
    format: Literal["subdomain"]


class ToolkitExecution(TypedDict):
    uuid: str
    tool_slug: str
    toolkit_slug: str
    customer_toolkit: Optional[str]
    """Null when the connection has already been removed."""
    customer_uuid: str
    """The execution's customer, which `GET /merchants/tools/executions` needs to report."""
    method: str
    url: str
    """The URL reached in the app, without the query string, and with `[credential]` where the toolkit puts the key in the path. On a `tool_not_allowed` refusal, the URL the tool would have reached."""
    payload: Optional[Dict[str, Any]]
    """The `arguments` sent, decoded: a nested `{}` comes back as `[]`."""
    outcome: Literal["succeeded", "failed", "refused"]
    """How the execution ended. `succeeded`: the app responded with a 2xx status. `refused`: a `tool_not_allowed` refusal, which never reaches the app. `failed`: every other execution, where the app responded with an error or a redirect, didn't respond in time, the integration failed, or the arguments were refused. It is what `tools` in `GET /merchants/stats` counts by."""
    http_status: Optional[int]
    """The status the app responded with. Null when the app didn't respond, and on a `tool_not_allowed` refusal, which never reaches it."""
    response: Optional[Union[Dict[str, Any], List[Any]]]
    """The app's body, decoded, when it's JSON up to 64 KB: a nested `{}` comes back as `[]`. Above that, or when it isn't JSON, `{ truncated, body }` with the text cut at 64 KB. Null when the app didn't respond. The connection's credential never shows up."""
    error_message: Optional[str]
    """When the app didn't respond: Connect's sentence (the app didn't respond in time, the integration failed, the tool is not allowed by the connection) or the refused argument. Null when the app responded."""
    duration_ms: Optional[int]
    created_at: str


class ToolkitExecutionError(TypedDict):
    message: str
    error_code: str
    """Stable identifier of the refusal. Branch on it, not on the message."""
    execution_id: NotRequired[str]
    """The execution record at `GET /tools/executions/{uuid}`, present when the call was actually made."""


class ToolkitFormField(TypedDict):
    label: str
    placeholder: NotRequired[str]


class ToolkitGroup(TypedDict):
    key: str
    """The identifier of the group, the value of the `group` filter of `GET /toolkits/{toolkit_slug}/tools`."""
    name: str
    """In the language of `Accept-Language`."""
    tools_count: int


class ToolkitOauthSetup(TypedDict):
    """How to create the OAuth app a toolkit connects with, in the developer console of the app. The texts come in the language of `Accept-Language`."""

    portal_url: str
    """The page of the console where the app is created."""
    app_type: str
    """The kind of app to create."""
    review: ToolkitOauthSetupReview
    steps: List[str]
    """What to do, in order. One of the steps registers the `callback_url` of the mode as the redirect of the app."""


class ToolkitOauthSetupReview(TypedDict):
    required: bool
    """Whether the provider reviews the app before it serves any account."""
    note: str
    """What triggers the review and what works before it."""


class ToolNotAllowedError(TypedDict):
    """The connection's `allowed_tools` doesn't allow the tool, and nothing reached the app. `PATCH /customer-toolkits/{uuid}` changes what the connection allows."""

    message: str
    error_code: Literal["tool_not_allowed"]
    execution_id: NotRequired[str]
    """The record of the refusal at `GET /tools/executions/{uuid}`, with `http_status` null."""
    allowed_tools: AllowedTools


class UpdateAdParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: NotRequired[str]
    status: NotRequired[Literal["active", "paused"]]
    headline: NotRequired[Optional[str]]
    body: NotRequired[str]
    description: NotRequired[Optional[str]]
    link_url: NotRequired[str]
    call_to_action: NotRequired[str]


class UpdateAdResponse(TypedDict):
    data: AdsAd


class UpdateAdsAdsetParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    chatgpt_ads: NotRequired[UpdateAdsAdsetParamsChatgptAds]
    """ChatGPT Ads only. The bid, in the account's currency per billing event."""
    name: NotRequired[str]
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[UpdateAdsAdsetParamsSchedule]
    targeting: NotRequired[UpdateAdsAdsetParamsTargeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""
    facebook_ads: NotRequired[UpdateAdsAdsetParamsFacebookAds]


class UpdateAdsAdsetParamsChatgptAds(TypedDict):
    """ChatGPT Ads only. The bid, in the account's currency per billing event."""

    bid_strategy: NotRequired[Literal["fixed_bid", "maximize_clicks"]]
    bid_amount: NotRequired[float]
    """Not with `maximize_clicks`."""


class UpdateAdsAdsetParamsFacebookAds(TypedDict):
    optimization_goal: NotRequired[str]
    """Required on create. Values in `GET /ads/options`."""
    billing_event: NotRequired[str]
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[UpdateAdsAdsetParamsFacebookAdsPlacements]
    targeting: NotRequired[UpdateAdsAdsetParamsFacebookAdsTargeting]


class UpdateAdsAdsetParamsFacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class UpdateAdsAdsetParamsFacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class UpdateAdsAdsetParamsSchedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class UpdateAdsAdsetParamsTargeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class UpdateAdsAdsetResponse(TypedDict):
    data: AdsAdset


class UpdateAdsCampaignParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: NotRequired[str]
    status: NotRequired[Literal["active", "paused"]]
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[UpdateAdsCampaignParamsFacebookAds]


class UpdateAdsCampaignParamsFacebookAds(TypedDict):
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class UpdateAdsCampaignResponse(TypedDict):
    data: AdsCampaign


class UpdateCustomerIntegrationStatusParams(TypedDict):
    status: IntegrationStatus


class UpdateCustomerIntegrationStatusResponse(TypedDict):
    success: bool
    old_status: IntegrationStatus
    new_status: IntegrationStatus
    message: str


class UpdateCustomerParams(TypedDict):
    name: str


class UpdateCustomerPaymentStatusParams(TypedDict):
    is_paying: bool
    """Must differ from the customer's current state."""


class UpdateCustomerResponse(TypedDict):
    customer: Customer


class UpdateCustomerToolkitParams(TypedDict):
    allowed_tools: AllowedTools


class UpdateCustomerToolkitResponse(TypedDict):
    customer_toolkit: CustomerToolkit


class UpdateWebhookEndpointParams(TypedDict):
    url: NotRequired[str]
    """Same rules as creation."""
    events: NotRequired[List[WebhookEventType]]
    description: NotRequired[Optional[str]]
    active: NotRequired[bool]


class UpdateWebhookEndpointResponse(TypedDict):
    webhook_endpoint: WebhookEndpoint


class UpdateWebhookSubscriptionParams(TypedDict):
    url: NotRequired[str]
    """`https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account."""
    events: NotRequired[List[Literal["customer_integration.status_updated", "customer_integration.deleted", "oauth_started", "oauth_saved", "session_completed"]]]
    """Which events this address receives."""
    is_active: NotRequired[bool]
    """An inactive registration still exists and stops receiving."""


class UpdateWebhookSubscriptionResponse(TypedDict):
    webhook_subscription: NotRequired[WebhookSubscription]


class ValidateAdsParams(TypedDict):
    customer_integration: str
    """The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored."""
    name: str
    """The ad's name, and that of the created levels that don't have one."""
    status: NotRequired[Literal["active", "paused"]]
    """The tree's final state. Everything is created paused and activated in the last step."""
    campaign: NotRequired[Union[ValidateAdsParamsCampaignVariant1, ValidateAdsParamsCampaignVariant2]]
    """`{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget`. On LinkedIn Ads a new campaign (group) takes a `name` of up to 200 characters, which is required."""
    adset: Union[ValidateAdsParamsAdsetVariant1, ValidateAdsParamsAdsetVariant2]
    """`{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the ad, `{"name": …}` (or `{}`) creates one first. On TikTok Ads a new ad group takes a `budget` unless…"""
    ad: Union[AdsAdInput, AdsGoogleAdInput, AdsTikTokAdInput, AdsChatgptAdInput, AdsLinkedInAdInput, AdsPinterestAdInput]
    """`AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads, `AdsChatgptAdInput` on ChatGPT Ads, `AdsLinkedInAdInput` on LinkedIn Ads, `AdsPinterestAdInput` on Pinterest Ads."""


class ValidateAdsParamsAdsetVariant1(TypedDict):
    id: str


class ValidateAdsParamsAdsetVariant2(TypedDict):
    name: NotRequired[str]
    budget: NotRequired[Optional[AdsBudgetInput]]
    schedule: NotRequired[ValidateAdsParamsAdsetVariant2Schedule]
    targeting: NotRequired[ValidateAdsParamsAdsetVariant2Targeting]
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""
    facebook_ads: NotRequired[ValidateAdsParamsAdsetVariant2FacebookAds]
    tiktok_ads: NotRequired[AdsTikTokAdsetInput]
    chatgpt_ads: NotRequired[AdsChatgptAdsetInput]
    linkedin_ads: NotRequired[AdsLinkedInAdsetInput]
    pinterest_ads: NotRequired[AdsPinterestAdsetInput]


class ValidateAdsParamsAdsetVariant2FacebookAds(TypedDict):
    optimization_goal: str
    """Required on create. Values in `GET /ads/options`."""
    billing_event: str
    """Required on create."""
    bid_strategy: NotRequired[Literal["lowest_cost", "bid_cap", "cost_cap"]]
    bid_amount: NotRequired[float]
    """Requires `bid_strategy`."""
    daily_min_spend_target: NotRequired[Optional[float]]
    """Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it."""
    daily_spend_cap: NotRequired[Optional[float]]
    """Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it."""
    lifetime_min_spend_target: NotRequired[Optional[float]]
    """Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it."""
    lifetime_spend_cap: NotRequired[Optional[float]]
    """Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it."""
    placements: NotRequired[ValidateAdsParamsAdsetVariant2FacebookAdsPlacements]
    targeting: NotRequired[ValidateAdsParamsAdsetVariant2FacebookAdsTargeting]
    promoted_object: NotRequired[Dict[str, Any]]
    """Create only. Pixel, page, or custom conversion must belong to the connection's account."""
    destination_type: NotRequired[str]
    """Create only."""
    attribution_spec: NotRequired[List[Any]]
    """Create only."""


class ValidateAdsParamsAdsetVariant2FacebookAdsPlacements(TypedDict):
    publisher_platforms: NotRequired[List[str]]
    facebook_positions: NotRequired[List[str]]
    instagram_positions: NotRequired[List[str]]


class ValidateAdsParamsAdsetVariant2FacebookAdsTargeting(TypedDict):
    interests: NotRequired[List[Any]]
    custom_audiences: NotRequired[List[Any]]
    excluded_custom_audiences: NotRequired[List[Any]]
    advantage_audience: NotRequired[Optional[bool]]
    raw: NotRequired[Dict[str, Any]]
    """Meta targeting spec for what Connect doesn't model. Modeled fields always win."""


class ValidateAdsParamsAdsetVariant2Schedule(TypedDict):
    start: NotRequired[Optional[str]]
    end: NotRequired[Optional[str]]


class ValidateAdsParamsAdsetVariant2Targeting(TypedDict):
    """What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups."""

    countries: NotRequired[List[str]]
    age_min: NotRequired[Optional[int]]
    age_max: NotRequired[Optional[int]]
    genders: NotRequired[List[Literal["all", "male", "female"]]]


class ValidateAdsParamsCampaignVariant1(TypedDict):
    id: str


class ValidateAdsParamsCampaignVariant2(TypedDict):
    name: NotRequired[str]
    """On LinkedIn Ads, the name of a campaign group goes up to 200 characters."""
    budget: NotRequired[Optional[AdsBudgetInput]]
    facebook_ads: NotRequired[ValidateAdsParamsCampaignVariant2FacebookAds]
    google_adwords: NotRequired[AdsGoogleCampaignInput]
    tiktok_ads: NotRequired[AdsTikTokCampaignInput]
    chatgpt_ads: NotRequired[AdsChatgptCampaignInput]
    pinterest_ads: NotRequired[AdsPinterestCampaignInput]


class ValidateAdsParamsCampaignVariant2FacebookAds(TypedDict):
    objective: Literal["awareness", "traffic", "engagement", "leads", "app_promotion", "sales"]
    """Required on create. Doesn't change afterwards."""
    special_ad_categories: NotRequired[List[str]]
    """Required for credit, employment, housing, and politics."""
    spend_cap: NotRequired[Optional[float]]
    """The campaign's spending limit, in the account's currency. `null` removes it."""


class WebhookDelivery(TypedDict):
    """An attempt to deliver an event to an endpoint."""

    id: str
    """With the `dlv_` prefix."""
    event_id: NotRequired[Optional[str]]
    """The `id` of the delivered event. Null on a test send."""
    event_type: NotRequired[Optional[str]]
    attempt: int
    """Attempt number. Also increases between one manual resend and the next."""
    status: Literal["pending", "succeeded", "failed", "exhausted"]
    """`pending`: scheduled. `failed`: failed and another attempt is scheduled. `exhausted`: failed and there are no more attempts."""
    response_status: NotRequired[Optional[int]]
    """The HTTP status your address responded with."""
    response_excerpt: NotRequired[Optional[str]]
    """Up to 1024 bytes of the body your address responded with."""
    error: NotRequired[Optional[str]]
    """When there was no usable response: `timeout`, `connection`, `redirect`, `unsafe_address` (the domain doesn't resolve or points to a private network) or `endpoint_disabled`."""
    duration_ms: NotRequired[Optional[int]]
    next_attempt_at: NotRequired[Optional[str]]
    """When a pending attempt will be made."""
    created_at: NotRequired[Optional[str]]
    """Creation."""


class WebhookEndpoint(TypedDict):
    """An address in your account that receives events, with its health state."""

    id: str
    url: str
    description: NotRequired[Optional[str]]
    events: List[str]
    active: bool
    """An inactive endpoint still exists and stops receiving."""
    disabled_at: NotRequired[Optional[str]]
    """When it was disabled."""
    disabled_reason: NotRequired[Optional[Literal["failures", "gone", "manual"]]]
    """`failures`: 72 hours failing nonstop. `gone`: the address responded 410. `manual`: disabled by you."""
    consecutive_failures: int
    """Consecutive events that exhausted their attempts. Resets to zero on the first successful delivery."""
    first_failure_at: NotRequired[Optional[str]]
    """Start of the current failure streak. Null while the endpoint is healthy."""
    last_failure_at: NotRequired[Optional[str]]
    """Last failed attempt."""
    last_success_at: NotRequired[Optional[str]]
    """Last successful delivery."""
    created_at: NotRequired[Optional[str]]
    """Creation."""
    updated_at: NotRequired[Optional[str]]
    """Last change."""
    secret: NotRequired[str]
    """Present only on creation and rotation. Signs the deliveries: see the Webhooks section."""


class WebhookEvent(TypedDict):
    """The body of every delivery. `data.object` is the resource as its `GET` returns it, at the time of the event. On `metrics.completed` and `metrics.failed` it is the answer to an async metrics request (see those events)."""

    id: str
    """With the `evt_` prefix. Stable across resends: use it to deduplicate."""
    object: Literal["event"]
    type: str
    api_version: Literal["v1"]
    created: int
    """Unix timestamp of when the event happened."""
    livemode: bool
    """`false` only on test sends."""
    data: WebhookEventData


class WebhookEventData(TypedDict):
    object: Optional[Dict[str, Any]]
    """The resource. Null on a test when the account had no event of that type in the last 30 days."""
    previous_attributes: NotRequired[Dict[str, Any]]
    """On `customer_integration.status_updated`: the previous `status`."""
    error: NotRequired[Dict[str, Any]]
    """On `customer_integration.status_updated`, when the change came from a token verification failure: the error returned by the platform. On `metrics.failed`: why the collection failed, as `message` and `type`."""


class WebhookSubscription(TypedDict):
    """An address in your account that receives events. `merchant_id` and the URL's deduplication key never leave here."""

    id: int
    url: str
    events: List[str]
    is_active: bool
    created_at: NotRequired[Optional[str]]
    updated_at: NotRequired[Optional[str]]


# The standard pagination of Connect resources. With `source=external`, the integration paginates by cursor and doesn't report the total: `total` and `last_page` don't come, and `links.next` is `null` on the last page.
AdsPageMeta = TypedDict(
    "AdsPageMeta",
    {
        "current_page": int,
        "from": NotRequired[Optional[int]],
        "last_page": NotRequired[int],
        "links": NotRequired[List[AdsPageMetaLinksItem]],
        "path": str,
        "per_page": int,
        "to": NotRequired[Optional[int]],
        "total": NotRequired[int],
    },
)


CreateMerchantCredentialParams: TypeAlias = Union[CreateMerchantCredentialParamsBodyVariant1, MerchantLlmCredentialInput]


ExecuteToolResponse: TypeAlias = Any


IntegrationStatus: TypeAlias = Literal["active", "expired", "revoked", "synchronizing", "synchronization_error"]
"""Only `active` is meant for use. `expired` is refused by metrics, posts and live ads calls, even if the access still works, until the customer reauthorizes through a new session. `revoked` is refused by every call that uses the connection, until it is set back to `active` or the customer reauthorizes."""


# There are no `links`. `sortBy` and `descending` echo the parameters sent.
PaginationMeta = TypedDict(
    "PaginationMeta",
    {
        "current_page": int,
        "from": NotRequired[Optional[int]],
        "last_page": int,
        "path": str,
        "per_page": int,
        "to": NotRequired[Optional[int]],
        "total": int,
        "sortBy": NotRequired[Optional[str]],
        "descending": NotRequired[Union[bool, str]],
    },
)


ReplaceMerchantCredentialParams: TypeAlias = Union[ReplaceMerchantCredentialParamsBodyVariant1, MerchantLlmCredentialInput]


WebhookEventType: TypeAlias = Literal["post.published", "post.partially_published", "post.failed", "customer_integration.status_updated", "customer_integration.deleted", "integration_session.oauth_started", "integration_session.oauth_saved", "integration_session.completed", "metrics.completed", "metrics.failed"]
"""An event type. The exact list your account can subscribe to comes in `available_events`, in `GET /webhooks/endpoints`."""


WEBHOOK_EVENT_TYPES: Tuple[str, ...] = (
    "post.published",
    "post.partially_published",
    "post.failed",
    "customer_integration.status_updated",
    "customer_integration.deleted",
    "integration_session.oauth_started",
    "integration_session.oauth_saved",
    "integration_session.completed",
    "metrics.completed",
    "metrics.failed",
)
"""Every webhook event type, as `WebhookEvent["type"]` carries it."""
