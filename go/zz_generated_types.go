// Generated from spec/openapi.json by codegen. Do not edit.

package connect

type AdsAd struct {
	// The object's id on the ad platform (on Meta, the same as in Ads Manager).
	ID *string `json:"id,omitempty"`
	// The Connect id. `null` when the object isn't in the Connect database (only with `source=external`).
	UUID *string `json:"uuid,omitempty"`
	// The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`).
	CustomerUUID *string `json:"customer_uuid,omitempty"`
	// The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted.
	CustomerIntegrationUUID *string `json:"customer_integration_uuid,omitempty"`
	// `created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect.
	Origin *string `json:"origin,omitempty"`
	// The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it.
	SyncedAt *string `json:"synced_at,omitempty"`
	// Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`.
	DeletedAt  *string `json:"deleted_at,omitempty"`
	CampaignID *string `json:"campaign_id,omitempty"`
	AdsetID    *string `json:"adset_id,omitempty"`
	Name       *string `json:"name,omitempty"`
	Status     *string `json:"status,omitempty"`
	// The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`).
	EffectiveStatus *string `json:"effective_status,omitempty"`
	// Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read.
	Issues []AdsIssue `json:"issues,omitempty"`
	// `post` is a boost.
	Format       *string           `json:"format,omitempty"`
	Headline     *string           `json:"headline,omitempty"`
	Body         *string           `json:"body,omitempty"`
	Description  *string           `json:"description,omitempty"`
	LinkURL      *string           `json:"link_url,omitempty"`
	CallToAction *string           `json:"call_to_action,omitempty"`
	ThumbnailURL *string           `json:"thumbnail_url,omitempty"`
	FacebookAds  *AdsAdFacebookAds `json:"facebook_ads,omitempty"`
	CreatedAt    *string           `json:"created_at,omitempty"`
	UpdatedAt    *string           `json:"updated_at,omitempty"`
	// Google Ads ads only, in place of `facebook_ads`.
	GoogleAdwords *AdsAdGoogleAdwords `json:"google_adwords,omitempty"`
	// TikTok Ads ads only, in place of `facebook_ads`.
	TiktokAds *AdsAdTiktokAds `json:"tiktok_ads,omitempty"`
}

type AdsAdFacebookAds struct {
	CreativeID         *string `json:"creative_id,omitempty"`
	PageID             *string `json:"page_id,omitempty"`
	InstagramAccountID *string `json:"instagram_account_id,omitempty"`
	PostID             *string `json:"post_id,omitempty"`
}

// AdsAdGoogleAdwords: Google Ads ads only, in place of `facebook_ads`.
type AdsAdGoogleAdwords struct {
	// Google's policy review, e.g. `approved`, `approved_limited`, `disapproved`.
	ApprovalStatus *string `json:"approval_status,omitempty"`
}

type AdsAdInput struct {
	Format      string  `json:"format"`
	Headline    *string `json:"headline,omitempty"`
	Body        *string `json:"body,omitempty"`
	Description *string `json:"description,omitempty"`
	// Primary text variations Meta rotates per person (up to 5). With more than one variation of any text, send a single media item named by `hash` or `id` from `POST /ads/facebook_ads/media`: a feed and story pair takes one text of each kind. `body` comes first when both are sent.
	Bodies []string `json:"bodies,omitempty"`
	// Headline variations (up to 5). `headline` comes first when both are sent.
	Titles []string `json:"titles,omitempty"`
	// Description variations (up to 5). `description` comes first when both are sent.
	Descriptions []string `json:"descriptions,omitempty"`
	LinkURL      string   `json:"link_url"`
	// Values in `GET /ads/options`.
	CallToAction *string `json:"call_to_action,omitempty"`
	// One file for all placements, or two: the feed version and the story version of the same creative, each with `placements`. With two, each file is referenced by what the account already has (`hash` or `id`, from `POST /ads/facebook_ads/media`), never by `url`.
	Media       []AdsAdInputMediaItem `json:"media"`
	FacebookAds AdsAdInputFacebookAds `json:"facebook_ads"`
}

type AdsAdInputFacebookAds struct {
	// Must be a page of the connection's account.
	PageID             string  `json:"page_id"`
	InstagramAccountID *string `json:"instagram_account_id,omitempty"`
	URLTags            *string `json:"url_tags,omitempty"`
	TrackingSpecs      []any   `json:"tracking_specs,omitempty"`
}

// AdsAdInputMediaItem: An image by `url` or `hash`; a video by `url` or `id`, with `thumbnail_url`.
type AdsAdInputMediaItem struct {
	Type string  `json:"type"`
	URL  *string `json:"url,omitempty"`
	// Image already uploaded to the account.
	Hash *string `json:"hash,omitempty"`
	// Video already uploaded to the account.
	ID           *string `json:"id,omitempty"`
	ThumbnailURL *string `json:"thumbnail_url,omitempty"`
	// Only with two files: `feed` (Facebook and Instagram Feed) or `story` (Stories and Reels).
	Placements []string `json:"placements,omitempty"`
}

type AdsAdset struct {
	// The object's id on the ad platform (on Meta, the same as in Ads Manager).
	ID *string `json:"id,omitempty"`
	// The Connect id. `null` when the object isn't in the Connect database (only with `source=external`).
	UUID *string `json:"uuid,omitempty"`
	// The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`).
	CustomerUUID *string `json:"customer_uuid,omitempty"`
	// The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted.
	CustomerIntegrationUUID *string `json:"customer_integration_uuid,omitempty"`
	// `created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect.
	Origin *string `json:"origin,omitempty"`
	// The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it.
	SyncedAt *string `json:"synced_at,omitempty"`
	// Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`.
	DeletedAt  *string `json:"deleted_at,omitempty"`
	CampaignID *string `json:"campaign_id,omitempty"`
	Name       *string `json:"name,omitempty"`
	Status     *string `json:"status,omitempty"`
	// The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`).
	EffectiveStatus *string `json:"effective_status,omitempty"`
	// Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read.
	Issues      []AdsIssue           `json:"issues,omitempty"`
	Budget      *AdsBudget           `json:"budget,omitempty"`
	Schedule    *AdsAdsetSchedule    `json:"schedule,omitempty"`
	Targeting   *AdsAdsetTargeting   `json:"targeting,omitempty"`
	FacebookAds *AdsAdsetFacebookAds `json:"facebook_ads,omitempty"`
	CreatedAt   *string              `json:"created_at,omitempty"`
	UpdatedAt   *string              `json:"updated_at,omitempty"`
	// Google Ads objects only, in place of `facebook_ads`. A `demand_gen` ad set is an ad group; a `performance_max` one is an asset group, which carries the creative itself and has no ads.
	GoogleAdwords *AdsAdsetGoogleAdwords `json:"google_adwords,omitempty"`
	// TikTok Ads ad groups only, in place of `facebook_ads`. Places come back as TikTok location ids, countries included.
	TiktokAds *AdsAdsetTiktokAds `json:"tiktok_ads,omitempty"`
}

type AdsAdsetDuplicateRequest struct {
	Name string `json:"name"`
	// Default `paused`.
	Status *string `json:"status,omitempty"`
	// The target campaign, by `id` or `uuid`. Without it, the copy stays in the source's campaign.
	CampaignID *string                           `json:"campaign_id,omitempty"`
	Budget     *AdsBudgetInput                   `json:"budget,omitempty"`
	Schedule   *AdsAdsetDuplicateRequestSchedule `json:"schedule,omitempty"`
}

type AdsAdsetDuplicateRequestSchedule struct {
	Start *string `json:"start,omitempty"`
	End   *string `json:"end,omitempty"`
}

type AdsAdsetFacebookAds struct {
	OptimizationGoal *string                       `json:"optimization_goal,omitempty"`
	BillingEvent     *string                       `json:"billing_event,omitempty"`
	BidStrategy      *string                       `json:"bid_strategy,omitempty"`
	BidAmount        *float64                      `json:"bid_amount,omitempty"`
	Placements       map[string]any                `json:"placements,omitempty"`
	Targeting        *AdsAdsetFacebookAdsTargeting `json:"targeting,omitempty"`
}

type AdsAdsetFacebookAdsTargeting struct {
	Interests               []any          `json:"interests,omitempty"`
	CustomAudiences         []any          `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any          `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *bool          `json:"advantage_audience,omitempty"`
	Raw                     map[string]any `json:"raw,omitempty"`
}

// AdsAdsetGoogleAdwords: Google Ads objects only, in place of `facebook_ads`. A `demand_gen` ad set is an ad group; a `performance_max` one is an asset group, which carries the creative itself and has no ads.
type AdsAdsetGoogleAdwords struct {
	Type *string `json:"type,omitempty"`
}

// AdsAdsetInput: An ad set. On Meta, `targeting` and `facebook_ads` are required. On Google Ads it is a Demand Gen ad group and takes only `campaign_id`, `name` and `status`. On TikTok Ads it is an ad group of a Traffic, Reach or Video views campaign: `campaign_id`, `name`, `status`, a `budget` unless the campaign…
type AdsAdsetInput struct {
	// The campaign, by its `id` or by the Connect `uuid`.
	CampaignID string                 `json:"campaign_id"`
	Name       string                 `json:"name"`
	Status     *string                `json:"status,omitempty"`
	Budget     *AdsBudgetInput        `json:"budget,omitempty"`
	Schedule   *AdsAdsetInputSchedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
	Targeting   *AdsAdsetInputTargeting   `json:"targeting,omitempty"`
	FacebookAds *AdsAdsetInputFacebookAds `json:"facebook_ads,omitempty"`
	TiktokAds   *AdsTikTokAdsetInput      `json:"tiktok_ads,omitempty"`
}

type AdsAdsetInputFacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                            `json:"bid_amount,omitempty"`
	Placements *AdsAdsetInputFacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *AdsAdsetInputFacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type AdsAdsetInputFacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type AdsAdsetInputFacebookAdsTargeting struct {
	Interests               []any `json:"interests,omitempty"`
	CustomAudiences         []any `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *bool `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type AdsAdsetInputSchedule struct {
	Start *string `json:"start,omitempty"`
	End   *string `json:"end,omitempty"`
}

// AdsAdsetInputTargeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
type AdsAdsetInputTargeting struct {
	Countries []string `json:"countries,omitempty"`
	AgeMin    *int     `json:"age_min,omitempty"`
	AgeMax    *int     `json:"age_max,omitempty"`
	Genders   []string `json:"genders,omitempty"`
}

type AdsAdsetSchedule struct {
	Start *string `json:"start,omitempty"`
	End   *string `json:"end,omitempty"`
}

type AdsAdsetTargeting struct {
	Countries []string `json:"countries,omitempty"`
	AgeMin    *int     `json:"age_min,omitempty"`
	AgeMax    *int     `json:"age_max,omitempty"`
	Genders   []string `json:"genders,omitempty"`
}

// AdsAdsetTiktokAds: TikTok Ads ad groups only, in place of `facebook_ads`. Places come back as TikTok location ids, countries included.
type AdsAdsetTiktokAds struct {
	OptimizationGoal    *string                     `json:"optimization_goal,omitempty"`
	BidStrategy         *string                     `json:"bid_strategy,omitempty"`
	BidAmount           *float64                    `json:"bid_amount,omitempty"`
	Frequency           *AdsAdsetTiktokAdsFrequency `json:"frequency,omitempty"`
	AudienceIds         []string                    `json:"audience_ids,omitempty"`
	ExcludedAudienceIds []string                    `json:"excluded_audience_ids,omitempty"`
	Placements          []string                    `json:"placements,omitempty"`
	LocationIds         []string                    `json:"location_ids,omitempty"`
	// TikTok's detail of the status, lowercase, e.g. `adgroup_status_not_start`.
	SecondaryStatus *string `json:"secondary_status,omitempty"`
}

type AdsAdsetTiktokAdsFrequency struct {
	Impressions *int `json:"impressions,omitempty"`
	Days        *int `json:"days,omitempty"`
}

// AdsAdsetUpdate: Only what is sent changes. A partial targeting is merged with the current one.
type AdsAdsetUpdate struct {
	Name     *string                 `json:"name,omitempty"`
	Status   *string                 `json:"status,omitempty"`
	Budget   *AdsBudgetInput         `json:"budget,omitempty"`
	Schedule *AdsAdsetUpdateSchedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
	Targeting   *AdsAdsetUpdateTargeting   `json:"targeting,omitempty"`
	FacebookAds *AdsAdsetUpdateFacebookAds `json:"facebook_ads,omitempty"`
}

type AdsAdsetUpdateFacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal *string `json:"optimization_goal,omitempty"`
	// Required on create.
	BillingEvent *string `json:"billing_event,omitempty"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                             `json:"bid_amount,omitempty"`
	Placements *AdsAdsetUpdateFacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *AdsAdsetUpdateFacebookAdsTargeting  `json:"targeting,omitempty"`
}

type AdsAdsetUpdateFacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type AdsAdsetUpdateFacebookAdsTargeting struct {
	Interests               []any `json:"interests,omitempty"`
	CustomAudiences         []any `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *bool `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type AdsAdsetUpdateSchedule struct {
	Start *string `json:"start,omitempty"`
	End   *string `json:"end,omitempty"`
}

// AdsAdsetUpdateTargeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
type AdsAdsetUpdateTargeting struct {
	Countries []string `json:"countries,omitempty"`
	AgeMin    *int     `json:"age_min,omitempty"`
	AgeMax    *int     `json:"age_max,omitempty"`
	Genders   []string `json:"genders,omitempty"`
}

// AdsAdTiktokAds: TikTok Ads ads only, in place of `facebook_ads`.
type AdsAdTiktokAds struct {
	IdentityID *string `json:"identity_id,omitempty"`
	// Lowercase: `tt_user`, `bc_auth_tt`, `customized_user`.
	IdentityType *string `json:"identity_type,omitempty"`
	VideoID      *string `json:"video_id,omitempty"`
	CoverImageID *string `json:"cover_image_id,omitempty"`
	// TikTok's review and delivery detail, lowercase, e.g. `ad_status_audit`, `ad_status_audit_deny`.
	SecondaryStatus *string `json:"secondary_status,omitempty"`
}

// AdsAdUpdate: Only what is sent changes. Changing a text swaps the creative and sends the ad back to review. `headline` and `description` accept `null` to clear.
type AdsAdUpdate struct {
	Name         *string `json:"name,omitempty"`
	Status       *string `json:"status,omitempty"`
	Headline     *string `json:"headline,omitempty"`
	Body         *string `json:"body,omitempty"`
	Description  *string `json:"description,omitempty"`
	LinkURL      *string `json:"link_url,omitempty"`
	CallToAction *string `json:"call_to_action,omitempty"`
}

// AdsBoostAdInput: The creative comes from the post. Texts and media aren't part of a boost.
type AdsBoostAdInput struct {
	// The post to boost, from `GET /ads/facebook_ads/posts`.
	PostID       string                     `json:"post_id"`
	LinkURL      *string                    `json:"link_url,omitempty"`
	CallToAction *string                    `json:"call_to_action,omitempty"`
	FacebookAds  AdsBoostAdInputFacebookAds `json:"facebook_ads"`
}

type AdsBoostAdInputFacebookAds struct {
	// The account that owns the post. Post ownership is proven through it.
	InstagramAccountID string  `json:"instagram_account_id"`
	PageID             *string `json:"page_id,omitempty"`
	URLTags            *string `json:"url_tags,omitempty"`
	TrackingSpecs      []any   `json:"tracking_specs,omitempty"`
}

type AdsBoostRequest struct {
	// The ad's name, and that of the created levels that don't have one.
	Name string `json:"name"`
	// The tree's final state. Everything is created paused and activated in the last step.
	Status *string `json:"status,omitempty"`
	// `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent.
	Campaign any `json:"campaign,omitempty"`
	// `{"id": …}` uses an existing ad set; without `id`, describes the one to be created.
	Adset any             `json:"adset"`
	Ad    AdsBoostAdInput `json:"ad"`
}

type AdsBoostRequestAdsetVariant1 struct {
	ID string `json:"id"`
}

type AdsBoostRequestAdsetVariant2 struct {
	Name     *string                               `json:"name,omitempty"`
	Budget   *AdsBudgetInput                       `json:"budget,omitempty"`
	Schedule *AdsBoostRequestAdsetVariant2Schedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
	Targeting   *AdsBoostRequestAdsetVariant2Targeting   `json:"targeting,omitempty"`
	FacebookAds *AdsBoostRequestAdsetVariant2FacebookAds `json:"facebook_ads,omitempty"`
}

type AdsBoostRequestAdsetVariant2FacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                           `json:"bid_amount,omitempty"`
	Placements *AdsBoostRequestAdsetVariant2FacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *AdsBoostRequestAdsetVariant2FacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type AdsBoostRequestAdsetVariant2FacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type AdsBoostRequestAdsetVariant2FacebookAdsTargeting struct {
	Interests               []any `json:"interests,omitempty"`
	CustomAudiences         []any `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *bool `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type AdsBoostRequestAdsetVariant2Schedule struct {
	Start *string `json:"start,omitempty"`
	End   *string `json:"end,omitempty"`
}

// AdsBoostRequestAdsetVariant2Targeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
type AdsBoostRequestAdsetVariant2Targeting struct {
	Countries []string `json:"countries,omitempty"`
	AgeMin    *int     `json:"age_min,omitempty"`
	AgeMax    *int     `json:"age_max,omitempty"`
	Genders   []string `json:"genders,omitempty"`
}

type AdsBoostRequestCampaignVariant1 struct {
	ID string `json:"id"`
}

type AdsBoostRequestCampaignVariant2 struct {
	Name        *string                                     `json:"name,omitempty"`
	Budget      *AdsBudgetInput                             `json:"budget,omitempty"`
	FacebookAds *AdsBoostRequestCampaignVariant2FacebookAds `json:"facebook_ads,omitempty"`
}

type AdsBoostRequestCampaignVariant2FacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *float64 `json:"spend_cap,omitempty"`
}

// AdsBudget: Budget in the **ad account's currency**, never in cents: `50` is fifty reais in a BRL account.
type AdsBudget struct {
	Amount *float64 `json:"amount,omitempty"`
	Type   *string  `json:"type,omitempty"`
	// Where the budget lives. Read-only.
	Level    *string `json:"level,omitempty"`
	Currency *string `json:"currency,omitempty"`
}

// AdsBudgetInput: Budget in the **ad account's currency**, never in cents. The level is where it sits: on the campaign it's CBO, on the ad set it's ABO. In `facebook_ads` it can sit on either one, never on both.
type AdsBudgetInput struct {
	Amount float64 `json:"amount"`
	// `lifetime` requires `schedule.end` on the ad set.
	Type *string `json:"type,omitempty"`
}

type AdsCampaign struct {
	// The object's id on the ad platform (on Meta, the same as in Ads Manager).
	ID *string `json:"id,omitempty"`
	// The Connect id. `null` when the object isn't in the Connect database (only with `source=external`).
	UUID *string `json:"uuid,omitempty"`
	// The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`).
	CustomerUUID *string `json:"customer_uuid,omitempty"`
	// The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted.
	CustomerIntegrationUUID *string `json:"customer_integration_uuid,omitempty"`
	// `created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect.
	Origin *string `json:"origin,omitempty"`
	// The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it.
	SyncedAt *string `json:"synced_at,omitempty"`
	// Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`.
	DeletedAt *string `json:"deleted_at,omitempty"`
	Name      *string `json:"name,omitempty"`
	Status    *string `json:"status,omitempty"`
	// The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`).
	EffectiveStatus *string `json:"effective_status,omitempty"`
	// Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read.
	Issues      []AdsIssue              `json:"issues,omitempty"`
	Budget      *AdsBudget              `json:"budget,omitempty"`
	AdsetsCount *int                    `json:"adsets_count,omitempty"`
	FacebookAds *AdsCampaignFacebookAds `json:"facebook_ads,omitempty"`
	CreatedAt   *string                 `json:"created_at,omitempty"`
	UpdatedAt   *string                 `json:"updated_at,omitempty"`
	// Google Ads objects only, in place of `facebook_ads`.
	GoogleAdwords *AdsCampaignGoogleAdwords `json:"google_adwords,omitempty"`
	// TikTok Ads objects only, in place of `facebook_ads`.
	TiktokAds *AdsCampaignTiktokAds `json:"tiktok_ads,omitempty"`
}

type AdsCampaignDuplicateRequest struct {
	Name string `json:"name"`
	// Default `paused`.
	Status *string         `json:"status,omitempty"`
	Budget *AdsBudgetInput `json:"budget,omitempty"`
}

type AdsCampaignFacebookAds struct {
	Objective   *string  `json:"objective,omitempty"`
	SpendCap    *float64 `json:"spend_cap,omitempty"`
	BidStrategy *string  `json:"bid_strategy,omitempty"`
}

// AdsCampaignGoogleAdwords: Google Ads objects only, in place of `facebook_ads`.
type AdsCampaignGoogleAdwords struct {
	Type *string `json:"type,omitempty"`
}

// AdsCampaignInput: A campaign. `facebook_ads` is required on Meta, `google_adwords` and a daily `budget` on Google Ads. On TikTok Ads, `tiktok_ads`, and a `budget` only for CBO.
type AdsCampaignInput struct {
	Name          string                       `json:"name"`
	Status        *string                      `json:"status,omitempty"`
	Budget        *AdsBudgetInput              `json:"budget,omitempty"`
	FacebookAds   *AdsCampaignInputFacebookAds `json:"facebook_ads,omitempty"`
	GoogleAdwords *AdsGoogleCampaignInput      `json:"google_adwords,omitempty"`
	TiktokAds     *AdsTikTokCampaignInput      `json:"tiktok_ads,omitempty"`
}

type AdsCampaignInputFacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *float64 `json:"spend_cap,omitempty"`
}

// AdsCampaignTiktokAds: TikTok Ads objects only, in place of `facebook_ads`.
type AdsCampaignTiktokAds struct {
	// TikTok's objective, lowercase: `traffic`, `reach`, `video_views`…
	Objective *string `json:"objective,omitempty"`
	// A budget set on TikTok without CBO: a cap on the campaign's spending, in the account's currency. The ad groups keep their own budgets, so `budget` is `null`.
	SpendCap *float64 `json:"spend_cap,omitempty"`
	// TikTok's detail of the status, lowercase, e.g. `campaign_status_disable`.
	SecondaryStatus *string `json:"secondary_status,omitempty"`
}

// AdsCampaignUpdate: Only what is sent changes. At least one field.
type AdsCampaignUpdate struct {
	Name        *string                       `json:"name,omitempty"`
	Status      *string                       `json:"status,omitempty"`
	Budget      *AdsBudgetInput               `json:"budget,omitempty"`
	FacebookAds *AdsCampaignUpdateFacebookAds `json:"facebook_ads,omitempty"`
}

type AdsCampaignUpdateFacebookAds struct {
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *float64 `json:"spend_cap,omitempty"`
}

type AdsDeleted struct {
	Data AdsDeletedData `json:"data"`
}

type AdsDeletedData struct {
	ID      *string `json:"id,omitempty"`
	Deleted *bool   `json:"deleted,omitempty"`
}

type AdsDuplicateRequest struct {
	// Without a name, the integration assigns one. The copy is always created paused.
	Name *string `json:"name,omitempty"`
}

// AdsError: The ads module's single error envelope. Branch on `error_code`, never on the message.
type AdsError struct {
	Message string `json:"message"`
	// `validation_error`, `forbidden`, `idempotency_key_required`, `idempotency_key_invalid`, `idempotency_key_reused`, `operation_in_progress`, `budget_level_mismatch`, `boosted_creative_not_replaceable`, `asset_feed_creative_not_replaceable`, `ads_connection_expired`, `ads_unsupported_integration`, `ad…
	ErrorCode string `json:"error_code"`
	// Only in `validation_error`: field → messages.
	Errors map[string][]string `json:"errors,omitempty"`
	// Only in `validation_error`, when a refused field is an enum: what was accepted.
	SupportedValues map[string][]string `json:"supported_values,omitempty"`
	// The integration's raw error, when the refusal came from it.
	IntegrationError *AdsErrorIntegrationError `json:"integration_error,omitempty"`
	// In `ads_connection_expired`: the connection's new status.
	IntegrationStatus *string `json:"integration_status,omitempty"`
	// What the operation created and **couldn't** undo, for you to remove. Everything is created paused, so it doesn't spend.
	Created []AdsErrorCreatedItem `json:"created,omitempty"`
	// In `ads_video_not_ready`: the already uploaded video. Repeat the call with the same `Idempotency-Key`: the video is reused.
	VideoID *string `json:"video_id,omitempty"`
	// In `budget_level_mismatch`: where this campaign's budget lives.
	BudgetLevel *string `json:"budget_level,omitempty"`
	// In `operation_in_progress`: seconds until you can retry.
	RetryAfter *int `json:"retry_after,omitempty"`
}

type AdsErrorCreatedItem struct {
	Level *string `json:"level,omitempty"`
	ID    *string `json:"id,omitempty"`
}

// AdsErrorIntegrationError: The integration's raw error, when the refusal came from it.
type AdsErrorIntegrationError struct {
	Integration *string `json:"integration,omitempty"`
	Code        *int    `json:"code,omitempty"`
	Subcode     *int    `json:"subcode,omitempty"`
	UserMessage *string `json:"user_message,omitempty"`
}

// AdsGoogleAdInput: The ad on a Google Ads connection. Under Performance Max the assets go into a new asset group or into the existing one the ad set names; under Demand Gen they make a new ad in the ad group named or created. Google's per-type limits apply (PMax: 3–15 titles of 30 characters, 1–5 long headlines, 2–5…
type AdsGoogleAdInput struct {
	Format string `json:"format"`
	// Headlines.
	Titles       []string `json:"titles"`
	Descriptions []string `json:"descriptions"`
	// Final URL.
	LinkURL       string                         `json:"link_url"`
	GoogleAdwords *AdsGoogleAdInputGoogleAdwords `json:"google_adwords,omitempty"`
}

type AdsGoogleAdInputGoogleAdwords struct {
	LongHeadlines []string                                  `json:"long_headlines,omitempty"`
	BusinessName  *string                                   `json:"business_name,omitempty"`
	Images        []AdsGoogleAdInputGoogleAdwordsImagesItem `json:"images,omitempty"`
	// `asset_id` of ready videos.
	VideoAssetIds []string `json:"video_asset_ids,omitempty"`
	LogoAssetIds  []string `json:"logo_asset_ids,omitempty"`
}

type AdsGoogleAdInputGoogleAdwordsImagesItem struct {
	Field string `json:"field"`
	// From `POST /ads/google_adwords/media`.
	AssetID string `json:"asset_id"`
}

// AdsGoogleCampaignInput: A new Google Ads campaign. Its budget is the campaign's `budget`, daily only, and required.
type AdsGoogleCampaignInput struct {
	Type string `json:"type"`
	// How the campaign bids. Without it, `maximize_conversions`.
	Bidding *AdsGoogleCampaignInputBidding `json:"bidding,omitempty"`
}

// AdsGoogleCampaignInputBidding: How the campaign bids. Without it, `maximize_conversions`.
type AdsGoogleCampaignInputBidding struct {
	Strategy *string `json:"strategy,omitempty"`
	// With `maximize_conversions`: the cost per conversion to aim at, in the account's currency.
	TargetCpa *float64 `json:"target_cpa,omitempty"`
	// With `maximize_conversion_value`: the return on ad spend to aim at (4 = 400%).
	TargetRoas *float64 `json:"target_roas,omitempty"`
}

// AdsIdentity: A TikTok account an ad can run as.
type AdsIdentity struct {
	ID *string `json:"id,omitempty"`
	// Lowercase: `tt_user`, `bc_auth_tt` (a TikTok account authorized through Business Center) or `customized_user`.
	Type     *string `json:"type,omitempty"`
	Name     *string `json:"name,omitempty"`
	ImageURL *string `json:"image_url,omitempty"`
}

type AdsIssue struct {
	// The problem code on the platform. `ad_review` when it comes from the ad review.
	Code    *string `json:"code"`
	Message *string `json:"message"`
}

type AdsOptions struct {
	Data AdsOptionsData `json:"data"`
}

type AdsOptionsData struct {
	IntegrationSlug *string `json:"integration_slug,omitempty"`
	// Which levels the budget can sit on, and of which types.
	Budget map[string]any `json:"budget,omitempty"`
	// The values of the fields every ads integration has.
	Common map[string]any `json:"common,omitempty"`
	// This integration's block, level by level: the accepted fields and the values for each.
	FacebookAds map[string]any `json:"facebook_ads,omitempty"`
	// Google Ads' block: the campaign types an ad goes into and the fields of its `ad.google_adwords`.
	GoogleAdwords *AdsOptionsDataGoogleAdwords `json:"google_adwords,omitempty"`
	// TikTok Ads' block: the objectives a campaign takes, the optimization goals of each, the bid strategies, the age edges and genders of `targeting`, the identity types and the fields of `ad.tiktok_ads`.
	TiktokAds *AdsOptionsDataTiktokAds `json:"tiktok_ads,omitempty"`
}

// AdsOptionsDataGoogleAdwords: Google Ads' block: the campaign types an ad goes into and the fields of its `ad.google_adwords`.
type AdsOptionsDataGoogleAdwords struct {
	CampaignTypes []string                       `json:"campaign_types,omitempty"`
	Ad            *AdsOptionsDataGoogleAdwordsAd `json:"ad,omitempty"`
}

type AdsOptionsDataGoogleAdwordsAd struct {
	// The keys `ad.google_adwords` takes.
	Fields []string `json:"fields,omitempty"`
	// Where an image goes, in `ad.google_adwords.images[].field`.
	ImageFields []string `json:"image_fields,omitempty"`
}

// AdsOptionsDataTiktokAds: TikTok Ads' block: the objectives a campaign takes, the optimization goals of each, the bid strategies, the age edges and genders of `targeting`, the identity types and the fields of `ad.tiktok_ads`.
type AdsOptionsDataTiktokAds struct {
	Objectives []string `json:"objectives,omitempty"`
	// The goals each objective takes, its default first.
	OptimizationGoals map[string][]string        `json:"optimization_goals,omitempty"`
	BidStrategies     []string                   `json:"bid_strategies,omitempty"`
	AgeMin            []int                      `json:"age_min,omitempty"`
	AgeMax            []int                      `json:"age_max,omitempty"`
	Genders           []string                   `json:"genders,omitempty"`
	IdentityTypes     []string                   `json:"identity_types,omitempty"`
	Ad                *AdsOptionsDataTiktokAdsAd `json:"ad,omitempty"`
}

type AdsOptionsDataTiktokAdsAd struct {
	// The keys `ad.tiktok_ads` takes.
	Fields []string `json:"fields,omitempty"`
}

type AdsPageLinks struct {
	First *string `json:"first,omitempty"`
	Last  *string `json:"last,omitempty"`
	Prev  *string `json:"prev,omitempty"`
	Next  *string `json:"next,omitempty"`
}

// AdsPageMeta: The standard pagination of Connect resources. With `source=external`, the integration paginates by cursor and doesn't report the total: `total` and `last_page` don't come, and `links.next` is `null` on the last page.
type AdsPageMeta struct {
	CurrentPage int                    `json:"current_page"`
	From        *int                   `json:"from,omitempty"`
	LastPage    *int                   `json:"last_page,omitempty"`
	Links       []AdsPageMetaLinksItem `json:"links,omitempty"`
	Path        string                 `json:"path"`
	PerPage     int                    `json:"per_page"`
	To          *int                   `json:"to,omitempty"`
	Total       *int                   `json:"total,omitempty"`
}

type AdsPageMetaLinksItem struct {
	URL    *string `json:"url,omitempty"`
	Label  *string `json:"label,omitempty"`
	Active *bool   `json:"active,omitempty"`
}

// AdsTikTokAdInput: The ad on a TikTok Ads connection: one video with its cover image, running as one of the account's identities. TikTok has no image ads on its own placement.
type AdsTikTokAdInput struct {
	Format string `json:"format"`
	// The ad text.
	Body string `json:"body"`
	// Landing page.
	LinkURL      string                    `json:"link_url"`
	CallToAction string                    `json:"call_to_action"`
	TiktokAds    AdsTikTokAdInputTiktokAds `json:"tiktok_ads"`
}

type AdsTikTokAdInputTiktokAds struct {
	// From `GET /ads/tiktok_ads/identities`.
	IdentityID string `json:"identity_id"`
	// The `type` the identity is listed with.
	IdentityType string `json:"identity_type"`
	// From `POST /ads/tiktok_ads/media`, once `GET /ads/tiktok_ads/videos/{id}` says `ready`.
	VideoID string `json:"video_id"`
	// `image_id` of an image from `POST /ads/tiktok_ads/media`, in the aspect ratio of the video.
	CoverImageID string `json:"cover_image_id"`
}

// AdsTikTokAdsetInput: TikTok Ads ad groups only: places, audiences, optimization and bid. Values in `GET /ads/options`.
type AdsTikTokAdsetInput struct {
	// States, provinces or countries by TikTok location id, from `GET /ads/targeting/search?type=geo`. Summed with `targeting.countries`; at least one of the two is required. TikTok refuses a place inside another one sent too, like a state and its country.
	LocationIds []string `json:"location_ids,omitempty"`
	// Custom audiences to reach, from `GET /ads/audiences`.
	AudienceIds []string `json:"audience_ids,omitempty"`
	// Custom audiences to leave out, from `GET /ads/audiences`.
	ExcludedAudienceIds []string `json:"excluded_audience_ids,omitempty"`
	// Per objective: `click` (default) or `landing_page_view` on Traffic; `reach` on Reach; `engaged_view` (6-second focused view, default) or `engaged_view_15s` on Video views.
	OptimizationGoal *string `json:"optimization_goal,omitempty"`
	// `lowest_cost` spends the budget for the most results; `cost_cap` keeps the cost per result around `bid_amount`. Every ad group of a campaign with a budget (CBO) bids the way its first one does.
	BidStrategy *string `json:"bid_strategy,omitempty"`
	// Required with `cost_cap`, in the account's currency: per click, per thousand impressions, per view or per landing page view, following the goal.
	BidAmount *float64 `json:"bid_amount,omitempty"`
	// Reach only: how many times one person sees the ad in `days`. Without it, 3 times every 7 days.
	Frequency *AdsTikTokAdsetInputFrequency `json:"frequency,omitempty"`
}

// AdsTikTokAdsetInputFrequency: Reach only: how many times one person sees the ad in `days`. Without it, 3 times every 7 days.
type AdsTikTokAdsetInputFrequency struct {
	// At most 3 a day.
	Impressions int `json:"impressions"`
	Days        int `json:"days"`
}

// AdsTikTokCampaignInput: A new TikTok Ads campaign. With `budget` (daily or lifetime), TikTok shares it among the ad groups (CBO) and they take none; without it, each ad group carries its own.
type AdsTikTokCampaignInput struct {
	// `traffic` (clicks to a site), `reach` (people reached) or `video_views` (focused views). It does not change afterwards.
	Objective string `json:"objective"`
}

type AdsTreeRequest struct {
	// The ad's name, and that of the created levels that don't have one.
	Name string `json:"name"`
	// The tree's final state. Everything is created paused and activated in the last step.
	Status *string `json:"status,omitempty"`
	// `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget…
	Campaign any `json:"campaign,omitempty"`
	// `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the…
	Adset any `json:"adset"`
	// `AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads.
	Ad any `json:"ad"`
}

type AdsTreeRequestAdsetVariant1 struct {
	ID string `json:"id"`
}

type AdsTreeRequestAdsetVariant2 struct {
	Name     *string                              `json:"name,omitempty"`
	Budget   *AdsBudgetInput                      `json:"budget,omitempty"`
	Schedule *AdsTreeRequestAdsetVariant2Schedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
	Targeting   *AdsTreeRequestAdsetVariant2Targeting   `json:"targeting,omitempty"`
	FacebookAds *AdsTreeRequestAdsetVariant2FacebookAds `json:"facebook_ads,omitempty"`
	TiktokAds   *AdsTikTokAdsetInput                    `json:"tiktok_ads,omitempty"`
}

type AdsTreeRequestAdsetVariant2FacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                          `json:"bid_amount,omitempty"`
	Placements *AdsTreeRequestAdsetVariant2FacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *AdsTreeRequestAdsetVariant2FacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type AdsTreeRequestAdsetVariant2FacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type AdsTreeRequestAdsetVariant2FacebookAdsTargeting struct {
	Interests               []any `json:"interests,omitempty"`
	CustomAudiences         []any `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *bool `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type AdsTreeRequestAdsetVariant2Schedule struct {
	Start *string `json:"start,omitempty"`
	End   *string `json:"end,omitempty"`
}

// AdsTreeRequestAdsetVariant2Targeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
type AdsTreeRequestAdsetVariant2Targeting struct {
	Countries []string `json:"countries,omitempty"`
	AgeMin    *int     `json:"age_min,omitempty"`
	AgeMax    *int     `json:"age_max,omitempty"`
	Genders   []string `json:"genders,omitempty"`
}

type AdsTreeRequestCampaignVariant1 struct {
	ID string `json:"id"`
}

type AdsTreeRequestCampaignVariant2 struct {
	Name          *string                                    `json:"name,omitempty"`
	Budget        *AdsBudgetInput                            `json:"budget,omitempty"`
	FacebookAds   *AdsTreeRequestCampaignVariant2FacebookAds `json:"facebook_ads,omitempty"`
	GoogleAdwords *AdsGoogleCampaignInput                    `json:"google_adwords,omitempty"`
	TiktokAds     *AdsTikTokCampaignInput                    `json:"tiktok_ads,omitempty"`
}

type AdsTreeRequestCampaignVariant2FacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *float64 `json:"spend_cap,omitempty"`
}

type AdsValidation struct {
	Data AdsValidationData `json:"data"`
}

type AdsValidationData struct {
	Results []AdsValidationDataResultsItem `json:"results,omitempty"`
	// `false` on TikTok Ads, which has no dry run: each level is checked against the account without writing anything. Absent where the integration ran its own dry run.
	IntegrationDryRun *bool `json:"integration_dry_run,omitempty"`
}

type AdsValidationDataResultsItem struct {
	Level *string `json:"level,omitempty"`
	// `skipped`: the level depends on a parent that doesn't exist at the integration yet, and is only validated on the real creation.
	Status *string `json:"status,omitempty"`
}

// AllowedTools: What a toolkit connection lets a tool execution do. A tool is allowed when its `access` is in `access`, or its slug is in `tools`, or `recommended` is `true` and the tool is one of the toolkit's `recommended`. The three keys are optional, but at least one has to allow something: `{ "recommended": f…
type AllowedTools struct {
	// Allows every tool whose `access` is in the list. The five values together allow every tool of the toolkit.
	Access []string `json:"access,omitempty"`
	// Slugs of tools of the connection's toolkit, each allowed whatever its `access`. A `deprecated` tool is accepted; a tool of another toolkit is refused with 422.
	Tools []string `json:"tools,omitempty"`
	// `true` allows the tools the toolkit marks as `recommended`: the reading of its main resources and the action that is the reason to use the app, which can be a sending one (`gmail_send_message` is recommended). The set follows the toolkit's spec and can change when the spec is updated; to fix it, li…
	Recommended *bool `json:"recommended,omitempty"`
}

// Audience: A custom audience of the account. The `id` goes in `targeting.custom_audiences`.
type Audience struct {
	ID              *string                  `json:"id,omitempty"`
	Name            *string                  `json:"name,omitempty"`
	Subtype         *string                  `json:"subtype,omitempty"`
	ApproximateSize *AudienceApproximateSize `json:"approximate_size,omitempty"`
}

type AudienceApproximateSize struct {
	Lower *int `json:"lower,omitempty"`
	Upper *int `json:"upper,omitempty"`
}

type BoostAdsPostParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// The ad's name, and that of the created levels that don't have one.
	Name string `json:"name"`
	// The tree's final state. Everything is created paused and activated in the last step.
	Status *string `json:"status,omitempty"`
	// `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent.
	Campaign any `json:"campaign,omitempty"`
	// `{"id": …}` uses an existing ad set; without `id`, describes the one to be created.
	Adset any             `json:"adset"`
	Ad    AdsBoostAdInput `json:"ad"`
}

type BoostAdsPostParamsAdsetVariant1 struct {
	ID string `json:"id"`
}

type BoostAdsPostParamsAdsetVariant2 struct {
	Name     *string                                  `json:"name,omitempty"`
	Budget   *Nullable[AdsBudgetInput]                `json:"budget,omitempty"`
	Schedule *BoostAdsPostParamsAdsetVariant2Schedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
	Targeting   *BoostAdsPostParamsAdsetVariant2Targeting   `json:"targeting,omitempty"`
	FacebookAds *BoostAdsPostParamsAdsetVariant2FacebookAds `json:"facebook_ads,omitempty"`
}

type BoostAdsPostParamsAdsetVariant2FacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                              `json:"bid_amount,omitempty"`
	Placements *BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting struct {
	Interests               []any           `json:"interests,omitempty"`
	CustomAudiences         []any           `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any           `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *Nullable[bool] `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type BoostAdsPostParamsAdsetVariant2Schedule struct {
	Start *Nullable[string] `json:"start,omitempty"`
	End   *Nullable[string] `json:"end,omitempty"`
}

// BoostAdsPostParamsAdsetVariant2Targeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
type BoostAdsPostParamsAdsetVariant2Targeting struct {
	Countries []string       `json:"countries,omitempty"`
	AgeMin    *Nullable[int] `json:"age_min,omitempty"`
	AgeMax    *Nullable[int] `json:"age_max,omitempty"`
	Genders   []string       `json:"genders,omitempty"`
}

type BoostAdsPostParamsCampaignVariant1 struct {
	ID string `json:"id"`
}

type BoostAdsPostParamsCampaignVariant2 struct {
	Name        *string                                        `json:"name,omitempty"`
	Budget      *Nullable[AdsBudgetInput]                      `json:"budget,omitempty"`
	FacebookAds *BoostAdsPostParamsCampaignVariant2FacebookAds `json:"facebook_ads,omitempty"`
}

type BoostAdsPostParamsCampaignVariant2FacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *Nullable[float64] `json:"spend_cap,omitempty"`
}

type BoostAdsPostResponse struct {
	Data AdsAd `json:"data"`
}

type CompleteMediaUploadResponse struct {
	Media MediaMedia `json:"media"`
}

type ConnectIntegrationSessionAccountsParams struct {
	// The `source_id` of each chosen account, as listed by `GET` on this path. Up to 20 per call.
	SourceIds []string `json:"source_ids"`
}

type ConnectIntegrationSessionAccountsResponse struct {
	Data []CustomerIntegration `json:"data"`
}

// ConversionAction: A conversion action of the Google Ads account, enabled. Bidding optimizes for the ones with `primary_for_goal`.
type ConversionAction struct {
	ID   *string `json:"id,omitempty"`
	Name *string `json:"name,omitempty"`
	// Google's category, lowercase: `purchase`, `lead`, `page_view`…
	Category *string `json:"category,omitempty"`
	// Where it is measured, lowercase: `webpage`, `upload_clicks`, `google_analytics_4_custom`…
	Type           *string `json:"type,omitempty"`
	PrimaryForGoal *bool   `json:"primary_for_goal,omitempty"`
}

type CreateAdsAdsetParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// The campaign, by its `id` or by the Connect `uuid`.
	CampaignID string                        `json:"campaign_id"`
	Name       string                        `json:"name"`
	Status     *string                       `json:"status,omitempty"`
	Budget     *Nullable[AdsBudgetInput]     `json:"budget,omitempty"`
	Schedule   *CreateAdsAdsetParamsSchedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
	Targeting   *CreateAdsAdsetParamsTargeting   `json:"targeting,omitempty"`
	FacebookAds *CreateAdsAdsetParamsFacebookAds `json:"facebook_ads,omitempty"`
	TiktokAds   *AdsTikTokAdsetInput             `json:"tiktok_ads,omitempty"`
}

type CreateAdsAdsetParamsFacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                   `json:"bid_amount,omitempty"`
	Placements *CreateAdsAdsetParamsFacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *CreateAdsAdsetParamsFacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type CreateAdsAdsetParamsFacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type CreateAdsAdsetParamsFacebookAdsTargeting struct {
	Interests               []any           `json:"interests,omitempty"`
	CustomAudiences         []any           `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any           `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *Nullable[bool] `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type CreateAdsAdsetParamsSchedule struct {
	Start *Nullable[string] `json:"start,omitempty"`
	End   *Nullable[string] `json:"end,omitempty"`
}

// CreateAdsAdsetParamsTargeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
type CreateAdsAdsetParamsTargeting struct {
	Countries []string       `json:"countries,omitempty"`
	AgeMin    *Nullable[int] `json:"age_min,omitempty"`
	AgeMax    *Nullable[int] `json:"age_max,omitempty"`
	Genders   []string       `json:"genders,omitempty"`
}

type CreateAdsAdsetResponse struct {
	Data AdsAdset `json:"data"`
}

type CreateAdsCampaignParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string                              `query:"customer_integration" json:"-"`
	Name                string                              `json:"name"`
	Status              *string                             `json:"status,omitempty"`
	Budget              *Nullable[AdsBudgetInput]           `json:"budget,omitempty"`
	FacebookAds         *CreateAdsCampaignParamsFacebookAds `json:"facebook_ads,omitempty"`
	GoogleAdwords       *AdsGoogleCampaignInput             `json:"google_adwords,omitempty"`
	TiktokAds           *AdsTikTokCampaignInput             `json:"tiktok_ads,omitempty"`
}

type CreateAdsCampaignParamsFacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *Nullable[float64] `json:"spend_cap,omitempty"`
}

type CreateAdsCampaignResponse struct {
	Data AdsCampaign `json:"data"`
}

type CreateAdsCustomConversionParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Name                string `json:"name"`
	// Required: the integration refuses the creation without the pixel behind the rule.
	PixelID string `json:"pixel_id"`
	// Exactly one of the two keys.
	Rule any `json:"rule"`
	// The conversion category, from `custom_event_types` in `GET /ads/options`. The integration accepts a closed set, so a value outside it is refused with `422` and the list, instead of refused by the integration with no explanation. Omitted, the integration receives `OTHER`.
	EventType *string `json:"event_type,omitempty"`
}

type CreateAdsCustomConversionResponse struct {
	Data CustomConversion `json:"data"`
}

type CreateAdsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// The ad's name, and that of the created levels that don't have one.
	Name string `json:"name"`
	// The tree's final state. Everything is created paused and activated in the last step.
	Status *string `json:"status,omitempty"`
	// `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget…
	Campaign any `json:"campaign,omitempty"`
	// `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the…
	Adset any `json:"adset"`
	// `AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads.
	Ad any `json:"ad"`
}

type CreateAdsParamsAdsetVariant1 struct {
	ID string `json:"id"`
}

type CreateAdsParamsAdsetVariant2 struct {
	Name     *string                               `json:"name,omitempty"`
	Budget   *Nullable[AdsBudgetInput]             `json:"budget,omitempty"`
	Schedule *CreateAdsParamsAdsetVariant2Schedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
	Targeting   *CreateAdsParamsAdsetVariant2Targeting   `json:"targeting,omitempty"`
	FacebookAds *CreateAdsParamsAdsetVariant2FacebookAds `json:"facebook_ads,omitempty"`
	TiktokAds   *AdsTikTokAdsetInput                     `json:"tiktok_ads,omitempty"`
}

type CreateAdsParamsAdsetVariant2FacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                           `json:"bid_amount,omitempty"`
	Placements *CreateAdsParamsAdsetVariant2FacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *CreateAdsParamsAdsetVariant2FacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type CreateAdsParamsAdsetVariant2FacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type CreateAdsParamsAdsetVariant2FacebookAdsTargeting struct {
	Interests               []any           `json:"interests,omitempty"`
	CustomAudiences         []any           `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any           `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *Nullable[bool] `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type CreateAdsParamsAdsetVariant2Schedule struct {
	Start *Nullable[string] `json:"start,omitempty"`
	End   *Nullable[string] `json:"end,omitempty"`
}

// CreateAdsParamsAdsetVariant2Targeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
type CreateAdsParamsAdsetVariant2Targeting struct {
	Countries []string       `json:"countries,omitempty"`
	AgeMin    *Nullable[int] `json:"age_min,omitempty"`
	AgeMax    *Nullable[int] `json:"age_max,omitempty"`
	Genders   []string       `json:"genders,omitempty"`
}

type CreateAdsParamsCampaignVariant1 struct {
	ID string `json:"id"`
}

type CreateAdsParamsCampaignVariant2 struct {
	Name          *string                                     `json:"name,omitempty"`
	Budget        *Nullable[AdsBudgetInput]                   `json:"budget,omitempty"`
	FacebookAds   *CreateAdsParamsCampaignVariant2FacebookAds `json:"facebook_ads,omitempty"`
	GoogleAdwords *AdsGoogleCampaignInput                     `json:"google_adwords,omitempty"`
	TiktokAds     *AdsTikTokCampaignInput                     `json:"tiktok_ads,omitempty"`
}

type CreateAdsParamsCampaignVariant2FacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *Nullable[float64] `json:"spend_cap,omitempty"`
}

type CreateAdsResponse struct {
	Data any `json:"data"`
}

type CreateCustomerParams struct {
	// Customer name. Doesn't need to be unique.
	Name string `json:"name"`
}

type CreateCustomerResponse struct {
	Customer CustomerCreated `json:"customer"`
}

type CreateCustomerToolkitParams struct {
	// An enabled toolkit with an `api_key` or `basic` mode.
	ToolkitSlug string `json:"toolkit_slug"`
	// The end customer's API key. Only in `api_key` mode.
	Key *string `json:"key,omitempty"`
	// The first part of the credential (an email, in Jira). Only in `basic` mode.
	Username *string `json:"username,omitempty"`
	// The second part of the credential (the API token, in Jira). Only in `basic` mode.
	Password *string `json:"password,omitempty"`
	// Each host variable's value, by name. A single subdomain label: `^[a-z0-9][a-z0-9-]{0,62}$`.
	BaseURLParams map[string]string `json:"base_url_params,omitempty"`
	// The name of the connection, for a toolkit whose app does not identify the account: the connection's `source_id` is then `fp_` and a fingerprint of the credential. Without it, the connection takes the toolkit's name followed by `····` and the last 4 characters of the key, or of the password in `basi…
	SourceName   *Nullable[string] `json:"source_name,omitempty"`
	AllowedTools *AllowedTools     `json:"allowed_tools,omitempty"`
}

type CreateCustomerToolkitResponse struct {
	CustomerToolkit CustomerToolkit `json:"customer_toolkit"`
}

type CreateIntegrationSessionParams struct {
	// Where to send the customer at the end of authorization. Only `http` and `https`.
	RedirectURL *string `json:"redirect_url,omitempty"`
	// Language of the authorization screen.
	Locale *string `json:"locale,omitempty"`
	// Minutes the session link stays valid, up to 1440 (24 hours). A session also stops opening once the account loses API access.
	ExpiresInMinutes *int `json:"expires_in_minutes,omitempty"`
	// Closes the tab when finished, instead of redirecting.
	CloseOnFinish               *bool `json:"close_on_finish,omitempty"`
	EnableMultiAccountSelection *bool `json:"enable_multi_account_selection,omitempty"`
	// Only `http` and `https`.
	LimitReachedURL *string `json:"limit_reached_url,omitempty"`
	// Restrictions applied during authorization. An unsupported name isn't refused here: it fails later, inside the screen.
	Limits []ResourceLimit `json:"limits,omitempty"`
	// Opens the session on a toolkit (`slug` from `GET /toolkits`) instead of the platform catalog: the screen is the toolkit's credential form, or the app's consent when it connects via OAuth. Doesn't accept `source_slug` alongside. A toolkit with `oauth2` mode only connects through consent with your ap…
	ToolkitSlug  *string       `json:"toolkit_slug,omitempty"`
	AllowedTools *AllowedTools `json:"allowed_tools,omitempty"`
	// Opens the session directly on a platform. Only takes effect together with `source_ids` or with `skip_session_screen`.
	SourceSlug *string `json:"source_slug,omitempty"`
	// Takes the customer from `session_link` straight to the consent of the `source_slug` platform, with no Connect screen. Requires `source_slug`, and doesn't accept `toolkit_slug` or `source_ids`. Only platforms whose whole connection is one OAuth that returns accounts accept it: the others answer 422…
	SkipSessionScreen *bool `json:"skip_session_screen,omitempty"`
	// Already known accounts, to reuse authorization across customers of the same merchant.
	SourceIds []CreateIntegrationSessionParamsSourceIdsItem `json:"source_ids,omitempty"`
}

type CreateIntegrationSessionParamsSourceIdsItem struct {
	CustomerUUID string `json:"customer_uuid"`
	SourceID     string `json:"source_id"`
}

type CreateIntegrationSessionResponse struct {
	IntegrationSession IntegrationSession `json:"integration_session"`
}

type CreateMediaParams struct {
	// Up to 8 MB. The type is read from the content.
	File File `form:"file" json:"-"`
}

type CreateMediaResponse struct {
	Media MediaMedia `json:"media"`
}

type CreateMerchantCredentialParams = any

type CreateMerchantCredentialParamsBodyVariant1 struct {
	// Your Meta app's App ID; for `instagram`, the Instagram app's.
	ClientID string `json:"client_id"`
	// Your Meta app's App Secret; for `instagram`, the Instagram app's. Stored encrypted and never returned.
	ClientSecret string `json:"client_secret"`
	// Only if you prefer to receive the callback on your domain and redirect from there to the `callback_url`. Must be `https`. If blank, Meta redirects straight to the `callback_url`.
	RedirectURL *Nullable[string] `json:"redirect_url,omitempty"`
	// Replaces the entire list of permissions requested at consent, including publishing ones. If blank, the default list applies.
	Scopes *Nullable[[]string] `json:"scopes,omitempty"`
}

type CreateMerchantCredentialResponse struct {
	Credential any `json:"credential,omitempty"`
}

type CreatePinterestBoardParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// Required without `customer_integration`.
	SourceName  *string           `json:"source_name,omitempty"`
	Name        string            `json:"name"`
	Description *Nullable[string] `json:"description,omitempty"`
	Privacy     *Nullable[string] `json:"privacy,omitempty"`
}

type CreatePinterestBoardResponse struct {
	Board PostsPinterestBoard `json:"board"`
}

type CreatePostParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	IntegrationSlug     *string `json:"integration_slug,omitempty"`
	SourceName          *string `json:"source_name,omitempty"`
	// Disambiguates the account when it's connected and active under more than one login of the network (e.g. `instagram` and `instagram_business`). Without it, that case is refused with `integration_ambiguous`.
	SourceID *Nullable[string] `json:"source_id,omitempty"`
	// The post's id in your system.
	ExternalReference string `json:"external_reference"`
	Format            string `json:"format"`
	// Per-network limit above. Stories carry no caption.
	Caption *Nullable[string] `json:"caption,omitempty"`
	// Required, except for text feed posts on Facebook, Threads, LinkedIn and Google Business Profile.
	Media []CreatePostParamsMediaItem `json:"media,omitempty"`
	// Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`.
	Instagram *CreatePostParamsInstagram `json:"instagram,omitempty"`
	// Facebook (Page) options. Feed: `link` (a post with a link carries no media). Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks) and `is_ai_generated`.
	Facebook *CreatePostParamsFacebook `json:"facebook,omitempty"`
	// Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the…
	Threads *CreatePostParamsThreads `json:"threads,omitempty"`
	// LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document.
	Linkedin *CreatePostParamsLinkedin `json:"linkedin,omitempty"`
	// Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`.
	Pinterest *CreatePostParamsPinterest `json:"pinterest,omitempty"`
	// YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refus…
	Youtube *CreatePostParamsYoutube `json:"youtube,omitempty"`
	// TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent.
	Tiktok *CreatePostParamsTiktok `json:"tiktok,omitempty"`
	// Google Business Profile options. The fields depend on `topic_type`.
	GoogleMyBusiness *CreatePostParamsGoogleMyBusiness `json:"google_my_business,omitempty"`
}

// CreatePostParamsFacebook: Facebook (Page) options. Feed: `link` (a post with a link carries no media). Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks) and `is_ai_generated`.
type CreatePostParamsFacebook struct {
	Link     *string `json:"link,omitempty"`
	Title    *string `json:"title,omitempty"`
	CoverURL *string `json:"cover_url,omitempty"`
	// Shows the AI info label on the reel. Reels only.
	IsAiGenerated *bool `json:"is_ai_generated,omitempty"`
}

// CreatePostParamsGoogleMyBusiness: Google Business Profile options. The fields depend on `topic_type`.
type CreatePostParamsGoogleMyBusiness struct {
	// `STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused.
	TopicType *string `json:"topic_type,omitempty"`
	// BCP 47 tag of the text, such as `pt-BR`.
	LanguageCode *string `json:"language_code,omitempty"`
	// `EVENT` and `OFFER` only, and required there.
	Title *string `json:"title,omitempty"`
	// `EVENT` and `OFFER` only, and required there. `Y-m-d`.
	StartDate *string `json:"start_date,omitempty"`
	// `EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day.
	StartTime *string `json:"start_time,omitempty"`
	// `EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start.
	EndDate *string `json:"end_date,omitempty"`
	// `EVENT` and `OFFER` only. `H:i`, with `start_time`.
	EndTime *string `json:"end_time,omitempty"`
	// `OFFER` only.
	CouponCode *string `json:"coupon_code,omitempty"`
	// `OFFER` only. Where the offer is redeemed.
	RedeemOnlineURL *string `json:"redeem_online_url,omitempty"`
	// `OFFER` only.
	TermsConditions *string `json:"terms_conditions,omitempty"`
	// `STANDARD` and `EVENT` only. The button, with `cta_url`.
	CtaType *string `json:"cta_type,omitempty"`
	// `STANDARD` and `EVENT` only. Where the button leads, with `cta_type`.
	CtaURL *string `json:"cta_url,omitempty"`
}

// CreatePostParamsInstagram: Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`.
type CreatePostParamsInstagram struct {
	Collaborators []string `json:"collaborators,omitempty"`
	LocationID    *string  `json:"location_id,omitempty"`
	ShareToFeed   *bool    `json:"share_to_feed,omitempty"`
	CoverURL      *string  `json:"cover_url,omitempty"`
	// Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound.
	AudioID                 *string `json:"audio_id,omitempty"`
	AudioVolume             *int    `json:"audio_volume,omitempty"`
	VideoVolume             *int    `json:"video_volume,omitempty"`
	TrialGraduationStrategy *string `json:"trial_graduation_strategy,omitempty"`
	FirstComment            *string `json:"first_comment,omitempty"`
	CommentsDisabled        *bool   `json:"comments_disabled,omitempty"`
	// Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item.
	IsAiGenerated *bool `json:"is_ai_generated,omitempty"`
}

// CreatePostParamsLinkedin: LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document.
type CreatePostParamsLinkedin struct {
	Title *string `json:"title,omitempty"`
}

type CreatePostParamsMediaItem struct {
	Type string `json:"type"`
	// `https://`, public, downloadable by the network.
	URL     string            `json:"url"`
	AltText *Nullable[string] `json:"alt_text,omitempty"`
	// Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags.
	UserTags *Nullable[[]CreatePostParamsMediaItemUserTagsItem] `json:"user_tags,omitempty"`
}

type CreatePostParamsMediaItemUserTagsItem struct {
	// Without `@`. Letters, numbers, periods, and underscores.
	Username string   `json:"username"`
	X        *float64 `json:"x,omitempty"`
	Y        *float64 `json:"y,omitempty"`
}

// CreatePostParamsPinterest: Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`.
type CreatePostParamsPinterest struct {
	BoardID        *string `json:"board_id,omitempty"`
	BoardSectionID *string `json:"board_section_id,omitempty"`
	Title          *string `json:"title,omitempty"`
	Link           *string `json:"link,omitempty"`
}

// CreatePostParamsThreads: Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the…
type CreatePostParamsThreads struct {
	ReplyControl   *string `json:"reply_control,omitempty"`
	LinkAttachment *string `json:"link_attachment,omitempty"`
	// No periods and no `&`.
	TopicTag     *string `json:"topic_tag,omitempty"`
	FirstComment *string `json:"first_comment,omitempty"`
	// Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`.
	IsGhostPost *bool `json:"is_ghost_post,omitempty"`
	// Shows the AI-generated label on the post. Not on a ghost post.
	IsMadeWithAi *bool `json:"is_made_with_ai,omitempty"`
	// Replies wait for the account's approval before they show. Not on a ghost post.
	EnableReplyApprovals *bool `json:"enable_reply_approvals,omitempty"`
	// Hides the image, video or every carousel item behind a spoiler. Needs media.
	IsSpoilerMedia *bool `json:"is_spoiler_media,omitempty"`
	// Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post.
	AllowlistedCountryCodes []string `json:"allowlisted_country_codes,omitempty"`
	// Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap.
	TextEntities []CreatePostParamsThreadsTextEntitiesItem `json:"text_entities,omitempty"`
	// A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post.
	PollAttachment *CreatePostParamsThreadsPollAttachment `json:"poll_attachment,omitempty"`
	// Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`.
	TextAttachment *CreatePostParamsThreadsTextAttachment `json:"text_attachment,omitempty"`
}

// CreatePostParamsThreadsPollAttachment: A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post.
type CreatePostParamsThreadsPollAttachment struct {
	OptionA string  `json:"option_a"`
	OptionB string  `json:"option_b"`
	OptionC *string `json:"option_c,omitempty"`
	OptionD *string `json:"option_d,omitempty"`
}

// CreatePostParamsThreadsTextAttachment: Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`.
type CreatePostParamsThreadsTextAttachment struct {
	Plaintext         string  `json:"plaintext"`
	LinkAttachmentURL *string `json:"link_attachment_url,omitempty"`
}

type CreatePostParamsThreadsTextEntitiesItem struct {
	EntityType *string `json:"entity_type,omitempty"`
	Offset     int     `json:"offset"`
	Length     int     `json:"length"`
}

// CreatePostParamsTiktok: TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent.
type CreatePostParamsTiktok struct {
	// Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`.
	PrivacyLevel   *string `json:"privacy_level,omitempty"`
	DisableComment *bool   `json:"disable_comment,omitempty"`
	// Video only.
	DisableDuet *bool `json:"disable_duet,omitempty"`
	// Video only.
	DisableStitch *bool `json:"disable_stitch,omitempty"`
	// Branded content, for a third party. Cannot be `SELF_ONLY`.
	BrandContent *bool `json:"brand_content,omitempty"`
	// Content of the account's own brand.
	BrandOrganic *bool `json:"brand_organic,omitempty"`
	// AI-generated content: TikTok labels the post as such. Video and photo.
	AiGenerated *bool `json:"ai_generated,omitempty"`
	// `photo` only.
	Title *string `json:"title,omitempty"`
	// Video only. The cover frame, in milliseconds.
	CoverTimestampMs *int `json:"cover_timestamp_ms,omitempty"`
	// Video on `tiktok_business` only. Cover image.
	CoverURL *string `json:"cover_url,omitempty"`
	// `photo` only.
	AutoAddMusic *bool `json:"auto_add_music,omitempty"`
	// `photo` only. Position of the cover image in `media`.
	PhotoCoverIndex *int `json:"photo_cover_index,omitempty"`
	// Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`.
	MusicSoundID *string `json:"music_sound_id,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`.
	MusicSoundVolume *int `json:"music_sound_volume,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`.
	OriginalSoundVolume *int `json:"original_sound_volume,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds.
	MusicSoundStart *int `json:"music_sound_start,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`.
	MusicSoundEnd *int `json:"music_sound_end,omitempty"`
}

// CreatePostParamsYoutube: YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refus…
type CreatePostParamsYoutube struct {
	// No `<` and `>`.
	Title             *string  `json:"title,omitempty"`
	PrivacyStatus     *string  `json:"privacy_status,omitempty"`
	CategoryID        *string  `json:"category_id,omitempty"`
	Tags              []string `json:"tags,omitempty"`
	MadeForKids       *bool    `json:"made_for_kids,omitempty"`
	NotifySubscribers *bool    `json:"notify_subscribers,omitempty"`
	CoverURL          *string  `json:"cover_url,omitempty"`
	// Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video.
	ContainsSyntheticMedia *bool `json:"contains_synthetic_media,omitempty"`
}

type CreatePostResponse struct {
	Post PostsPost `json:"post"`
}

type CreateSharedIntegrationSessionParams struct {
	// Where your customer returns when done.
	RedirectURL string `json:"redirect_url"`
	// The integration slug, as in `GET /merchants/settings`.
	SourceSlug string `json:"source_slug"`
	// One pair per customer of yours.
	SourceIds []CreateSharedIntegrationSessionParamsSourceIdsItem `json:"source_ids"`
}

type CreateSharedIntegrationSessionParamsSourceIdsItem struct {
	CustomerUUID string `json:"customer_uuid"`
	// The source account id to link to that customer.
	SourceID string `json:"source_id"`
}

type CreateSharedIntegrationSessionResponse struct {
	IntegrationSession *IntegrationSession `json:"integration_session,omitempty"`
}

type CreateWebhookEndpointParams struct {
	// `https` address that will receive the events. We refuse `http`, internal or private-network addresses, and the same address twice in the same account.
	URL string `json:"url"`
	// Which events this address receives.
	Events []WebhookEventType `json:"events"`
	// A name so you can recognize the endpoint.
	Description *Nullable[string] `json:"description,omitempty"`
}

type CreateWebhookEndpointResponse struct {
	WebhookEndpoint WebhookEndpoint `json:"webhook_endpoint"`
}

type CreateWebhookSubscriptionParams struct {
	// `https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account.
	URL string `json:"url"`
	// Which events this address receives.
	Events []string `json:"events"`
	// An inactive registration still exists and stops receiving.
	IsActive *bool `json:"is_active,omitempty"`
}

type CreateWebhookSubscriptionResponse struct {
	WebhookSubscription *WebhookSubscription `json:"webhook_subscription,omitempty"`
}

type CreativeLibraryItem struct {
	Type string `json:"type"`
	// Image hash, for `media[].hash`.
	Hash *string `json:"hash,omitempty"`
	// Video id, for `media[].id`.
	ID           *string  `json:"id,omitempty"`
	Name         *string  `json:"name,omitempty"`
	URL          *string  `json:"url,omitempty"`
	ThumbnailURL *string  `json:"thumbnail_url,omitempty"`
	Width        *int     `json:"width,omitempty"`
	Height       *int     `json:"height,omitempty"`
	Length       *float64 `json:"length,omitempty"`
	CreatedTime  *string  `json:"created_time,omitempty"`
	// Google Ads: the asset id, for `ad.google_adwords.images[].asset_id` or `video_asset_ids`.
	AssetID *string `json:"asset_id,omitempty"`
	// TikTok Ads: the image id, for `ad.tiktok_ads.cover_image_id`.
	ImageID *string `json:"image_id,omitempty"`
	// Google Ads: the YouTube video id. TikTok Ads: the video id, for `ad.tiktok_ads.video_id`.
	VideoID *string `json:"video_id,omitempty"`
}

// CustomConversion: A custom conversion. The `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.
type CustomConversion struct {
	ID   *string `json:"id,omitempty"`
	Name *string `json:"name,omitempty"`
	// Always lowercase, like every enum in this API.
	EventType     *string `json:"event_type,omitempty"`
	PixelID       *string `json:"pixel_id,omitempty"`
	IsUnavailable *bool   `json:"is_unavailable,omitempty"`
}

// CustomConversionCreateRequest: A custom conversion is defined by the **rule** that decides when it fires, and the rule is what you send. One of the two forms at a time.
type CustomConversionCreateRequest struct {
	Name string `json:"name"`
	// Required: the integration refuses the creation without the pixel behind the rule.
	PixelID string `json:"pixel_id"`
	// Exactly one of the two keys.
	Rule any `json:"rule"`
	// The conversion category, from `custom_event_types` in `GET /ads/options`. The integration accepts a closed set, so a value outside it is refused with `422` and the list, instead of refused by the integration with no explanation. Omitted, the integration receives `OTHER`.
	EventType *string `json:"event_type,omitempty"`
}

type Customer struct {
	UUID      string `json:"uuid"`
	Name      string `json:"name"`
	CreatedAt string `json:"created_at"`
	UpdatedAt string `json:"updated_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	TrialEndsAt *string `json:"trial_ends_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	IsPaying bool `json:"is_paying"`
	// Merchant name, not an object.
	Merchant string `json:"merchant"`
}

type CustomerCreated struct {
	UUID      string `json:"uuid"`
	Name      string `json:"name"`
	CreatedAt string `json:"created_at"`
	UpdatedAt string `json:"updated_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	TrialEndsAt *string `json:"trial_ends_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	IsPaying bool `json:"is_paying"`
	// Merchant name, not an object.
	Merchant string `json:"merchant"`
	// 64 hexadecimal characters. The value of this customer's `x-customer-token` header. **Returned only here, and unrecoverable.**
	APIToken string `json:"api_token"`
}

type CustomerIntegration struct {
	UUID string `json:"uuid"`
	// Account identifier on the source platform.
	SourceID string `json:"source_id"`
	// Connected account name.
	SourceName string            `json:"source_name"`
	Status     IntegrationStatus `json:"status"`
	CreatedAt  string            `json:"created_at"`
	UpdatedAt  string            `json:"updated_at"`
	// Present only on ad platforms that report currency.
	Currency *string `json:"currency,omitempty"`
	Email    *string `json:"email,omitempty"`
	// The account's profile picture, ready to use in an <img>. Filled for Facebook Pages and for Meta Ads accounts, which use the picture of the Page they advertise. It's null on other platforms and in the first moments after integrating, while the picture is fetched.
	ProfilePictureURL *string                        `json:"profile_picture_url,omitempty"`
	Integration       CustomerIntegrationIntegration `json:"integration"`
}

type CustomerIntegrationIntegration struct {
	Name string `json:"name"`
	Slug string `json:"slug"`
}

// CustomerToolkit: An app account linked through a toolkit. The stored credential never shows up. `allowed_tools` is what the connection lets a tool execution do, always present, and `PATCH /customer-toolkits/{uuid}` changes it.
type CustomerToolkit struct {
	UUID    string                 `json:"uuid"`
	Toolkit CustomerToolkitToolkit `json:"toolkit"`
	// The account's identifier in the app, prefixed by the host variable's value when there is one (`acme:5b10ac8d`). When the app does not identify the account, `fp_` and a fingerprint of the credential: another key is another connection.
	SourceID string `json:"source_id"`
	// The account name, as the app identified it. When the app does not identify the account, the `source_name` typed in the session or sent to `POST /customer-toolkits`, or else the toolkit's name followed by `····` and the last 4 characters of the key or password when it has 16 characters or more.
	SourceName string `json:"source_name"`
	// `expired`: the merchant credential that authorized it was changed or removed, the app refused to renew the token, or the app refused the credential in Connect's daily check, in the check queued after a 401, or, for an OAuth connection Connect cannot check, in the execute itself. Reconnecting brings…
	Status string `json:"status"`
	// The host variables filled in on the connection. Empty when the host is fixed.
	BaseURLParams map[string]string `json:"base_url_params"`
	AllowedTools  AllowedTools      `json:"allowed_tools"`
	// When the token expires, in ISO-8601. Null when the app didn't report a validity, and always in `api_key` and `basic` modes.
	ExpiresAt *string `json:"expires_at"`
	CreatedAt string  `json:"created_at"`
	UpdatedAt string  `json:"updated_at"`
}

// CustomerToolkitRequest: The fields depend on the toolkit's auth mode, in `auth[].fields` of `GET /toolkits/{toolkit_slug}`: `key` for `api_key`; `username` and `password` for `basic`. `base_url_params` takes one entry per `base_url_params` variable of the toolkit. `allowed_tools` is optional: without it, a new connection…
type CustomerToolkitRequest struct {
	// An enabled toolkit with an `api_key` or `basic` mode.
	ToolkitSlug string `json:"toolkit_slug"`
	// The end customer's API key. Only in `api_key` mode.
	Key *string `json:"key,omitempty"`
	// The first part of the credential (an email, in Jira). Only in `basic` mode.
	Username *string `json:"username,omitempty"`
	// The second part of the credential (the API token, in Jira). Only in `basic` mode.
	Password *string `json:"password,omitempty"`
	// Each host variable's value, by name. A single subdomain label: `^[a-z0-9][a-z0-9-]{0,62}$`.
	BaseURLParams map[string]string `json:"base_url_params,omitempty"`
	// The name of the connection, for a toolkit whose app does not identify the account: the connection's `source_id` is then `fp_` and a fingerprint of the credential. Without it, the connection takes the toolkit's name followed by `····` and the last 4 characters of the key, or of the password in `basi…
	SourceName   *string       `json:"source_name,omitempty"`
	AllowedTools *AllowedTools `json:"allowed_tools,omitempty"`
}

type CustomerToolkitToolkit struct {
	Slug string `json:"slug"`
	Name string `json:"name"`
}

type CustomerWithIntegrations struct {
	UUID      string `json:"uuid"`
	Name      string `json:"name"`
	CreatedAt string `json:"created_at"`
	UpdatedAt string `json:"updated_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	TrialEndsAt *string `json:"trial_ends_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	IsPaying bool `json:"is_paying"`
	// Merchant name, not an object.
	Merchant     string                                     `json:"merchant"`
	Integrations []CustomerWithIntegrationsIntegrationsItem `json:"integrations"`
}

// CustomerWithIntegrationsAndToolkits: A customer as `GET /customers/integrations` lists it: its integrations and the toolkits it connected.
type CustomerWithIntegrationsAndToolkits struct {
	UUID string `json:"uuid"`
	Name string `json:"name"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	TrialEndsAt *string `json:"trial_ends_at"`
	// Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes.
	IsPaying     bool                                                  `json:"is_paying"`
	CreatedAt    string                                                `json:"created_at"`
	Integrations []CustomerWithIntegrationsAndToolkitsIntegrationsItem `json:"integrations"`
	// The customer's toolkit connections, an empty list when it connected none.
	Toolkits []CustomerWithIntegrationsAndToolkitsToolkitsItem `json:"toolkits"`
}

type CustomerWithIntegrationsAndToolkitsIntegrationsItem struct {
	// This is the uuid the metrics endpoints ask for.
	UUID string `json:"uuid"`
	// Platform name.
	Integration *string `json:"integration"`
	// Connected account name.
	Name   string                                                   `json:"name"`
	Slug   *string                                                  `json:"slug"`
	Status IntegrationStatus                                        `json:"status"`
	Icon   *CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon `json:"icon"`
}

type CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon struct {
	Name  *string `json:"name,omitempty"`
	Color *string `json:"color,omitempty"`
}

type CustomerWithIntegrationsAndToolkitsToolkitsItem struct {
	// The connection's `uuid`: the `customer_toolkit` of `POST /tools/{tool_slug}/execute` and the `{uuid}` of `/customer-toolkits/{uuid}`.
	UUID string `json:"uuid"`
	// The toolkit's `slug`.
	Slug string `json:"slug"`
	// The toolkit's name.
	Name string `json:"name"`
	// The connection's `source_name`, as in `GET /customer-toolkits/{uuid}`.
	SourceName string `json:"source_name"`
	// The connection's `status`, as in `GET /customer-toolkits/{uuid}`.
	Status       string       `json:"status"`
	AllowedTools AllowedTools `json:"allowed_tools"`
}

type CustomerWithIntegrationsIntegrationsItem struct {
	// This is the uuid the metrics endpoints ask for.
	UUID string `json:"uuid"`
	// Platform name.
	Integration *string `json:"integration"`
	// Connected account name.
	Name   string                                        `json:"name"`
	Slug   *string                                       `json:"slug"`
	Status IntegrationStatus                             `json:"status"`
	Icon   *CustomerWithIntegrationsIntegrationsItemIcon `json:"icon,omitempty"`
}

type CustomerWithIntegrationsIntegrationsItemIcon struct {
	Name  *string `json:"name,omitempty"`
	Color *string `json:"color,omitempty"`
}

type DeleteAdParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
}

type DeleteAdsAdsetParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
}

type DeleteAdsCampaignParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
}

type DeleteCustomerIntegrationParams struct {
	// `session_uuid` of a valid, unexpired integration session.
	SessionID string `query:"session_id" json:"-"`
}

type DeleteMerchantCredentialResponse struct {
	Message string `json:"message"`
	// How many active connections issued by the app were marked `expired`.
	InvalidatedConnections *int `json:"invalidated_connections,omitempty"`
}

type DeleteWebhookEndpointResponse struct {
	Success bool `json:"success"`
}

type DeliverAdsMediaParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Type                string `json:"type"`
	// Public https address. Image: JPEG or PNG.
	URL string `json:"url"`
	// Name in the account's library. Without it, the file name in the URL.
	Name *string `json:"name,omitempty"`
}

type DeliverAdsMediaResponse struct {
	Data DeliverAdsMediaResponseData `json:"data"`
}

type DeliverAdsMediaResponseData struct {
	Type   string `json:"type"`
	Status string `json:"status"`
	// Image only.
	Hash *string `json:"hash,omitempty"`
	// Video only.
	ID *string `json:"id,omitempty"`
}

type DeliverGoogleAdsMediaParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Type                string `json:"type"`
	// Public https address. Image: JPEG or PNG.
	URL string `json:"url"`
	// Name in the account's library. Without it, the file name in the URL.
	Name *string `json:"name,omitempty"`
}

type DeliverGoogleAdsMediaResponse struct {
	Data DeliverGoogleAdsMediaResponseData `json:"data"`
}

type DeliverGoogleAdsMediaResponseData struct {
	Type   string `json:"type"`
	Status string `json:"status"`
	// Video only: the upload to poll, or the asset of an imported YouTube video.
	ID *string `json:"id,omitempty"`
	// What ads name the file by. Absent for a video still processing.
	AssetID *string `json:"asset_id,omitempty"`
	// Imported YouTube videos only.
	VideoID *string `json:"video_id,omitempty"`
}

type DeliverTikTokAdsMediaParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Type                string `json:"type"`
	// Public https address. Image: JPEG or PNG.
	URL string `json:"url"`
	// Name in the account's library. Without it, the file name in the URL.
	Name *string `json:"name,omitempty"`
}

type DeliverTikTokAdsMediaResponse struct {
	Data DeliverTikTokAdsMediaResponseData `json:"data"`
}

type DeliverTikTokAdsMediaResponseData struct {
	Type   string `json:"type"`
	Status string `json:"status"`
	// Video only: the TikTok video id, to poll and then to name in ads.
	ID *string `json:"id,omitempty"`
	// Image only: what `ad.tiktok_ads.cover_image_id` names it by.
	ImageID *string `json:"image_id,omitempty"`
}

type DiscoveryListMeta struct {
	// Whether this response came from Connect's cache. Discovery is the module's longest cache (600 s), and `refresh=true` bypasses it.
	Cached bool `json:"cached"`
	// When the read was fetched from the integration. A newly published post only appears after this.
	CachedAt *string `json:"cached_at"`
}

type DuplicateAdParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Without a name, the integration assigns one. The copy is always created paused.
	Name *string `json:"name,omitempty"`
}

type DuplicateAdResponse struct {
	Data AdsAd `json:"data"`
}

type DuplicateAdsetParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Name                string `json:"name"`
	// Default `paused`.
	Status *string `json:"status,omitempty"`
	// The target campaign, by `id` or `uuid`. Without it, the copy stays in the source's campaign.
	CampaignID *string                       `json:"campaign_id,omitempty"`
	Budget     *Nullable[AdsBudgetInput]     `json:"budget,omitempty"`
	Schedule   *DuplicateAdsetParamsSchedule `json:"schedule,omitempty"`
}

type DuplicateAdsetParamsSchedule struct {
	Start *Nullable[string] `json:"start,omitempty"`
	End   *Nullable[string] `json:"end,omitempty"`
}

type DuplicateAdsetResponse struct {
	Data AdsAdset `json:"data"`
}

type DuplicateCampaignParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Name                string `json:"name"`
	// Default `paused`.
	Status *string                   `json:"status,omitempty"`
	Budget *Nullable[AdsBudgetInput] `json:"budget,omitempty"`
}

type DuplicateCampaignResponse struct {
	Data AdsCampaign `json:"data"`
}

type ExecuteToolParams struct {
	// The customer's connection, from `GET /customer-toolkits`. Must belong to the tool's toolkit and be `active`.
	CustomerToolkit string `json:"customer_toolkit"`
	// The tool's arguments, per its `input`. An object up to 64 KB; it goes to the app as it came.
	Arguments map[string]any `json:"arguments,omitempty"`
	// `summary` answers a successful JSON or text response as `{ summary, body }`, with the tool's `essentials` read on the app's body. A body larger than 2 MB (2,097,152 bytes) is not summarized: it is relayed as it came. Without `view`, the response is the app's body as it came.
	View *string `json:"view,omitempty"`
}

type ExecuteToolResponse = any

// ExecuteToolResponseVariant1: With `view: "summary"`.
type ExecuteToolResponseVariant1 struct {
	// `null` when the tool has no `essentials` or the body is not a JSON object or list.
	Summary *ToolExecutionSummary `json:"summary"`
	// The app's body, untransformed: the JSON it sent, or a string when it sent text. An integer beyond 64 bits comes as a string.
	Body any `json:"body"`
}

type FailureMessage struct {
	Success bool    `json:"success"`
	Message string  `json:"message"`
	Error   *string `json:"error,omitempty"`
}

// FormValidationError: The most common validation envelope: a map of field to list of messages.
type FormValidationError struct {
	Message   string              `json:"message"`
	ErrorCode string              `json:"error_code"`
	Errors    map[string][]string `json:"errors"`
	// Present when a refused field is an enum: lists, for each failed field, what was accepted. A nested field responds under its prefix: `targeting.genders` shows up as `targeting`.
	SupportedValues map[string][]string `json:"supported_values,omitempty"`
}

type GetAdParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect.
	Source *string `query:"source" json:"-"`
	// With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache.
	Refresh *bool `query:"refresh" json:"-"`
}

type GetAdResponse struct {
	Data AdsAd `json:"data"`
}

type GetAdsAdsetParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect.
	Source *string `query:"source" json:"-"`
	// With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache.
	Refresh *bool `query:"refresh" json:"-"`
}

type GetAdsAdsetResponse struct {
	Data AdsAdset `json:"data"`
}

type GetAdsCampaignParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect.
	Source *string `query:"source" json:"-"`
	// With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache.
	Refresh *bool `query:"refresh" json:"-"`
}

type GetAdsCampaignResponse struct {
	Data AdsCampaign `json:"data"`
}

type GetAdsOptionsParams struct {
	IntegrationSlug string `query:"integration_slug" json:"-"`
}

type GetCustomerIntegrationResponse struct {
	CustomerIntegration CustomerIntegration `json:"customer_integration"`
}

type GetCustomerResponse struct {
	Customer Customer `json:"customer"`
}

type GetCustomerSettingsResponse struct {
	Customer        CustomerWithIntegrations `json:"customer"`
	IncludeSettings bool                     `json:"include_settings"`
}

type GetCustomerToolkitResponse struct {
	CustomerToolkit CustomerToolkit `json:"customer_toolkit"`
}

type GetMerchantCredentialResponse struct {
	Credential any `json:"credential,omitempty"`
}

type GetMerchantSettingsResponse struct {
	Merchant MerchantSettings `json:"merchant"`
	// Constant. Signals that the payload carries the settings block; not a decision field.
	IncludeSettings bool `json:"include_settings"`
}

type GetMerchantStatsResponse struct {
	Data MerchantStats `json:"data"`
}

type GetMerchantToolExecutionResponse struct {
	Execution ToolkitExecution `json:"execution"`
}

type GetMetricsAsyncParams struct {
	// The connection to read. `uuid` from `/customers/settings`.
	CustomerIntegration string `json:"customer_integration"`
	// Must be less than or equal to `end`.
	Start string `json:"start"`
	End   string `json:"end"`
	// Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`.
	ComparisonStart *string `json:"comparison_start,omitempty"`
	// End of the comparison period. Send it together with `comparison_start`.
	ComparisonEnd *string `json:"comparison_end,omitempty"`
	// Timezone identifier, such as `America/Sao_Paulo`.
	ClientTimezone *string `json:"client_timezone,omitempty"`
	// Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests.
	Metrics []MetricRequestItem `json:"metrics"`
	// Must be http or https and point to a public address. Private IPs, loopback, and link-local are refused.
	MetricsWebhookURL string `json:"metrics_webhook_url"`
}

type GetMetricsParams struct {
	// The connection to read. `uuid` from `/customers/settings`.
	CustomerIntegration string `json:"customer_integration"`
	// Must be less than or equal to `end`.
	Start string `json:"start"`
	End   string `json:"end"`
	// Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`.
	ComparisonStart *string `json:"comparison_start,omitempty"`
	// End of the comparison period. Send it together with `comparison_start`.
	ComparisonEnd *string `json:"comparison_end,omitempty"`
	// Timezone identifier, such as `America/Sao_Paulo`.
	ClientTimezone *string `json:"client_timezone,omitempty"`
	// Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests.
	Metrics []MetricRequestItem `json:"metrics"`
}

type GetMetricsResponse struct {
	// Map from metric `id` to its result. The result's shape depends on the `component`. When a single metric fails on its own, the value is an error object instead of the result (see MetricFailure).
	Data map[string]any `json:"data"`
}

type GetTikTokCreatorInfoParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// The connected account's name (the connection's `source_name`). Required without `customer_integration`.
	SourceName *string `query:"source_name" json:"-"`
}

type GetTikTokCreatorInfoResponse struct {
	CreatorInfo GetTikTokCreatorInfoResponseCreatorInfo `json:"creator_info"`
}

type GetTikTokCreatorInfoResponseCreatorInfo struct {
	// The `privacy_level` values the account accepts.
	PrivacyLevelOptions []string `json:"privacy_level_options"`
	// The account turned comments off: the post goes out with them off.
	CommentDisabled bool `json:"comment_disabled"`
	DuetDisabled    bool `json:"duet_disabled"`
	StitchDisabled  bool `json:"stitch_disabled"`
	// The longest video the account may post.
	MaxVideoPostDurationSec *int `json:"max_video_post_duration_sec"`
}

type GetToolkitExecutionResponse struct {
	Execution ToolkitExecution `json:"execution"`
}

type GetToolkitResponse struct {
	Toolkit Toolkit `json:"toolkit"`
}

type GetToolResponse struct {
	Tool Tool `json:"tool"`
}

type GetWebhookEndpointResponse struct {
	WebhookEndpoint WebhookEndpoint `json:"webhook_endpoint"`
}

type GetWebhookSubscriptionResponse struct {
	WebhookSubscription *WebhookSubscription `json:"webhook_subscription,omitempty"`
}

// InstagramAccount: An Instagram account the ad account can use.
type InstagramAccount struct {
	ID       *string `json:"id,omitempty"`
	Username *string `json:"username,omitempty"`
}

// Integration: A platform in the Connect catalog.
type Integration struct {
	ID   int    `json:"id"`
	Name string `json:"name"`
	// The identifier used in `available_integrations`, in sessions, and in `GET /metrics/{integration_slug}`.
	Slug string `json:"slug"`
	// Internal platform code. Of no use to the merchant.
	Type int `json:"type"`
	// Brand color, in hexadecimal.
	Color string          `json:"color"`
	Icon  IntegrationIcon `json:"icon"`
	// `false` is a platform Connect doesn't offer to any merchant yet.
	Enabled bool `json:"enabled"`
	// `null` on the oldest platforms, recorded before the catalogue kept timestamps.
	CreatedAt *string `json:"created_at"`
	// `null` on the oldest platforms, recorded before the catalogue kept timestamps.
	UpdatedAt *string `json:"updated_at"`
}

type IntegrationIcon struct {
	Name  string `json:"name"`
	Color string `json:"color"`
}

type IntegrationSession struct {
	SessionUUID string `json:"session_uuid"`
	// The URL to send the customer to. It's the only field your application needs to use.
	SessionLink string `json:"session_link"`
	// ISO-8601.
	ExpiresAt                   string          `json:"expires_at"`
	Merchant                    string          `json:"merchant"`
	MerchantUUID                string          `json:"merchant_uuid"`
	Customer                    string          `json:"customer"`
	CustomerUUID                string          `json:"customer_uuid"`
	RedirectURL                 *string         `json:"redirect_url,omitempty"`
	CloseOnFinish               bool            `json:"close_on_finish"`
	Locale                      *string         `json:"locale,omitempty"`
	Limits                      []ResourceLimit `json:"limits,omitempty"`
	LimitReachedURL             *string         `json:"limit_reached_url,omitempty"`
	EnableMultiAccountSelection bool            `json:"enable_multi_account_selection"`
	// Present only in a toolkit session. `allowed_tools` comes with it when the session was opened with one.
	ToolkitSlug  *string       `json:"toolkit_slug,omitempty"`
	AllowedTools *AllowedTools `json:"allowed_tools,omitempty"`
	// Whether `session_link` goes straight to the platform's consent, with no Connect screen.
	SkipSessionScreen bool `json:"skip_session_screen"`
	// Present only when sent together with `source_ids` or with `skip_session_screen`.
	SourceSlug *string          `json:"source_slug,omitempty"`
	SourceIds  []map[string]any `json:"source_ids,omitempty"`
}

// IntegrationSessionAccounts: The accounts of the authorization of a session created with `skip_session_screen`. It never carries a credential.
type IntegrationSessionAccounts struct {
	Integration IntegrationSessionAccountsIntegration    `json:"integration"`
	Accounts    []IntegrationSessionAccountsAccountsItem `json:"accounts"`
}

type IntegrationSessionAccountsAccountsItem struct {
	// The account's id on the platform. It's what `source_ids` takes when connecting, and the `source_id` the connection will have. On `instagram` it already carries the `_user` suffix the connection is stored with.
	SourceID   string  `json:"source_id"`
	SourceName *string `json:"source_name"`
	// A second line to tell accounts with the same name apart: the account's URL or handle when the platform has one, otherwise its id.
	Subtitle *string `json:"subtitle"`
	Currency *string `json:"currency"`
}

type IntegrationSessionAccountsIntegration struct {
	Name string `json:"name"`
	Slug string `json:"slug"`
}

type IntegrationSessionRequest struct {
	// Where to send the customer at the end of authorization. Only `http` and `https`.
	RedirectURL *string `json:"redirect_url,omitempty"`
	// Language of the authorization screen.
	Locale *string `json:"locale,omitempty"`
	// Minutes the session link stays valid, up to 1440 (24 hours). A session also stops opening once the account loses API access.
	ExpiresInMinutes *int `json:"expires_in_minutes,omitempty"`
	// Closes the tab when finished, instead of redirecting.
	CloseOnFinish               *bool `json:"close_on_finish,omitempty"`
	EnableMultiAccountSelection *bool `json:"enable_multi_account_selection,omitempty"`
	// Only `http` and `https`.
	LimitReachedURL *string `json:"limit_reached_url,omitempty"`
	// Restrictions applied during authorization. An unsupported name isn't refused here: it fails later, inside the screen.
	Limits []ResourceLimit `json:"limits,omitempty"`
	// Opens the session on a toolkit (`slug` from `GET /toolkits`) instead of the platform catalog: the screen is the toolkit's credential form, or the app's consent when it connects via OAuth. Doesn't accept `source_slug` alongside. A toolkit with `oauth2` mode only connects through consent with your ap…
	ToolkitSlug  *string       `json:"toolkit_slug,omitempty"`
	AllowedTools *AllowedTools `json:"allowed_tools,omitempty"`
	// Opens the session directly on a platform. Only takes effect together with `source_ids` or with `skip_session_screen`.
	SourceSlug *string `json:"source_slug,omitempty"`
	// Takes the customer from `session_link` straight to the consent of the `source_slug` platform, with no Connect screen. Requires `source_slug`, and doesn't accept `toolkit_slug` or `source_ids`. Only platforms whose whole connection is one OAuth that returns accounts accept it: the others answer 422…
	SkipSessionScreen *bool `json:"skip_session_screen,omitempty"`
	// Already known accounts, to reuse authorization across customers of the same merchant.
	SourceIds []IntegrationSessionRequestSourceIdsItem `json:"source_ids,omitempty"`
}

type IntegrationSessionRequestSourceIdsItem struct {
	CustomerUUID string `json:"customer_uuid"`
	SourceID     string `json:"source_id"`
}

// IntegrationStatus: Only `active` produces metrics. `expired` and `revoked` require the customer to reauthorize through a new session.
type IntegrationStatus string

const (
	IntegrationStatusActive               IntegrationStatus = "active"
	IntegrationStatusExpired              IntegrationStatus = "expired"
	IntegrationStatusRevoked              IntegrationStatus = "revoked"
	IntegrationStatusSynchronizing        IntegrationStatus = "synchronizing"
	IntegrationStatusSynchronizationError IntegrationStatus = "synchronization_error"
)

type ListAdsAdsetsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect.
	Source *string `query:"source" json:"-"`
	// Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`.
	EffectiveStatus *string `query:"effective_status" json:"-"`
	// With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`.
	Status *string `query:"status" json:"-"`
	// The campaign `id` or the Connect `uuid`.
	CampaignID *string `query:"campaign_id" json:"-"`
	// Includes deleted ones, with `deleted_at`.
	IncludeDeleted *bool `query:"include_deleted" json:"-"`
	Page           *int  `query:"page" json:"-"`
	PerPage        *int  `query:"per_page" json:"-"`
	// With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsAdsetsResponse struct {
	Data  []AdsAdset   `json:"data"`
	Links AdsPageLinks `json:"links"`
	Meta  AdsPageMeta  `json:"meta"`
}

type ListAdsAudiencesParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsAudiencesResponse struct {
	Data []Audience        `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ListAdsCampaignsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect.
	Source *string `query:"source" json:"-"`
	// Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`.
	EffectiveStatus *string `query:"effective_status" json:"-"`
	// With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`.
	Status *string `query:"status" json:"-"`
	// Includes deleted ones, with `deleted_at`.
	IncludeDeleted *bool `query:"include_deleted" json:"-"`
	Page           *int  `query:"page" json:"-"`
	PerPage        *int  `query:"per_page" json:"-"`
	// With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsCampaignsResponse struct {
	Data  []AdsCampaign `json:"data"`
	Links AdsPageLinks  `json:"links"`
	Meta  AdsPageMeta   `json:"meta"`
}

type ListAdsCreativeLibraryParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Type                string `query:"type" json:"-"`
	// Cursor from the previous page.
	After *string `query:"after" json:"-"`
	Limit *int    `query:"limit" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsCreativeLibraryResponse struct {
	Data   []CreativeLibraryItem                `json:"data"`
	Paging ListAdsCreativeLibraryResponsePaging `json:"paging"`
	Meta   DiscoveryListMeta                    `json:"meta"`
}

type ListAdsCreativeLibraryResponsePaging struct {
	After *string `json:"after,omitempty"`
}

type ListAdsCustomConversionsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsCustomConversionsResponse struct {
	Data []CustomConversion `json:"data"`
	Meta DiscoveryListMeta  `json:"meta"`
}

type ListAdsInstagramAccountsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsInstagramAccountsResponse struct {
	Data []InstagramAccount `json:"data"`
	Meta DiscoveryListMeta  `json:"meta"`
}

type ListAdsPagesParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsPagesResponse struct {
	Data []Page            `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ListAdsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect.
	Source *string `query:"source" json:"-"`
	// Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`.
	EffectiveStatus *string `query:"effective_status" json:"-"`
	// With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`.
	Status *string `query:"status" json:"-"`
	// The campaign `id` or the Connect `uuid`.
	CampaignID *string `query:"campaign_id" json:"-"`
	// The ad set `id` or the Connect `uuid`.
	AdsetID *string `query:"adset_id" json:"-"`
	// Includes deleted ones, with `deleted_at`.
	IncludeDeleted *bool `query:"include_deleted" json:"-"`
	Page           *int  `query:"page" json:"-"`
	PerPage        *int  `query:"per_page" json:"-"`
	// With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsPixelEventsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsPixelEventsResponse struct {
	Data []PixelEvent      `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ListAdsPixelsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsPixelsResponse struct {
	Data []Pixel           `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ListAdsPostsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Default `instagram`.
	Source *string `query:"source" json:"-"`
	// Required with `source=instagram`.
	InstagramAccountID *string `query:"instagram_account_id" json:"-"`
	// Required with `source=facebook`.
	PageID *string `query:"page_id" json:"-"`
	Limit  *int    `query:"limit" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListAdsPostsResponse struct {
	Data []Post            `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ListAdsResponse struct {
	Data  []AdsAd      `json:"data"`
	Links AdsPageLinks `json:"links"`
	Meta  AdsPageMeta  `json:"meta"`
}

type ListCustomerIntegrationsParams struct {
	Page *int `query:"page" json:"-"`
	// The API doesn't enforce a maximum. Request reasonable pages.
	PerPage *int `query:"per_page" json:"-"`
	// Column name. The value `rand` sorts randomly.
	SortBy     *string `query:"sortBy" json:"-"`
	Descending *bool   `query:"descending" json:"-"`
	// Partial filter by the connected account's name.
	SourceName *string `query:"source_name" json:"-"`
	// Filter by connection state.
	Status *IntegrationStatus `query:"status" json:"-"`
}

type ListCustomerIntegrationsResponse struct {
	Data []CustomerIntegration `json:"data"`
	Meta PaginationMeta        `json:"meta"`
}

type ListCustomersParams struct {
	Page *int `query:"page" json:"-"`
	// The API doesn't enforce a maximum. Request reasonable pages.
	PerPage *int `query:"per_page" json:"-"`
	// Column name. The value `rand` sorts randomly.
	SortBy     *string `query:"sortBy" json:"-"`
	Descending *bool   `query:"descending" json:"-"`
	// Partial filter by customer name.
	Name *string `query:"name" json:"-"`
}

type ListCustomersResponse struct {
	Data []Customer     `json:"data"`
	Meta PaginationMeta `json:"meta"`
}

type ListCustomersWithIntegrationsParams struct {
	// Filters by customer name.
	Name *string `query:"name" json:"-"`
	// `expired`: only customers with at least one `expired` integration. `none`: only customers with no integration. Both look at integrations only, never at `toolkits`. The response's `meta.total` is the filtered count.
	Integrations *string `query:"integrations" json:"-"`
}

type ListCustomersWithIntegrationsResponse struct {
	Data []CustomerWithIntegrationsAndToolkits `json:"data,omitempty"`
	Meta *PaginationMeta                       `json:"meta,omitempty"`
}

type ListCustomerToolkitsResponse struct {
	Data []CustomerToolkit `json:"data"`
}

type ListGoogleAdsConversionActionsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListGoogleAdsConversionActionsResponse struct {
	Data []ConversionAction `json:"data"`
	Meta DiscoveryListMeta  `json:"meta"`
}

type ListGoogleAdsCreativeLibraryParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Type                string `query:"type" json:"-"`
	// Cursor from the previous page.
	After *string `query:"after" json:"-"`
	Limit *int    `query:"limit" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListGoogleAdsCreativeLibraryResponse struct {
	Data   []CreativeLibraryItem                      `json:"data"`
	Paging ListGoogleAdsCreativeLibraryResponsePaging `json:"paging"`
	Meta   DiscoveryListMeta                          `json:"meta"`
}

type ListGoogleAdsCreativeLibraryResponsePaging struct {
	After *string `json:"after,omitempty"`
}

type ListInstagramAudiosParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// The connected account's name (the connection's `source_name`). Required without `customer_integration`.
	SourceName *string `query:"source_name" json:"-"`
	// Title or artist. Without it, Instagram's suggestions for the account.
	Search *string `query:"search" json:"-"`
	// `next_cursor` of the previous page.
	After *string `query:"after" json:"-"`
}

type ListInstagramAudiosResponse struct {
	Audios []ListInstagramAudiosResponseAudiosItem `json:"audios"`
	// Goes in `after` for the next page. `null` on an empty page.
	NextCursor *string `json:"next_cursor"`
}

type ListInstagramAudiosResponseAudiosItem struct {
	// Goes in `instagram.audio_id` of `POST /posts`.
	ID         string  `json:"id"`
	Title      *string `json:"title"`
	Artist     *string `json:"artist"`
	DurationMs *int    `json:"duration_ms"`
	// Cover thumbnail. Signed by Instagram: it expires.
	CoverURL *string `json:"cover_url"`
	// The audio file, to play before choosing. Signed by Instagram: it expires.
	PreviewURL *string `json:"preview_url"`
}

type ListIntegrationsResponse struct {
	Data []Integration `json:"data"`
}

type ListMediaParams struct {
	Status  *string `query:"status" json:"-"`
	PerPage *int    `query:"per_page" json:"-"`
	Page    *int    `query:"page" json:"-"`
}

type ListMediaResponse struct {
	Data []MediaMedia   `json:"data"`
	Meta PaginationMeta `json:"meta"`
}

type ListMerchantAdsAdsetsParams struct {
	// The `uuid` of one of your customers. Without it, the response includes all customers.
	Customer *string `query:"customer" json:"-"`
	// The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// Filters by the last known status.
	Status *string `query:"status" json:"-"`
	// Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`.
	EffectiveStatus *string `query:"effective_status" json:"-"`
	// The campaign `id` or the Connect `uuid`.
	CampaignID *string `query:"campaign_id" json:"-"`
	// Includes deleted ones, with `deleted_at`.
	IncludeDeleted *bool `query:"include_deleted" json:"-"`
	Page           *int  `query:"page" json:"-"`
	PerPage        *int  `query:"per_page" json:"-"`
	// Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListMerchantAdsAdsetsResponse struct {
	Data  []AdsAdset   `json:"data"`
	Links AdsPageLinks `json:"links"`
	Meta  AdsPageMeta  `json:"meta"`
}

type ListMerchantAdsCampaignsParams struct {
	// The `uuid` of one of your customers. Without it, the response includes all customers.
	Customer *string `query:"customer" json:"-"`
	// The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// Filters by the last known status.
	Status *string `query:"status" json:"-"`
	// Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`.
	EffectiveStatus *string `query:"effective_status" json:"-"`
	// Includes deleted ones, with `deleted_at`.
	IncludeDeleted *bool `query:"include_deleted" json:"-"`
	Page           *int  `query:"page" json:"-"`
	PerPage        *int  `query:"per_page" json:"-"`
	// Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListMerchantAdsCampaignsResponse struct {
	Data  []AdsCampaign `json:"data"`
	Links AdsPageLinks  `json:"links"`
	Meta  AdsPageMeta   `json:"meta"`
}

type ListMerchantAdsParams struct {
	// The `uuid` of one of your customers. Without it, the response includes all customers.
	Customer *string `query:"customer" json:"-"`
	// The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// Filters by the last known status.
	Status *string `query:"status" json:"-"`
	// Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`.
	EffectiveStatus *string `query:"effective_status" json:"-"`
	// The campaign `id` or the Connect `uuid`.
	CampaignID *string `query:"campaign_id" json:"-"`
	// The ad set `id` or the Connect `uuid`.
	AdsetID *string `query:"adset_id" json:"-"`
	// Includes deleted ones, with `deleted_at`.
	IncludeDeleted *bool `query:"include_deleted" json:"-"`
	Page           *int  `query:"page" json:"-"`
	PerPage        *int  `query:"per_page" json:"-"`
	// Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListMerchantAdsResponse struct {
	Data  []AdsAd      `json:"data"`
	Links AdsPageLinks `json:"links"`
	Meta  AdsPageMeta  `json:"meta"`
}

type ListMerchantMediaParams struct {
	// The `uuid` of one of your customers. Without it, the response includes all customers.
	Customer *string `query:"customer" json:"-"`
	Status   *string `query:"status" json:"-"`
	PerPage  *int    `query:"per_page" json:"-"`
	Page     *int    `query:"page" json:"-"`
}

type ListMerchantMediaResponse struct {
	Data []MediaMedia   `json:"data"`
	Meta PaginationMeta `json:"meta"`
}

type ListMerchantPostsParams struct {
	// The `uuid` of one of your customers. Without it, the response includes all customers.
	Customer *string `query:"customer" json:"-"`
	// The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	ExternalReference   *string `query:"external_reference" json:"-"`
	Status              *string `query:"status" json:"-"`
	PerPage             *int    `query:"per_page" json:"-"`
	Page                *int    `query:"page" json:"-"`
}

type ListMerchantPostsResponse struct {
	Data []PostsPost    `json:"data"`
	Meta PaginationMeta `json:"meta"`
}

type ListMerchantToolExecutionsParams struct {
	// The `uuid` of one of your customers. Without it, the response includes all customers.
	Customer *string `query:"customer" json:"-"`
	// Only this connection's executions.
	CustomerToolkit *string `query:"customer_toolkit" json:"-"`
	ToolkitSlug     *string `query:"toolkit_slug" json:"-"`
	ToolSlug        *string `query:"tool_slug" json:"-"`
	PerPage         *int    `query:"per_page" json:"-"`
	Page            *int    `query:"page" json:"-"`
}

type ListMerchantToolExecutionsResponse struct {
	Data  []ToolkitExecution `json:"data"`
	Links AdsPageLinks       `json:"links"`
	Meta  AdsPageMeta        `json:"meta"`
}

type ListMetricDefinitionsParams struct {
	// Language of `references` and of the `label` values in `meta.setup`. Does not change any key.
	Language *string `query:"language" json:"-"`
}

type ListMetricDefinitionsResponse struct {
	Data []MetricDefinition                `json:"data"`
	Meta ListMetricDefinitionsResponseMeta `json:"meta"`
}

type ListMetricDefinitionsResponseMeta struct {
	IntegrationSlug string                 `json:"integration_slug"`
	Language        string                 `json:"language"`
	Setup           MetricDefinitionsSetup `json:"setup"`
}

type ListPinterestBoardSectionsParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// The connected account's name (the connection's `source_name`). Required without `customer_integration`.
	SourceName *string `query:"source_name" json:"-"`
}

type ListPinterestBoardSectionsResponse struct {
	Sections []ListPinterestBoardSectionsResponseSectionsItem `json:"sections"`
}

type ListPinterestBoardSectionsResponseSectionsItem struct {
	ID   string `json:"id"`
	Name string `json:"name"`
}

type ListPinterestBoardsParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// The connected account's name (the connection's `source_name`). Required without `customer_integration`.
	SourceName *string `query:"source_name" json:"-"`
}

type ListPinterestBoardsResponse struct {
	Boards []PostsPinterestBoard `json:"boards"`
}

type ListPostsParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	ExternalReference   *string `query:"external_reference" json:"-"`
	Status              *string `query:"status" json:"-"`
	PerPage             *int    `query:"per_page" json:"-"`
	Page                *int    `query:"page" json:"-"`
}

type ListPostsResponse struct {
	Data []PostsPost    `json:"data"`
	Meta PaginationMeta `json:"meta"`
}

type ListTikTokAdsCreativeLibraryParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	Type                string `query:"type" json:"-"`
	// Cursor from the previous page.
	After *string `query:"after" json:"-"`
	Limit *int    `query:"limit" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListTikTokAdsCreativeLibraryResponse struct {
	Data   []CreativeLibraryItem                      `json:"data"`
	Paging ListTikTokAdsCreativeLibraryResponsePaging `json:"paging"`
	Meta   DiscoveryListMeta                          `json:"meta"`
}

type ListTikTokAdsCreativeLibraryResponsePaging struct {
	After *string `json:"after,omitempty"`
}

type ListTikTokAdsIdentitiesParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type ListTikTokAdsIdentitiesResponse struct {
	Data []AdsIdentity     `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ListTikTokBusinessMusicParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// The connected account's name (the connection's `source_name`). Required without `customer_integration`.
	SourceName *string `query:"source_name" json:"-"`
	// Genre, as TikTok names it (e.g. `ALL`).
	Genre *string `query:"genre" json:"-"`
	// Country, ISO 3166-1 alpha-2.
	CountryCode *string `query:"country_code" json:"-"`
	// Window of the trending tracks, as TikTok names it (e.g. `7DAY`).
	DateRange *string `query:"date_range" json:"-"`
}

type ListTikTokBusinessMusicResponse struct {
	Music []ListTikTokBusinessMusicResponseMusicItem `json:"music"`
}

type ListTikTokBusinessMusicResponseMusicItem struct {
	CommercialMusicID    *string                                                       `json:"commercial_music_id,omitempty"`
	FullDurationSongClip *ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip `json:"full_duration_song_clip,omitempty"`
}

type ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip struct {
	// The `music_sound_id` of `POST /posts`.
	SongClipID *string `json:"song_clip_id,omitempty"`
}

type ListToolkitsParams struct {
	// Only toolkits in this category.
	Category *string `query:"category" json:"-"`
	// Text searched in the `slug`, the name and the English description, case-insensitive.
	Search *string `query:"search" json:"-"`
	// `true` for only the toolkits your account can connect right now, `false` for only the ones waiting for your OAuth app. `1` and `0` are accepted too.
	Ready *bool `query:"ready" json:"-"`
}

type ListToolkitsResponse struct {
	Data []Toolkit `json:"data"`
}

type ListToolkitToolsParams struct {
	// Only the tools with one of these accesses: a comma-separated list of `read`, `create`, `update`, `send` and `delete`.
	Access *string `query:"access" json:"-"`
	// Only the tools of this group: a `key` from the toolkit's `groups`. A key the toolkit does not have answers an empty list.
	Group *string `query:"group" json:"-"`
	// `true` for only the recommended tools, `false` for only the others. `1` and `0` are accepted too.
	Recommended *bool `query:"recommended" json:"-"`
	// `false` hides the tools the app is retiring, `true` lists only them. Without it, every tool is listed. `1` and `0` are accepted too.
	Deprecated *bool `query:"deprecated" json:"-"`
}

type ListToolkitToolsResponse struct {
	Data []Tool `json:"data"`
}

type ListWebhookDeliveriesResponse struct {
	Data []WebhookDelivery `json:"data"`
}

type ListWebhookEndpointsResponse struct {
	Data []WebhookEndpoint `json:"data"`
	// The event types this account can subscribe to.
	AvailableEvents []string `json:"available_events"`
	// How many endpoints the account can have.
	Limit int `json:"limit"`
}

type ListWebhookSubscriptionsParams struct {
	// How many per page.
	PerPage *int `query:"per_page" json:"-"`
}

type ListWebhookSubscriptionsResponse struct {
	Data []WebhookSubscription `json:"data,omitempty"`
	Meta *PaginationMeta       `json:"meta,omitempty"`
}

type ListYouTubeCategoriesParams struct {
	// The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`.
	CustomerIntegration *string `query:"customer_integration" json:"-"`
	// The connected account's name (the connection's `source_name`). Required without `customer_integration`.
	SourceName *string `query:"source_name" json:"-"`
	// Country, ISO 3166-1 alpha-2. Default `BR`.
	RegionCode *string `query:"region_code" json:"-"`
	// Language of the titles, such as `pt-BR`.
	Hl *string `query:"hl" json:"-"`
}

type ListYouTubeCategoriesResponse struct {
	Categories []ListYouTubeCategoriesResponseCategoriesItem `json:"categories"`
}

type ListYouTubeCategoriesResponseCategoriesItem struct {
	ID    string `json:"id"`
	Title string `json:"title"`
}

// LlmChatCompletion: The non-streamed response, in OpenAI's `chat.completion` format.
type LlmChatCompletion struct {
	ID      string `json:"id"`
	Object  string `json:"object"`
	Created int    `json:"created"`
	// The model that responded: `model`, or one of `models` if there was a fallback.
	Model   string                         `json:"model"`
	Choices []LlmChatCompletionChoicesItem `json:"choices"`
	Usage   *LlmUsage                      `json:"usage,omitempty"`
}

type LlmChatCompletionChoicesItem struct {
	Index        *int                                 `json:"index,omitempty"`
	Message      *LlmChatCompletionChoicesItemMessage `json:"message,omitempty"`
	FinishReason *string                              `json:"finish_reason,omitempty"`
}

type LlmChatCompletionChoicesItemMessage struct {
	Role      *string          `json:"role,omitempty"`
	Content   *string          `json:"content,omitempty"`
	ToolCalls []map[string]any `json:"tool_calls,omitempty"`
}

// LlmChatCompletionChunk: A stream event, in OpenAI's `chat.completion.chunk` format.
type LlmChatCompletionChunk struct {
	ID      string                              `json:"id"`
	Object  string                              `json:"object"`
	Created int                                 `json:"created"`
	Model   string                              `json:"model"`
	Choices []LlmChatCompletionChunkChoicesItem `json:"choices"`
	// Only in the last chunk, and only with `stream_options.include_usage`.
	Usage *LlmUsage `json:"usage,omitempty"`
}

type LlmChatCompletionChunkChoicesItem struct {
	Index        *int                                    `json:"index,omitempty"`
	Delta        *LlmChatCompletionChunkChoicesItemDelta `json:"delta,omitempty"`
	FinishReason *string                                 `json:"finish_reason,omitempty"`
}

type LlmChatCompletionChunkChoicesItemDelta struct {
	Role      *string          `json:"role,omitempty"`
	Content   *string          `json:"content,omitempty"`
	ToolCalls []map[string]any `json:"tool_calls,omitempty"`
}

// LlmChatCompletionRequest: The body of OpenAI's `POST /v1/chat/completions`. The fields below are the ones the gateway checks or handles; the body goes to the model exactly as sent.
type LlmChatCompletionRequest struct {
	// The `id` of a model from `GET /llm/models`.
	Model string `json:"model"`
	// Fallback: up to 3 models from `GET /llm/models`, tried in order if `model` fails before the first token.
	Models []string `json:"models,omitempty"`
	// The conversation, as in OpenAI. `role`: `system`, `developer`, `user`, `assistant`, or `tool`. `content`: text, or `text` and `image_url` parts.
	Messages []LlmChatCompletionRequestMessagesItem `json:"messages"`
	// Required (or `max_completion_tokens`). Up to the account cap and the `max_output_tokens` of each model in the call.
	MaxTokens *int `json:"max_tokens,omitempty"`
	// The same as `max_tokens`, under OpenAI's new name. If you send both, both are checked.
	MaxCompletionTokens *int                                   `json:"max_completion_tokens,omitempty"`
	Stream              *bool                                  `json:"stream,omitempty"`
	StreamOptions       *LlmChatCompletionRequestStreamOptions `json:"stream_options,omitempty"`
	Temperature         *float64                               `json:"temperature,omitempty"`
	Stop                any                                    `json:"stop,omitempty"`
	// Functions the model can call, as in OpenAI, or the `mcp` tools `POST /llm/mcp/tools` returned (`LlmMcpTool`), never both in one call. A `function` tool comes back in `tool_calls` for you to run; an `mcp` tool is run by the gateway. Only on models with `supports_tools`: if a model in the call doesn'…
	Tools []map[string]any `json:"tools,omitempty"`
	// With `mcp` tools: the token their MCP server asks for, sent to it as `Authorization: Bearer`. Never sent to the model. Not with `mcp_customer_integration`.
	MCPAuthorizationToken *string `json:"mcp_authorization_token,omitempty"`
	// With `mcp` tools that `POST /llm/mcp/tools` returned for a `customer_integration`: the same uuid. Connect uses the token it stores for that connection, so you send none.
	MCPCustomerIntegration *string `json:"mcp_customer_integration,omitempty"`
	// `auto` or `none` on all models. With `mcp` tools, only `auto` or left out.
	ToolChoice any `json:"tool_choice,omitempty"`
	// Only `1`.
	N *float64 `json:"n,omitempty"`
}

type LlmChatCompletionRequestMessagesItem struct {
	Role       string           `json:"role"`
	Content    any              `json:"content,omitempty"`
	ToolCalls  []map[string]any `json:"tool_calls,omitempty"`
	ToolCallID *string          `json:"tool_call_id,omitempty"`
}

type LlmChatCompletionRequestStreamOptions struct {
	IncludeUsage *bool `json:"include_usage,omitempty"`
}

// LlmError: The OpenAI API error format. Branch on `error.code`.
type LlmError struct {
	Error LlmErrorError `json:"error"`
}

type LlmErrorError struct {
	Message string `json:"message"`
	Type    string `json:"type"`
	// `llm_not_enabled`, `llm_credential_missing`, `llm_provider_credential_invalid`, `llm_model_not_allowed`, `llm_max_tokens_required`, `llm_max_tokens_exceeded`, `llm_unsupported_field`, `llm_invalid_request`, `llm_mcp_tools_mixed`, `llm_mcp_server_mismatch`, `llm_mcp_url_not_allowed`, `llm_mcp_tool_c…
	Code string `json:"code"`
	// Only with `too_many_requests`: the window that ran out.
	Window *string `json:"window,omitempty"`
	// Only with `too_many_requests`: how many calls that window allows.
	Limit *int `json:"limit,omitempty"`
	// Only with `too_many_requests`: seconds to wait before retrying. Same value as the `Retry-After` header.
	RetryAfter *int `json:"retry_after,omitempty"`
}

// LlmMcpTool: A tool of an MCP server, as `POST /llm/mcp/tools` returns it and as `tools` of `POST /llm/chat/completions` takes it.
type LlmMcpTool struct {
	Type string `json:"type"`
	// The MCP server the tool runs on.
	ServerURL   string  `json:"server_url"`
	Name        string  `json:"name"`
	Description *string `json:"description,omitempty"`
	// The JSON Schema of the tool's arguments.
	Parameters map[string]any `json:"parameters,omitempty"`
}

type LlmModel struct {
	// The `model` value. Always `{provider}/{model}`.
	ID     string `json:"id"`
	Object string `json:"object"`
	// When the model entered the Connect catalog, in Unix seconds.
	Created int `json:"created"`
	// The provider.
	OwnedBy string `json:"owned_by"`
	// Input and output tokens that fit in one call.
	ContextWindow int `json:"context_window"`
	// The largest `max_tokens` the model accepts.
	MaxOutputTokens int `json:"max_output_tokens"`
	// Whether the model handles `tools` and returns `tool_calls` in this API.
	SupportsTools bool `json:"supports_tools"`
	// Whether the model accepts `image_url` in messages.
	SupportsVision bool `json:"supports_vision"`
	// The price in dollars per 1 million tokens. Each call's cost is recorded with the price at that time.
	Pricing LlmModelPricing `json:"pricing"`
}

// LlmModelPricing: The price in dollars per 1 million tokens. Each call's cost is recorded with the price at that time.
type LlmModelPricing struct {
	InputPerMtok  float64 `json:"input_per_mtok"`
	OutputPerMtok float64 `json:"output_per_mtok"`
	// The long-prompt tier, when the provider charges more above an input size. A call with more than `above_input_tokens` input tokens is charged in full, input and output, at these prices. `null` when the model has a single price.
	LongContext *LlmModelPricingLongContext `json:"long_context"`
}

// LlmModelPricingLongContext: The long-prompt tier, when the provider charges more above an input size. A call with more than `above_input_tokens` input tokens is charged in full, input and output, at these prices. `null` when the model has a single price.
type LlmModelPricingLongContext struct {
	AboveInputTokens int     `json:"above_input_tokens"`
	InputPerMtok     float64 `json:"input_per_mtok"`
	OutputPerMtok    float64 `json:"output_per_mtok"`
}

type LlmUsage struct {
	PromptTokens     int `json:"prompt_tokens"`
	CompletionTokens int `json:"completion_tokens"`
	TotalTokens      int `json:"total_tokens"`
}

type McpToolsError struct {
	Message string `json:"message"`
	// `llm_not_enabled`, `merchant_access_denied`, `customer_trial_ended`, `mcp_url_not_allowed`, `mcp_connection_not_found`, `mcp_integration_unsupported`, `mcp_connection_expired`, `mcp_server_unauthorized`, `mcp_server_timeout` or `mcp_server_error`. Branch on it, not on the message.
	ErrorCode string `json:"error_code"`
}

type MediaMedia struct {
	UUID         string `json:"uuid"`
	CustomerUUID string `json:"customer_uuid"`
	// `uploading` while an upload in parts hasn't been completed; `ready` when the file is stored and has a `url`.
	Status string `json:"status"`
	// Read from the file. In an upload in parts, it only exists after part 1.
	Type     *string `json:"type"`
	MimeType *string `json:"mime_type"`
	// The name the file was uploaded with.
	Name      string `json:"name"`
	SizeBytes int    `json:"size_bytes"`
	// Where the file is read, until `expires_at`, on Connect's public domain. Only exists with `status` `ready`, and is the same on every read. Anyone with the link can read the file: treat it as a secret until you publish.
	URL *string `json:"url"`
	// When the URL stops being valid and the file is deleted: 30 days after the media becomes ready.
	ExpiresAt *string `json:"expires_at"`
	// The upload in parts that is still open. `null` for a single-request upload and after completion.
	Upload    *MediaMediaUpload `json:"upload"`
	CreatedAt string            `json:"created_at"`
}

// MediaMediaUpload: The upload in parts that is still open. `null` for a single-request upload and after completion.
type MediaMediaUpload struct {
	// Bytes per part. The last one carries the remainder.
	PartSize int `json:"part_size"`
	// How many parts the file has, numbered from 1.
	Parts int `json:"parts"`
	// Until when the upload can be completed. After that, the parts are discarded.
	ExpiresAt string `json:"expires_at"`
}

// MerchantCredential: The merchant's Meta app for an integration. The `client_secret` never leaves here.
type MerchantCredential struct {
	// The integration slug: `facebook_ads`, `facebook`, `instagram_business`, `instagram`, or that of an OAuth toolkit.
	Integration string `json:"integration"`
	ClientID    string `json:"client_id"`
	// Callback on the merchant's domain, when registered. Null: Meta redirects straight to the `callback_url`.
	RedirectURL *string `json:"redirect_url,omitempty"`
	// The permission list that replaces the default one. Null: the default applies.
	Scopes []string `json:"scopes,omitempty"`
	// The address that must be in the Meta app's "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings".
	CallbackURL string `json:"callback_url"`
	// Active connections issued by this app.
	ActiveConnections int     `json:"active_connections"`
	CreatedAt         *string `json:"created_at,omitempty"`
	UpdatedAt         *string `json:"updated_at,omitempty"`
}

// MerchantLlmCredential: Your API key at an LLM provider. The key never leaves here, only its last characters.
type MerchantLlmCredential struct {
	// The provider.
	Integration string `json:"integration"`
	// The key's last 4 characters, so you know which one is registered.
	APIKeyHint string `json:"api_key_hint"`
	CreatedAt  string `json:"created_at"`
	UpdatedAt  string `json:"updated_at"`
}

type MerchantLlmCredentialInput struct {
	// Your API key at the provider (`openai`, `anthropic` or `meta`). Stored encrypted and never returned.
	APIKey string `json:"api_key"`
}

type MerchantSettings struct {
	UUID        string  `json:"uuid"`
	Name        string  `json:"name"`
	AppURL      string  `json:"app_url"`
	RedirectURL string  `json:"redirect_url"`
	LogoURL     *string `json:"logo_url"`
	// ISO-8601. Differs from `created_at`/`updated_at`, which come in `Y-m-d H:i:s` format.
	TrialEndsAt *string `json:"trial_ends_at"`
	IsPaying    bool    `json:"is_paying"`
	// When the account was blocked for pending payment. Null when it is not blocked.
	AccessBlockedAt *string `json:"access_blocked_at"`
	// The plan the account is on now. It follows the trial date and the payment, so it can change without any call of yours.
	Plan string `json:"plan"`
	// The limits of the plan, with any exception agreed for the account. Null means no limit.
	Limits MerchantSettingsLimits `json:"limits"`
	// What the account has connected right now, whatever the status. A free account above `limits` is refused with `free_plan_over_limit` until it removes connections.
	Usage     MerchantSettingsUsage `json:"usage"`
	CreatedAt string                `json:"created_at"`
	UpdatedAt string                `json:"updated_at"`
	// Absent when the account has no limits configuration. String, not number.
	RateLimitPerMinute *string `json:"rate_limit_per_minute,omitempty"`
	RateLimitPerSecond *string `json:"rate_limit_per_second,omitempty"`
	TotalCustomers     int     `json:"total_customers"`
	// What the merchant's plan enables.
	AvailableIntegrations []MerchantSettingsAvailableIntegrationsItem `json:"available_integrations"`
}

type MerchantSettingsAvailableIntegrationsItem struct {
	Name string `json:"name"`
	Slug string `json:"slug"`
}

// MerchantSettingsLimits: The limits of the plan, with any exception agreed for the account. Null means no limit.
type MerchantSettingsLimits struct {
	// Accounts connected while not paying, removed ones included.
	Connections *int `json:"connections"`
	// Toolkit accounts connected right now, active or expired.
	Toolkits *int `json:"toolkits"`
	// How many days back `start` and `comparison_start` of the metrics may go.
	HistoryDays *int `json:"history_days"`
	// How many items `metrics` may carry per request.
	MetricsPerRequest *int `json:"metrics_per_request"`
	// Endpoint limits per group (`metrics`, `llm`, `tools`, `posts_publish`, `posts_live`, `ads_write`, `ads_read`), each with `second`, `minute` and `day`. A row agreed for the account replaces these values.
	Endpoints map[string]MerchantSettingsLimitsEndpointsValue `json:"endpoints"`
}

type MerchantSettingsLimitsEndpointsValue struct {
	Second *int `json:"second,omitempty"`
	Minute *int `json:"minute,omitempty"`
	Day    *int `json:"day,omitempty"`
}

// MerchantSettingsUsage: What the account has connected right now, whatever the status. A free account above `limits` is refused with `free_plan_over_limit` until it removes connections.
type MerchantSettingsUsage struct {
	Connections int `json:"connections"`
	Toolkits    int `json:"toolkits"`
}

type MerchantStats struct {
	// Customers in the account.
	Customers int `json:"customers"`
	// Your customers' platform connections, in any status; toolkit connections are left out.
	CustomerIntegrations int `json:"customer_integrations"`
	// Your customers' platform connections with status `expired`: the customer needs to authorize the network again. Toolkit connections are left out.
	ExpiredCustomerIntegrations int                `json:"expired_customer_integrations"`
	Posts                       MerchantStatsPosts `json:"posts"`
	Ads                         MerchantStatsAds   `json:"ads"`
	Tools                       MerchantStatsTools `json:"tools"`
}

type MerchantStatsAds struct {
	// Ads Connect created, deleted ones included.
	Total int `json:"total"`
	// Ad creations (`POST /ads`, `/ads/boost`, `/ads/{id}/duplicate`) that failed. An ad that failed doesn't exist in the account, so it doesn't count in `total`.
	Failed int `json:"failed"`
}

type MerchantStatsPosts struct {
	// Posts requested through the API, in any status.
	Total     int `json:"total"`
	Published int `json:"published"`
	Failed    int `json:"failed"`
}

type MerchantStatsTools struct {
	// Tool executions of your customers, the same records `GET /merchants/tools/executions` lists, each counted by its `outcome`. `succeeded`, `failed` and `refused` add up to it.
	Total int `json:"total"`
	// The app responded with a 2xx status.
	Succeeded int `json:"succeeded"`
	// Every other execution: the app responded with an error or a redirect, didn't respond in time, the integration failed, or the arguments were refused.
	Failed int `json:"failed"`
	// Refused with `tool_not_allowed`: the connection's `allowed_tools` didn't allow the tool, and nothing reached the app.
	Refused int `json:"refused"`
}

type MessageError struct {
	Message string `json:"message"`
	// Stable identifier of the refusal. Every error response has one. Branch and translate on it, not on the message.
	ErrorCode string `json:"error_code"`
}

// MetricDefinition: A metric the platform offers. The first five fields are exactly a MetricRequestItem: copy them into `metrics[]` of `/metrics/get-data`. The rest describes the metric and can be ignored.
type MetricDefinition struct {
	// Generated on each response. Use it as the requested item's `id`, or generate your own.
	ID           string `json:"id"`
	ReferenceKey string `json:"reference_key"`
	// The default format of this metric's result.
	Component string `json:"component"`
	// The values the metric returns by default. Any key from `meta.setup.metrics` can replace them.
	Metrics []string `json:"metrics"`
	// The default breakdown. Tables bring `{"field": ...}` objects; send them as they came. Any key from `meta.setup.dimensions` can replace them.
	Dimensions []any `json:"dimensions"`
	// How the metric presents itself to a person, in the requested language.
	References MetricDefinitionReferences `json:"references"`
}

type MetricDefinitionDimensionsItemVariant2 struct {
	Field string `json:"field"`
}

// MetricDefinitionReferences: How the metric presents itself to a person, in the requested language.
type MetricDefinitionReferences struct {
	Title       *string        `json:"title,omitempty"`
	Description *string        `json:"description,omitempty"`
	Tags        map[string]any `json:"tags,omitempty"`
}

// MetricDefinitionsSetup: Everything the platform accepts in `metrics` and `dimensions`, keyed by the value to send. `label` is the readable name, in the requested language.
type MetricDefinitionsSetup struct {
	Metrics    map[string]MetricDefinitionsSetupMetricsValue    `json:"metrics"`
	Dimensions map[string]MetricDefinitionsSetupDimensionsValue `json:"dimensions"`
}

type MetricDefinitionsSetupDimensionsValue struct {
	Label *string `json:"label,omitempty"`
}

type MetricDefinitionsSetupMetricsValue struct {
	Label *string `json:"label,omitempty"`
}

// MetricFailure: Replaces the result of a metric that failed on its own. The request stays 200: the other metrics in the batch come normally.
type MetricFailure struct {
	Message string `json:"message"`
	Type    string `json:"type"`
}

type MetricRequestItem struct {
	// **Must be a uuid.** It's the key under which the result comes back, so generate one per requested metric.
	ID string `json:"id"`
	// The metric's identifier on the platform, such as `ig:story_replies`. Find the available ones in Connect Explorer.
	ReferenceKey string `json:"reference_key"`
	// Result format. Determines the shape of the returned value.
	Component string `json:"component"`
	// The values requested within that metric.
	Metrics []string `json:"metrics"`
	// Result breakdown.
	Dimensions []string `json:"dimensions,omitempty"`
	EntityID   *string  `json:"entity_id,omitempty"`
	EntityType *string  `json:"entity_type,omitempty"`
}

type MetricsRequest struct {
	// The connection to read. `uuid` from `/customers/settings`.
	CustomerIntegration string `json:"customer_integration"`
	// Must be less than or equal to `end`.
	Start string `json:"start"`
	End   string `json:"end"`
	// Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`.
	ComparisonStart *string `json:"comparison_start,omitempty"`
	// End of the comparison period. Send it together with `comparison_start`.
	ComparisonEnd *string `json:"comparison_end,omitempty"`
	// Timezone identifier, such as `America/Sao_Paulo`.
	ClientTimezone *string `json:"client_timezone,omitempty"`
	// Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests.
	Metrics []MetricRequestItem `json:"metrics"`
}

// MetricsValidationError: The other 422 envelope, used by the metrics endpoints' refusals.
type MetricsValidationError struct {
	Message string `json:"message"`
	// Stable identifier of the refusal: `validation_error`, `integration_expired` (expired connection), `trial_history_limit` or `trial_metrics_limit`.
	ErrorCode string `json:"error_code"`
	// Context of the refusal. For an expired connection, carries `integration_status`.
	Extra map[string]any `json:"extra,omitempty"`
	// Only on `trial_history_limit` and `trial_metrics_limit`: the plan whose limit refused the request.
	Plan *string `json:"plan,omitempty"`
	// Only on `trial_history_limit`: how many days back the plan reads.
	MaxHistoryDays *int `json:"max_history_days,omitempty"`
	// Only on `trial_history_limit`: the oldest `start` accepted.
	OldestStart *string `json:"oldest_start,omitempty"`
	// Only on `trial_metrics_limit`: how many `metrics` items are accepted per request.
	MaxMetrics *int `json:"max_metrics,omitempty"`
}

type OpenMediaUploadParams struct {
	FileName string `json:"file_name"`
	// The exact file size, in bytes.
	Size int `json:"size"`
}

type OpenMediaUploadResponse struct {
	Media MediaMedia `json:"media"`
}

// Page: A Facebook Page the token manages. The `id` is an ad's `creative.page_id`.
type Page struct {
	ID         *string `json:"id,omitempty"`
	Name       *string `json:"name,omitempty"`
	PictureURL *string `json:"picture_url,omitempty"`
	// Whether the token can post as this Page.
	CanPost *bool `json:"can_post,omitempty"`
	// The Instagram account linked to this Page, when there is one. It's the `creative.instagram_account_id`.
	InstagramAccountID *string `json:"instagram_account_id,omitempty"`
}

// PaginationMeta: There are no `links`. `sortBy` and `descending` echo the parameters sent.
type PaginationMeta struct {
	CurrentPage int     `json:"current_page"`
	From        *int    `json:"from,omitempty"`
	LastPage    int     `json:"last_page"`
	Path        string  `json:"path"`
	PerPage     int     `json:"per_page"`
	To          *int    `json:"to,omitempty"`
	Total       int     `json:"total"`
	SortBy      *string `json:"sortBy,omitempty"`
	Descending  any     `json:"descending,omitempty"`
}

type PatchCustomerParams struct {
	Name string `json:"name"`
}

type PatchCustomerResponse struct {
	Customer Customer `json:"customer"`
}

type PatchWebhookSubscriptionParams struct {
	// `https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account.
	URL *string `json:"url,omitempty"`
	// Which events this address receives.
	Events []string `json:"events,omitempty"`
	// An inactive registration still exists and stops receiving.
	IsActive *bool `json:"is_active,omitempty"`
}

type PatchWebhookSubscriptionResponse struct {
	WebhookSubscription *WebhookSubscription `json:"webhook_subscription,omitempty"`
}

// Pixel: A pixel of the ad account. The `id` goes in an ad set's `adset.facebook_ads.promoted_object.pixel_id`.
type Pixel struct {
	ID            *string `json:"id,omitempty"`
	Name          *string `json:"name,omitempty"`
	LastFiredAt   *string `json:"last_fired_at,omitempty"`
	CreatedAt     *string `json:"created_at,omitempty"`
	IsUnavailable *bool   `json:"is_unavailable,omitempty"`
}

// PixelEvent: An event the pixel recorded in the last 90 days, with the period's count.
type PixelEvent struct {
	EventName *string `json:"event_name,omitempty"`
	Count     *int    `json:"count,omitempty"`
}

type PlanLimitError struct {
	Message string `json:"message"`
	// Stable identifier of the refusal: `merchant_access_denied`, `free_plan_over_limit`, `trial_connection_limit`, `free_connection_limit`, `toolkit_connection_limit` or `trial_account_in_use`.
	ErrorCode string `json:"error_code"`
	// Only on `trial_connection_limit`, `free_connection_limit` and `toolkit_connection_limit`: how many connections or toolkit accounts the plan allows.
	Limit *int `json:"limit,omitempty"`
	// Only on `free_connection_limit`: the accounts that hold a slot.
	Active *int `json:"active,omitempty"`
}

// Post: Organic content an ad can boost. Both sources arrive in the same shape, but **only a `source: instagram` post can go in `creative.source_post_id`**.
type Post struct {
	ID     *string `json:"id,omitempty"`
	Source *string `json:"source,omitempty"`
	// `image`, `video`, `carousel_album`, … as the integration classifies it.
	Type         *string `json:"type,omitempty"`
	Caption      *string `json:"caption,omitempty"`
	Permalink    *string `json:"permalink,omitempty"`
	ThumbnailURL *string `json:"thumbnail_url,omitempty"`
	PublishedAt  *string `json:"published_at,omitempty"`
}

// PostsCreateRequest: Sem `customer_integration` na query, `integration_slug` e `source_name` são obrigatórios. Com ele, não mande nenhum dos dois.
type PostsCreateRequest struct {
	IntegrationSlug *string `json:"integration_slug,omitempty"`
	SourceName      *string `json:"source_name,omitempty"`
	// Disambiguates the account when it's connected and active under more than one login of the network (e.g. `instagram` and `instagram_business`). Without it, that case is refused with `integration_ambiguous`.
	SourceID *string `json:"source_id,omitempty"`
	// The post's id in your system.
	ExternalReference string `json:"external_reference"`
	Format            string `json:"format"`
	// Per-network limit above. Stories carry no caption.
	Caption *string `json:"caption,omitempty"`
	// Required, except for text feed posts on Facebook, Threads, LinkedIn and Google Business Profile.
	Media []PostsCreateRequestMediaItem `json:"media,omitempty"`
	// Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`.
	Instagram *PostsCreateRequestInstagram `json:"instagram,omitempty"`
	// Facebook (Page) options. Feed: `link` (a post with a link carries no media). Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks) and `is_ai_generated`.
	Facebook *PostsCreateRequestFacebook `json:"facebook,omitempty"`
	// Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the…
	Threads *PostsCreateRequestThreads `json:"threads,omitempty"`
	// LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document.
	Linkedin *PostsCreateRequestLinkedin `json:"linkedin,omitempty"`
	// Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`.
	Pinterest *PostsCreateRequestPinterest `json:"pinterest,omitempty"`
	// YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refus…
	Youtube *PostsCreateRequestYoutube `json:"youtube,omitempty"`
	// TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent.
	Tiktok *PostsCreateRequestTiktok `json:"tiktok,omitempty"`
	// Google Business Profile options. The fields depend on `topic_type`.
	GoogleMyBusiness *PostsCreateRequestGoogleMyBusiness `json:"google_my_business,omitempty"`
}

// PostsCreateRequestFacebook: Facebook (Page) options. Feed: `link` (a post with a link carries no media). Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks) and `is_ai_generated`.
type PostsCreateRequestFacebook struct {
	Link     *string `json:"link,omitempty"`
	Title    *string `json:"title,omitempty"`
	CoverURL *string `json:"cover_url,omitempty"`
	// Shows the AI info label on the reel. Reels only.
	IsAiGenerated *bool `json:"is_ai_generated,omitempty"`
}

// PostsCreateRequestGoogleMyBusiness: Google Business Profile options. The fields depend on `topic_type`.
type PostsCreateRequestGoogleMyBusiness struct {
	// `STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused.
	TopicType *string `json:"topic_type,omitempty"`
	// BCP 47 tag of the text, such as `pt-BR`.
	LanguageCode *string `json:"language_code,omitempty"`
	// `EVENT` and `OFFER` only, and required there.
	Title *string `json:"title,omitempty"`
	// `EVENT` and `OFFER` only, and required there. `Y-m-d`.
	StartDate *string `json:"start_date,omitempty"`
	// `EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day.
	StartTime *string `json:"start_time,omitempty"`
	// `EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start.
	EndDate *string `json:"end_date,omitempty"`
	// `EVENT` and `OFFER` only. `H:i`, with `start_time`.
	EndTime *string `json:"end_time,omitempty"`
	// `OFFER` only.
	CouponCode *string `json:"coupon_code,omitempty"`
	// `OFFER` only. Where the offer is redeemed.
	RedeemOnlineURL *string `json:"redeem_online_url,omitempty"`
	// `OFFER` only.
	TermsConditions *string `json:"terms_conditions,omitempty"`
	// `STANDARD` and `EVENT` only. The button, with `cta_url`.
	CtaType *string `json:"cta_type,omitempty"`
	// `STANDARD` and `EVENT` only. Where the button leads, with `cta_type`.
	CtaURL *string `json:"cta_url,omitempty"`
}

// PostsCreateRequestInstagram: Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`.
type PostsCreateRequestInstagram struct {
	Collaborators []string `json:"collaborators,omitempty"`
	LocationID    *string  `json:"location_id,omitempty"`
	ShareToFeed   *bool    `json:"share_to_feed,omitempty"`
	CoverURL      *string  `json:"cover_url,omitempty"`
	// Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound.
	AudioID                 *string `json:"audio_id,omitempty"`
	AudioVolume             *int    `json:"audio_volume,omitempty"`
	VideoVolume             *int    `json:"video_volume,omitempty"`
	TrialGraduationStrategy *string `json:"trial_graduation_strategy,omitempty"`
	FirstComment            *string `json:"first_comment,omitempty"`
	CommentsDisabled        *bool   `json:"comments_disabled,omitempty"`
	// Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item.
	IsAiGenerated *bool `json:"is_ai_generated,omitempty"`
}

// PostsCreateRequestLinkedin: LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document.
type PostsCreateRequestLinkedin struct {
	Title *string `json:"title,omitempty"`
}

type PostsCreateRequestMediaItem struct {
	Type string `json:"type"`
	// `https://`, public, downloadable by the network.
	URL     string  `json:"url"`
	AltText *string `json:"alt_text,omitempty"`
	// Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags.
	UserTags []PostsCreateRequestMediaItemUserTagsItem `json:"user_tags,omitempty"`
}

type PostsCreateRequestMediaItemUserTagsItem struct {
	// Without `@`. Letters, numbers, periods, and underscores.
	Username string   `json:"username"`
	X        *float64 `json:"x,omitempty"`
	Y        *float64 `json:"y,omitempty"`
}

// PostsCreateRequestPinterest: Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`.
type PostsCreateRequestPinterest struct {
	BoardID        *string `json:"board_id,omitempty"`
	BoardSectionID *string `json:"board_section_id,omitempty"`
	Title          *string `json:"title,omitempty"`
	Link           *string `json:"link,omitempty"`
}

// PostsCreateRequestThreads: Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the…
type PostsCreateRequestThreads struct {
	ReplyControl   *string `json:"reply_control,omitempty"`
	LinkAttachment *string `json:"link_attachment,omitempty"`
	// No periods and no `&`.
	TopicTag     *string `json:"topic_tag,omitempty"`
	FirstComment *string `json:"first_comment,omitempty"`
	// Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`.
	IsGhostPost *bool `json:"is_ghost_post,omitempty"`
	// Shows the AI-generated label on the post. Not on a ghost post.
	IsMadeWithAi *bool `json:"is_made_with_ai,omitempty"`
	// Replies wait for the account's approval before they show. Not on a ghost post.
	EnableReplyApprovals *bool `json:"enable_reply_approvals,omitempty"`
	// Hides the image, video or every carousel item behind a spoiler. Needs media.
	IsSpoilerMedia *bool `json:"is_spoiler_media,omitempty"`
	// Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post.
	AllowlistedCountryCodes []string `json:"allowlisted_country_codes,omitempty"`
	// Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap.
	TextEntities []PostsCreateRequestThreadsTextEntitiesItem `json:"text_entities,omitempty"`
	// A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post.
	PollAttachment *PostsCreateRequestThreadsPollAttachment `json:"poll_attachment,omitempty"`
	// Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`.
	TextAttachment *PostsCreateRequestThreadsTextAttachment `json:"text_attachment,omitempty"`
}

// PostsCreateRequestThreadsPollAttachment: A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post.
type PostsCreateRequestThreadsPollAttachment struct {
	OptionA string  `json:"option_a"`
	OptionB string  `json:"option_b"`
	OptionC *string `json:"option_c,omitempty"`
	OptionD *string `json:"option_d,omitempty"`
}

// PostsCreateRequestThreadsTextAttachment: Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`.
type PostsCreateRequestThreadsTextAttachment struct {
	Plaintext         string  `json:"plaintext"`
	LinkAttachmentURL *string `json:"link_attachment_url,omitempty"`
}

type PostsCreateRequestThreadsTextEntitiesItem struct {
	EntityType *string `json:"entity_type,omitempty"`
	Offset     int     `json:"offset"`
	Length     int     `json:"length"`
}

// PostsCreateRequestTiktok: TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent.
type PostsCreateRequestTiktok struct {
	// Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`.
	PrivacyLevel   *string `json:"privacy_level,omitempty"`
	DisableComment *bool   `json:"disable_comment,omitempty"`
	// Video only.
	DisableDuet *bool `json:"disable_duet,omitempty"`
	// Video only.
	DisableStitch *bool `json:"disable_stitch,omitempty"`
	// Branded content, for a third party. Cannot be `SELF_ONLY`.
	BrandContent *bool `json:"brand_content,omitempty"`
	// Content of the account's own brand.
	BrandOrganic *bool `json:"brand_organic,omitempty"`
	// AI-generated content: TikTok labels the post as such. Video and photo.
	AiGenerated *bool `json:"ai_generated,omitempty"`
	// `photo` only.
	Title *string `json:"title,omitempty"`
	// Video only. The cover frame, in milliseconds.
	CoverTimestampMs *int `json:"cover_timestamp_ms,omitempty"`
	// Video on `tiktok_business` only. Cover image.
	CoverURL *string `json:"cover_url,omitempty"`
	// `photo` only.
	AutoAddMusic *bool `json:"auto_add_music,omitempty"`
	// `photo` only. Position of the cover image in `media`.
	PhotoCoverIndex *int `json:"photo_cover_index,omitempty"`
	// Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`.
	MusicSoundID *string `json:"music_sound_id,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`.
	MusicSoundVolume *int `json:"music_sound_volume,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`.
	OriginalSoundVolume *int `json:"original_sound_volume,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds.
	MusicSoundStart *int `json:"music_sound_start,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`.
	MusicSoundEnd *int `json:"music_sound_end,omitempty"`
}

// PostsCreateRequestYoutube: YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refus…
type PostsCreateRequestYoutube struct {
	// No `<` and `>`.
	Title             *string  `json:"title,omitempty"`
	PrivacyStatus     *string  `json:"privacy_status,omitempty"`
	CategoryID        *string  `json:"category_id,omitempty"`
	Tags              []string `json:"tags,omitempty"`
	MadeForKids       *bool    `json:"made_for_kids,omitempty"`
	NotifySubscribers *bool    `json:"notify_subscribers,omitempty"`
	CoverURL          *string  `json:"cover_url,omitempty"`
	// Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video.
	ContainsSyntheticMedia *bool `json:"contains_synthetic_media,omitempty"`
}

// PostsError: The posts module's business refusals. Branch on `error_code`.
type PostsError struct {
	Message string `json:"message"`
	// `idempotency_key_reused`, `integration_not_found`, `integration_ambiguous` (more than one active connection with that name: use `customer_integration`), `integration_inactive`, `carousel_tags_not_supported`, `audio_search_not_supported` (audio search on an `instagram` connection), `post_in_progress…
	ErrorCode string `json:"error_code"`
	// Only on `409`: the post that already holds that `external_reference` in the account.
	PostUUID *string `json:"post_uuid,omitempty"`
}

type PostsMedia struct {
	Position int     `json:"position"`
	Type     string  `json:"type"`
	URL      string  `json:"url"`
	AltText  *string `json:"alt_text"`
	// Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags.
	UserTags   []PostsMediaUserTagsItem `json:"user_tags"`
	Publishing *PostsPublishing         `json:"publishing"`
}

type PostsMediaUserTagsItem struct {
	// Without `@`. Letters, numbers, periods, and underscores.
	Username string   `json:"username"`
	X        *float64 `json:"x,omitempty"`
	Y        *float64 `json:"y,omitempty"`
}

type PostsPinterestBoard struct {
	ID          string  `json:"id"`
	Name        string  `json:"name"`
	Description *string `json:"description"`
	Privacy     *string `json:"privacy"`
}

type PostsPost struct {
	UUID string `json:"uuid"`
	// The customer that owns the post.
	CustomerUUID      *string `json:"customer_uuid,omitempty"`
	ExternalReference string  `json:"external_reference"`
	// The integration of the connection that published. By name, `instagram` and `instagram_business` are the same network: the active connection found is used.
	IntegrationSlug string           `json:"integration_slug"`
	SourceID        string           `json:"source_id"`
	SourceName      string           `json:"source_name"`
	Format          string           `json:"format"`
	Caption         *string          `json:"caption"`
	Status          string           `json:"status"`
	Permalink       *string          `json:"permalink"`
	Publishing      *PostsPublishing `json:"publishing"`
	Media           []PostsMedia     `json:"media"`
	// Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`.
	Instagram *PostsPostInstagram `json:"instagram,omitempty"`
	// Facebook (Page) options. Feed: `link` (a post with a link carries no media). Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks) and `is_ai_generated`.
	Facebook *PostsPostFacebook `json:"facebook,omitempty"`
	// Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the…
	Threads *PostsPostThreads `json:"threads,omitempty"`
	// LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document.
	Linkedin *PostsPostLinkedin `json:"linkedin,omitempty"`
	// Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`.
	Pinterest *PostsPostPinterest `json:"pinterest,omitempty"`
	// YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refus…
	Youtube *PostsPostYoutube `json:"youtube,omitempty"`
	// `Y-m-d H:i:s`.
	CreatedAt string `json:"created_at"`
	// TikTok options sent on creation, without the empty fields.
	Tiktok *PostsPostTiktok `json:"tiktok,omitempty"`
	// Google Business Profile options sent on creation, without the empty fields.
	GoogleMyBusiness *PostsPostGoogleMyBusiness `json:"google_my_business,omitempty"`
}

// PostsPostFacebook: Facebook (Page) options. Feed: `link` (a post with a link carries no media). Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks) and `is_ai_generated`.
type PostsPostFacebook struct {
	Link     *string `json:"link,omitempty"`
	Title    *string `json:"title,omitempty"`
	CoverURL *string `json:"cover_url,omitempty"`
	// Shows the AI info label on the reel. Reels only.
	IsAiGenerated *bool `json:"is_ai_generated,omitempty"`
}

// PostsPostGoogleMyBusiness: Google Business Profile options sent on creation, without the empty fields.
type PostsPostGoogleMyBusiness struct {
	// `STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused.
	TopicType *string `json:"topic_type,omitempty"`
	// BCP 47 tag of the text, such as `pt-BR`.
	LanguageCode *string `json:"language_code,omitempty"`
	// `EVENT` and `OFFER` only, and required there.
	Title *string `json:"title,omitempty"`
	// `EVENT` and `OFFER` only, and required there. `Y-m-d`.
	StartDate *string `json:"start_date,omitempty"`
	// `EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day.
	StartTime *string `json:"start_time,omitempty"`
	// `EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start.
	EndDate *string `json:"end_date,omitempty"`
	// `EVENT` and `OFFER` only. `H:i`, with `start_time`.
	EndTime *string `json:"end_time,omitempty"`
	// `OFFER` only.
	CouponCode *string `json:"coupon_code,omitempty"`
	// `OFFER` only. Where the offer is redeemed.
	RedeemOnlineURL *string `json:"redeem_online_url,omitempty"`
	// `OFFER` only.
	TermsConditions *string `json:"terms_conditions,omitempty"`
	// `STANDARD` and `EVENT` only. The button, with `cta_url`.
	CtaType *string `json:"cta_type,omitempty"`
	// `STANDARD` and `EVENT` only. Where the button leads, with `cta_type`.
	CtaURL *string `json:"cta_url,omitempty"`
}

// PostsPostInstagram: Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`.
type PostsPostInstagram struct {
	Collaborators []string `json:"collaborators,omitempty"`
	LocationID    *string  `json:"location_id,omitempty"`
	ShareToFeed   *bool    `json:"share_to_feed,omitempty"`
	CoverURL      *string  `json:"cover_url,omitempty"`
	// Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound.
	AudioID                 *string `json:"audio_id,omitempty"`
	AudioVolume             *int    `json:"audio_volume,omitempty"`
	VideoVolume             *int    `json:"video_volume,omitempty"`
	TrialGraduationStrategy *string `json:"trial_graduation_strategy,omitempty"`
	FirstComment            *string `json:"first_comment,omitempty"`
	CommentsDisabled        *bool   `json:"comments_disabled,omitempty"`
	// Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item.
	IsAiGenerated *bool `json:"is_ai_generated,omitempty"`
}

// PostsPostLinkedin: LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document.
type PostsPostLinkedin struct {
	Title *string `json:"title,omitempty"`
}

// PostsPostPinterest: Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`.
type PostsPostPinterest struct {
	BoardID        *string `json:"board_id,omitempty"`
	BoardSectionID *string `json:"board_section_id,omitempty"`
	Title          *string `json:"title,omitempty"`
	Link           *string `json:"link,omitempty"`
}

// PostsPostThreads: Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the…
type PostsPostThreads struct {
	ReplyControl   *string `json:"reply_control,omitempty"`
	LinkAttachment *string `json:"link_attachment,omitempty"`
	// No periods and no `&`.
	TopicTag     *string `json:"topic_tag,omitempty"`
	FirstComment *string `json:"first_comment,omitempty"`
	// Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`.
	IsGhostPost *bool `json:"is_ghost_post,omitempty"`
	// Shows the AI-generated label on the post. Not on a ghost post.
	IsMadeWithAi *bool `json:"is_made_with_ai,omitempty"`
	// Replies wait for the account's approval before they show. Not on a ghost post.
	EnableReplyApprovals *bool `json:"enable_reply_approvals,omitempty"`
	// Hides the image, video or every carousel item behind a spoiler. Needs media.
	IsSpoilerMedia *bool `json:"is_spoiler_media,omitempty"`
	// Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post.
	AllowlistedCountryCodes []string `json:"allowlisted_country_codes,omitempty"`
	// Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap.
	TextEntities []PostsPostThreadsTextEntitiesItem `json:"text_entities,omitempty"`
	// A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post.
	PollAttachment *PostsPostThreadsPollAttachment `json:"poll_attachment,omitempty"`
	// Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`.
	TextAttachment *PostsPostThreadsTextAttachment `json:"text_attachment,omitempty"`
}

// PostsPostThreadsPollAttachment: A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post.
type PostsPostThreadsPollAttachment struct {
	OptionA string  `json:"option_a"`
	OptionB string  `json:"option_b"`
	OptionC *string `json:"option_c,omitempty"`
	OptionD *string `json:"option_d,omitempty"`
}

// PostsPostThreadsTextAttachment: Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`.
type PostsPostThreadsTextAttachment struct {
	Plaintext         string  `json:"plaintext"`
	LinkAttachmentURL *string `json:"link_attachment_url,omitempty"`
}

type PostsPostThreadsTextEntitiesItem struct {
	EntityType *string `json:"entity_type,omitempty"`
	Offset     int     `json:"offset"`
	Length     int     `json:"length"`
}

// PostsPostTiktok: TikTok options sent on creation, without the empty fields.
type PostsPostTiktok struct {
	// Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`.
	PrivacyLevel   *string `json:"privacy_level,omitempty"`
	DisableComment *bool   `json:"disable_comment,omitempty"`
	// Video only.
	DisableDuet *bool `json:"disable_duet,omitempty"`
	// Video only.
	DisableStitch *bool `json:"disable_stitch,omitempty"`
	// Branded content, for a third party. Cannot be `SELF_ONLY`.
	BrandContent *bool `json:"brand_content,omitempty"`
	// Content of the account's own brand.
	BrandOrganic *bool `json:"brand_organic,omitempty"`
	// AI-generated content: TikTok labels the post as such. Video and photo.
	AiGenerated *bool `json:"ai_generated,omitempty"`
	// `photo` only.
	Title *string `json:"title,omitempty"`
	// Video only. The cover frame, in milliseconds.
	CoverTimestampMs *int `json:"cover_timestamp_ms,omitempty"`
	// Video on `tiktok_business` only. Cover image.
	CoverURL *string `json:"cover_url,omitempty"`
	// `photo` only.
	AutoAddMusic *bool `json:"auto_add_music,omitempty"`
	// `photo` only. Position of the cover image in `media`.
	PhotoCoverIndex *int `json:"photo_cover_index,omitempty"`
	// Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`.
	MusicSoundID *string `json:"music_sound_id,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`.
	MusicSoundVolume *int `json:"music_sound_volume,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`.
	OriginalSoundVolume *int `json:"original_sound_volume,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds.
	MusicSoundStart *int `json:"music_sound_start,omitempty"`
	// Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`.
	MusicSoundEnd *int `json:"music_sound_end,omitempty"`
}

// PostsPostYoutube: YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refus…
type PostsPostYoutube struct {
	// No `<` and `>`.
	Title             *string  `json:"title,omitempty"`
	PrivacyStatus     *string  `json:"privacy_status,omitempty"`
	CategoryID        *string  `json:"category_id,omitempty"`
	Tags              []string `json:"tags,omitempty"`
	MadeForKids       *bool    `json:"made_for_kids,omitempty"`
	NotifySubscribers *bool    `json:"notify_subscribers,omitempty"`
	CoverURL          *string  `json:"cover_url,omitempty"`
	// Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video.
	ContainsSyntheticMedia *bool `json:"contains_synthetic_media,omitempty"`
}

// PostsPublishing: The publishing state. `error` is filled in when it failed.
type PostsPublishing struct {
	Status string `json:"status"`
	// The id the network gave the post or the media.
	ExternalID *string               `json:"external_id"`
	Error      *PostsPublishingError `json:"error"`
	// Post only. `Y-m-d H:i:s`.
	PublishedAt *string `json:"published_at,omitempty"`
}

type PostsPublishingError struct {
	Code    string  `json:"code"`
	Message *string `json:"message"`
}

type RateLimitError struct {
	Message   string `json:"message"`
	ErrorCode string `json:"error_code"`
	// The window that ran out.
	Window string `json:"window"`
	// How many calls that window allows.
	Limit int `json:"limit"`
	// Seconds to wait before retrying. Same value as the `Retry-After` header.
	RetryAfter int `json:"retry_after"`
}

type RedeliverWebhookDeliveryResponse struct {
	WebhookDelivery WebhookDelivery `json:"webhook_delivery"`
}

type ReplaceMerchantCredentialParams = any

type ReplaceMerchantCredentialParamsBodyVariant1 struct {
	// Your Meta app's App ID; for `instagram`, the Instagram app's.
	ClientID string `json:"client_id"`
	// Your Meta app's App Secret; for `instagram`, the Instagram app's. Stored encrypted and never returned.
	ClientSecret string `json:"client_secret"`
	// Only if you prefer to receive the callback on your domain and redirect from there to the `callback_url`. Must be `https`. If blank, Meta redirects straight to the `callback_url`.
	RedirectURL *Nullable[string] `json:"redirect_url,omitempty"`
	// Replaces the entire list of permissions requested at consent, including publishing ones. If blank, the default list applies.
	Scopes *Nullable[[]string] `json:"scopes,omitempty"`
}

type ReplaceMerchantCredentialResponse struct {
	Credential any `json:"credential,omitempty"`
	// How many active connections issued by the previous app were marked `expired`.
	InvalidatedConnections *int `json:"invalidated_connections,omitempty"`
}

type ResourceLimit struct {
	Name string `json:"name"`
	// An integer for the first three; an array of slugs for `available_integrations`.
	Value any `json:"value"`
}

type RotateWebhookEndpointSecretResponse struct {
	WebhookEndpoint WebhookEndpoint `json:"webhook_endpoint"`
}

type SearchAdsTargetingParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// Meta Ads: `interest`, `geo`, `behavior`. Google Ads and TikTok Ads: `geo`, `language`.
	Type string `query:"type" json:"-"`
	// Required for `interest` and `geo`.
	Q *string `query:"q" json:"-"`
	// Only takes effect on `geo`.
	CountryCode *string `query:"country_code" json:"-"`
	Limit       *int    `query:"limit" json:"-"`
	// Bypasses the cache and fetches from the integration.
	Refresh *bool `query:"refresh" json:"-"`
}

type SearchAdsTargetingResponse struct {
	Data []TargetingResult `json:"data"`
	Meta DiscoveryListMeta `json:"meta"`
}

type ShowAdsVideoParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
}

type ShowAdsVideoResponse struct {
	Data ShowAdsVideoResponseData `json:"data"`
}

type ShowAdsVideoResponseData struct {
	ID           string  `json:"id"`
	Status       string  `json:"status"`
	ThumbnailURL *string `json:"thumbnail_url"`
}

type ShowGoogleAdsVideoParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
}

type ShowGoogleAdsVideoResponse struct {
	Data ShowGoogleAdsVideoResponseData `json:"data"`
}

type ShowGoogleAdsVideoResponseData struct {
	ID           string  `json:"id"`
	Status       string  `json:"status"`
	ThumbnailURL *string `json:"thumbnail_url"`
	AssetID      *string `json:"asset_id,omitempty"`
	// The YouTube video id.
	VideoID *string `json:"video_id,omitempty"`
}

type ShowMediaResponse struct {
	Media MediaMedia `json:"media"`
}

type ShowMediaUploadResponse struct {
	Media         MediaMedia `json:"media"`
	ReceivedParts []int      `json:"received_parts"`
}

type ShowPostResponse struct {
	Post PostsPost `json:"post"`
}

type ShowTikTokAdsVideoParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
}

type ShowTikTokAdsVideoResponse struct {
	Data ShowTikTokAdsVideoResponseData `json:"data"`
}

type ShowTikTokAdsVideoResponseData struct {
	ID           string  `json:"id"`
	Status       string  `json:"status"`
	ThumbnailURL *string `json:"thumbnail_url"`
}

type SuccessMessage struct {
	Success bool   `json:"success"`
	Message string `json:"message"`
}

// TargetingResult: A targeting search result, in the same shape for all three types: the integration responds in three different formats and identifies places by `key` instead of `id`.
type TargetingResult struct {
	// The id the targeting expects. For geo, it's the integration's `key`.
	ID   *string `json:"id,omitempty"`
	Name *string `json:"name,omitempty"`
	// The search type that produced the result.
	Type *string `json:"type,omitempty"`
	// Only in geo: `country`, `region`, `city`, `neighborhood`, `zip`. Without it the result isn't usable, because each goes in a different field.
	Subtype *string `json:"subtype,omitempty"`
	// The category hierarchy, from most general to most specific. Empty in geo.
	Path        []string `json:"path,omitempty"`
	Description *string  `json:"description,omitempty"`
	// Geo only.
	CountryCode *string `json:"country_code,omitempty"`
	// The range the integration estimates. It's a range, not a number, and geo doesn't have one.
	AudienceSize *TargetingResultAudienceSize `json:"audience_size,omitempty"`
}

// TargetingResultAudienceSize: The range the integration estimates. It's a range, not a number, and geo doesn't have one.
type TargetingResultAudienceSize struct {
	Lower *int `json:"lower,omitempty"`
	Upper *int `json:"upper,omitempty"`
}

type TestWebhookEndpointResponse struct {
	WebhookDelivery WebhookDelivery `json:"webhook_delivery"`
}

type Tool struct {
	// Global, already with the toolkit prefix.
	Slug        string `json:"slug"`
	ToolkitSlug string `json:"toolkit_slug"`
	// In the language of `Accept-Language`, like the `description` and the descriptions inside `input` and `output`.
	Name string `json:"name"`
	// What the tool does and what the app expects, written for an agent to pick the right tool.
	Description string `json:"description"`
	// The call's verb in the app. What the tool does to the account is in `access`: a search by `POST` reads.
	Method string `json:"method"`
	// The group of the toolkit the tool belongs to, one of the toolkit's `groups`. `null` in a toolkit without groups.
	Group *ToolGroup `json:"group"`
	// What the tool does to the account, written in the spec and never derived from `method`: `read` changes nothing, `create` adds a resource, `update` changes one that exists, `send` has an effect outside the account (a message, an email, a publication, a payment) and `delete` removes or cancels. `null…
	Access *string `json:"access"`
	// One of the tools to start with: the listing and the reading of the central resources, and the action the app is used for.
	Recommended bool `json:"recommended"`
	// The app is retiring what this tool calls. It still executes, and it is never `recommended`.
	Deprecated bool `json:"deprecated"`
	// JSON Schema of the execution's `arguments`: an object with `properties`, `required`, and `additionalProperties: false`.
	Input map[string]any `json:"input"`
	// JSON Schema of the body the app answers on success, with a `description` on every first-level property: an `object`, an `array`, or `{ "type": "null" }` when the app answers without a body. `null` in a toolkit without groups.
	Output map[string]any `json:"output"`
	// The key fields of the app's answer, the ones `view: "summary"` of an execution reads. Empty when `output` is `null` or of type `null`.
	Essentials []ToolEssential `json:"essentials"`
}

// ToolEssential: A key field of the app's answer: the id the other tools ask for, or what a person reads first.
type ToolEssential struct {
	// Stable identifier of the field, unique in the tool. It names the field in the `summary` of an execution.
	Key string `json:"key"`
	// In the language of `Accept-Language`.
	Label string `json:"label"`
	// Where the value is in the app's body: keys joined by `.`, each with at most one selector, `[]` (every element of a list), `[N]` (the element N, from 0) or `[key=value]` (the first element whose `key` equals `value`). A key with a dot or an at sign goes in brackets and quotes. A tool walks one list…
	Path string `json:"path"`
}

type ToolExecuteRequest struct {
	// The customer's connection, from `GET /customer-toolkits`. Must belong to the tool's toolkit and be `active`.
	CustomerToolkit string `json:"customer_toolkit"`
	// The tool's arguments, per its `input`. An object up to 64 KB; it goes to the app as it came.
	Arguments map[string]any `json:"arguments,omitempty"`
	// `summary` answers a successful JSON or text response as `{ summary, body }`, with the tool's `essentials` read on the app's body. A body larger than 2 MB (2,097,152 bytes) is not summarized: it is relayed as it came. Without `view`, the response is the app's body as it came.
	View *string `json:"view,omitempty"`
}

// ToolExecutionSummary: The `essentials` of the tool read on the app's body. A tool whose essentials walk a list answers one record per element and its other essentials in `fields`; any other tool answers one record.
type ToolExecutionSummary struct {
	// The label of each essential by its `key`, in the language of `Accept-Language`.
	Labels map[string]string `json:"labels"`
	// Each record maps the `key` of an essential to the value its `path` reaches in the body, `null` when the body does not have it.
	Records []map[string]any `json:"records"`
	// The essentials outside the list of a tool that lists, such as the cursor of the next page, by `key`. `null` when there are none.
	Fields map[string]any `json:"fields"`
}

// ToolGroup: The group of the toolkit the tool belongs to, one of the toolkit's `groups`. `null` in a toolkit without groups.
type ToolGroup struct {
	Key string `json:"key"`
	// In the language of `Accept-Language`.
	Name string `json:"name"`
}

type Toolkit struct {
	// The toolkit identifier, the one the integration session and `/merchants/credentials/{integration_slug}` receive.
	Slug string `json:"slug"`
	Name string `json:"name"`
	// In the language of `Accept-Language`.
	Description string `json:"description"`
	Category    string `json:"category"`
	// The name of the category, in the language of `Accept-Language`.
	CategoryName string `json:"category_name"`
	// The date of the spec's last change, as `YYYY-MM-DD`.
	Version string `json:"version"`
	// The app's official documentation the spec was written from.
	DocsURL string `json:"docs_url"`
	// The app's official logo, served by Connect at `/img/toolkits/{toolkit_slug}.svg`, or `.png` when the brand only publishes the icon as PNG, for the merchant's catalog. `null` when the app has no logo; the session screen shows the name's initial in that case.
	LogoURL *string `json:"logo_url"`
	// Whether your account can connect this toolkit right now: `true` when it has an `api_key` or `basic` mode, or an `oauth2` mode with your app registered.
	Ready bool          `json:"ready"`
	Auth  []ToolkitAuth `json:"auth"`
	// The host variables the end customer fills in when connecting, by name. Empty for most apps.
	BaseURLParams map[string]ToolkitBaseUrlParamsValue `json:"base_url_params"`
	// How the toolkit organizes its tools, in display order.
	Groups     []ToolkitGroup `json:"groups"`
	ToolsCount int            `json:"tools_count"`
	// How many of the tools are `recommended`.
	RecommendedCount int `json:"recommended_count"`
}

// ToolkitAppError: An app error, relayed with the app's status. `error` and `api_error` are what the integration and the app answered; `error_code` and `message` are how Connect names it.
type ToolkitAppError struct {
	// What Connect says about the error, in English. It can change: branch on `error_code`.
	Message string `json:"message"`
	// What the app's status means: `app_redirect` (3xx), `app_invalid_request` (400 and 422), `app_unauthorized` (401, the app refused the credential of the connection: reconnect it), `app_forbidden` (403, missing permission or scope), `app_not_found` (404), `app_conflict` (409), `app_rate_limited` (429,…
	ErrorCode string                  `json:"error_code"`
	Error     string                  `json:"error"`
	APIError  ToolkitAppErrorApiError `json:"api_error"`
	// The execution record at `GET /tools/executions/{uuid}`.
	ExecutionID *string `json:"execution_id,omitempty"`
}

type ToolkitAppErrorApiError struct {
	StatusCode int `json:"status_code"`
	// `retry-after`, `x-ratelimit-limit`, `x-ratelimit-remaining`, `x-ratelimit-reset`, `x-request-id` and, on a redirect, `location`, when the app sent them.
	Headers map[string]string `json:"headers"`
	// The app's error body, as it came. An integer beyond 64 bits comes as a string.
	Body any `json:"body"`
}

// ToolkitAuth: A toolkit connection mode. In `api_key` and `basic`, `fields` says what the end customer types (`key`, or `username` and `password`) and `steps` where they find it in the app. In `oauth2` there's no field: the connection goes through consent in the app, with the merchant's own app. `merchant_creden…
type ToolkitAuth struct {
	Mode string `json:"mode"`
	// `true` only in `oauth2`: connecting through this mode requires your app registered for the toolkit at `POST /merchants/credentials/{integration_slug}`, with the toolkit slug in place of `integration_slug`.
	MerchantCredentialRequired bool `json:"merchant_credential_required"`
	// The fields the end customer types, by name: `key`, or `username` and `password`. Only in `api_key` and `basic`.
	Fields map[string]ToolkitFormField `json:"fields,omitempty"`
	// Where the end customer finds the credential in the app, step by step. Only in `api_key` and `basic`.
	Steps []string `json:"steps,omitempty"`
	// The scopes requested at consent. The merchant credential can replace the list. Only in `oauth2`.
	Scopes []string `json:"scopes,omitempty"`
	// Whether your account already registered its app for this toolkit. Only in `oauth2`.
	MerchantCredentialRegistered *bool `json:"merchant_credential_registered,omitempty"`
	// The redirect URL to register in your OAuth app. Only in `oauth2`.
	CallbackURL *string `json:"callback_url,omitempty"`
	// How to create your OAuth app for this toolkit. Only in `oauth2`.
	Setup *ToolkitOauthSetup `json:"setup,omitempty"`
}

type ToolkitBaseUrlParamsValue struct {
	Label       string  `json:"label"`
	Placeholder *string `json:"placeholder,omitempty"`
	Format      string  `json:"format"`
}

type ToolkitExecution struct {
	UUID        string `json:"uuid"`
	ToolSlug    string `json:"tool_slug"`
	ToolkitSlug string `json:"toolkit_slug"`
	// Null when the connection has already been removed.
	CustomerToolkit *string `json:"customer_toolkit"`
	// The execution's customer, which `GET /merchants/tools/executions` needs to report.
	CustomerUUID string `json:"customer_uuid"`
	Method       string `json:"method"`
	// The URL reached in the app, without the query string, and with `[credential]` where the toolkit puts the key in the path. On a `tool_not_allowed` refusal, the URL the tool would have reached.
	URL string `json:"url"`
	// The `arguments` sent, decoded: a nested `{}` comes back as `[]`.
	Payload map[string]any `json:"payload"`
	// How the execution ended. `succeeded`: the app responded with a 2xx status. `refused`: a `tool_not_allowed` refusal, which never reaches the app. `failed`: every other execution, where the app responded with an error or a redirect, didn't respond in time, the integration failed, or the arguments wer…
	Outcome string `json:"outcome"`
	// The status the app responded with. Null when the app didn't respond, and on a `tool_not_allowed` refusal, which never reaches it.
	HTTPStatus *int `json:"http_status"`
	// The app's body, decoded, when it's JSON up to 64 KB: a nested `{}` comes back as `[]`. Above that, or when it isn't JSON, `{ truncated, body }` with the text cut at 64 KB. Null when the app didn't respond. The connection's credential never shows up.
	Response any `json:"response"`
	// When the app didn't respond: Connect's sentence (the app didn't respond in time, the integration failed, the tool is not allowed by the connection) or the refused argument. Null when the app responded.
	ErrorMessage *string `json:"error_message"`
	DurationMs   *int    `json:"duration_ms"`
	CreatedAt    string  `json:"created_at"`
}

type ToolkitExecutionError struct {
	Message string `json:"message"`
	// Stable identifier of the refusal. Branch on it, not on the message.
	ErrorCode string `json:"error_code"`
	// The execution record at `GET /tools/executions/{uuid}`, present when the call was actually made.
	ExecutionID *string `json:"execution_id,omitempty"`
}

type ToolkitFormField struct {
	Label       string  `json:"label"`
	Placeholder *string `json:"placeholder,omitempty"`
}

type ToolkitGroup struct {
	// The identifier of the group, the value of the `group` filter of `GET /toolkits/{toolkit_slug}/tools`.
	Key string `json:"key"`
	// In the language of `Accept-Language`.
	Name       string `json:"name"`
	ToolsCount int    `json:"tools_count"`
}

// ToolkitOauthSetup: How to create the OAuth app a toolkit connects with, in the developer console of the app. The texts come in the language of `Accept-Language`.
type ToolkitOauthSetup struct {
	// The page of the console where the app is created.
	PortalURL string `json:"portal_url"`
	// The kind of app to create.
	AppType string                  `json:"app_type"`
	Review  ToolkitOauthSetupReview `json:"review"`
	// What to do, in order. One of the steps registers the `callback_url` of the mode as the redirect of the app.
	Steps []string `json:"steps"`
}

type ToolkitOauthSetupReview struct {
	// Whether the provider reviews the app before it serves any account.
	Required bool `json:"required"`
	// What triggers the review and what works before it.
	Note string `json:"note"`
}

// ToolNotAllowedError: The connection's `allowed_tools` doesn't allow the tool, and nothing reached the app. `PATCH /customer-toolkits/{uuid}` changes what the connection allows.
type ToolNotAllowedError struct {
	Message   string `json:"message"`
	ErrorCode string `json:"error_code"`
	// The record of the refusal at `GET /tools/executions/{uuid}`, with `http_status` null.
	ExecutionID  *string      `json:"execution_id,omitempty"`
	AllowedTools AllowedTools `json:"allowed_tools"`
}

type UpdateAdParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string            `query:"customer_integration" json:"-"`
	Name                *string           `json:"name,omitempty"`
	Status              *string           `json:"status,omitempty"`
	Headline            *Nullable[string] `json:"headline,omitempty"`
	Body                *string           `json:"body,omitempty"`
	Description         *Nullable[string] `json:"description,omitempty"`
	LinkURL             *string           `json:"link_url,omitempty"`
	CallToAction        *string           `json:"call_to_action,omitempty"`
}

type UpdateAdResponse struct {
	Data AdsAd `json:"data"`
}

type UpdateAdsAdsetParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string                        `query:"customer_integration" json:"-"`
	Name                *string                       `json:"name,omitempty"`
	Status              *string                       `json:"status,omitempty"`
	Budget              *Nullable[AdsBudgetInput]     `json:"budget,omitempty"`
	Schedule            *UpdateAdsAdsetParamsSchedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
	Targeting   *UpdateAdsAdsetParamsTargeting   `json:"targeting,omitempty"`
	FacebookAds *UpdateAdsAdsetParamsFacebookAds `json:"facebook_ads,omitempty"`
}

type UpdateAdsAdsetParamsFacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal *string `json:"optimization_goal,omitempty"`
	// Required on create.
	BillingEvent *string `json:"billing_event,omitempty"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                   `json:"bid_amount,omitempty"`
	Placements *UpdateAdsAdsetParamsFacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *UpdateAdsAdsetParamsFacebookAdsTargeting  `json:"targeting,omitempty"`
}

type UpdateAdsAdsetParamsFacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type UpdateAdsAdsetParamsFacebookAdsTargeting struct {
	Interests               []any           `json:"interests,omitempty"`
	CustomAudiences         []any           `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any           `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *Nullable[bool] `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type UpdateAdsAdsetParamsSchedule struct {
	Start *Nullable[string] `json:"start,omitempty"`
	End   *Nullable[string] `json:"end,omitempty"`
}

// UpdateAdsAdsetParamsTargeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`.
type UpdateAdsAdsetParamsTargeting struct {
	Countries []string       `json:"countries,omitempty"`
	AgeMin    *Nullable[int] `json:"age_min,omitempty"`
	AgeMax    *Nullable[int] `json:"age_max,omitempty"`
	Genders   []string       `json:"genders,omitempty"`
}

type UpdateAdsAdsetResponse struct {
	Data AdsAdset `json:"data"`
}

type UpdateAdsCampaignParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string                              `query:"customer_integration" json:"-"`
	Name                *string                             `json:"name,omitempty"`
	Status              *string                             `json:"status,omitempty"`
	Budget              *Nullable[AdsBudgetInput]           `json:"budget,omitempty"`
	FacebookAds         *UpdateAdsCampaignParamsFacebookAds `json:"facebook_ads,omitempty"`
}

type UpdateAdsCampaignParamsFacebookAds struct {
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *Nullable[float64] `json:"spend_cap,omitempty"`
}

type UpdateAdsCampaignResponse struct {
	Data AdsCampaign `json:"data"`
}

type UpdateCustomerIntegrationStatusParams struct {
	Status IntegrationStatus `json:"status"`
}

type UpdateCustomerIntegrationStatusResponse struct {
	Success   bool              `json:"success"`
	OldStatus IntegrationStatus `json:"old_status"`
	NewStatus IntegrationStatus `json:"new_status"`
	Message   string            `json:"message"`
}

type UpdateCustomerParams struct {
	Name string `json:"name"`
}

type UpdateCustomerPaymentStatusParams struct {
	// Must differ from the customer's current state.
	IsPaying bool `json:"is_paying"`
}

type UpdateCustomerResponse struct {
	Customer Customer `json:"customer"`
}

type UpdateCustomerToolkitParams struct {
	AllowedTools AllowedTools `json:"allowed_tools"`
}

type UpdateCustomerToolkitResponse struct {
	CustomerToolkit CustomerToolkit `json:"customer_toolkit"`
}

type UpdateWebhookEndpointParams struct {
	// Same rules as creation.
	URL         *string            `json:"url,omitempty"`
	Events      []WebhookEventType `json:"events,omitempty"`
	Description *Nullable[string]  `json:"description,omitempty"`
	Active      *bool              `json:"active,omitempty"`
}

type UpdateWebhookEndpointResponse struct {
	WebhookEndpoint WebhookEndpoint `json:"webhook_endpoint"`
}

type UpdateWebhookSubscriptionParams struct {
	// `https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account.
	URL *string `json:"url,omitempty"`
	// Which events this address receives.
	Events []string `json:"events,omitempty"`
	// An inactive registration still exists and stops receiving.
	IsActive *bool `json:"is_active,omitempty"`
}

type UpdateWebhookSubscriptionResponse struct {
	WebhookSubscription *WebhookSubscription `json:"webhook_subscription,omitempty"`
}

type ValidateAdsParams struct {
	// The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored.
	CustomerIntegration string `query:"customer_integration" json:"-"`
	// The ad's name, and that of the created levels that don't have one.
	Name string `json:"name"`
	// The tree's final state. Everything is created paused and activated in the last step.
	Status *string `json:"status,omitempty"`
	// `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget…
	Campaign any `json:"campaign,omitempty"`
	// `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the…
	Adset any `json:"adset"`
	// `AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads.
	Ad any `json:"ad"`
}

type ValidateAdsParamsAdsetVariant1 struct {
	ID string `json:"id"`
}

type ValidateAdsParamsAdsetVariant2 struct {
	Name     *string                                 `json:"name,omitempty"`
	Budget   *Nullable[AdsBudgetInput]               `json:"budget,omitempty"`
	Schedule *ValidateAdsParamsAdsetVariant2Schedule `json:"schedule,omitempty"`
	// What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
	Targeting   *ValidateAdsParamsAdsetVariant2Targeting   `json:"targeting,omitempty"`
	FacebookAds *ValidateAdsParamsAdsetVariant2FacebookAds `json:"facebook_ads,omitempty"`
	TiktokAds   *AdsTikTokAdsetInput                       `json:"tiktok_ads,omitempty"`
}

type ValidateAdsParamsAdsetVariant2FacebookAds struct {
	// Required on create. Values in `GET /ads/options`.
	OptimizationGoal string `json:"optimization_goal"`
	// Required on create.
	BillingEvent string  `json:"billing_event"`
	BidStrategy  *string `json:"bid_strategy,omitempty"`
	// Requires `bid_strategy`.
	BidAmount  *float64                                             `json:"bid_amount,omitempty"`
	Placements *ValidateAdsParamsAdsetVariant2FacebookAdsPlacements `json:"placements,omitempty"`
	Targeting  *ValidateAdsParamsAdsetVariant2FacebookAdsTargeting  `json:"targeting,omitempty"`
	// Create only. Pixel, page, or custom conversion must belong to the connection's account.
	PromotedObject map[string]any `json:"promoted_object,omitempty"`
	// Create only.
	DestinationType *string `json:"destination_type,omitempty"`
	// Create only.
	AttributionSpec []any `json:"attribution_spec,omitempty"`
}

type ValidateAdsParamsAdsetVariant2FacebookAdsPlacements struct {
	PublisherPlatforms []string `json:"publisher_platforms,omitempty"`
	FacebookPositions  []string `json:"facebook_positions,omitempty"`
	InstagramPositions []string `json:"instagram_positions,omitempty"`
}

type ValidateAdsParamsAdsetVariant2FacebookAdsTargeting struct {
	Interests               []any           `json:"interests,omitempty"`
	CustomAudiences         []any           `json:"custom_audiences,omitempty"`
	ExcludedCustomAudiences []any           `json:"excluded_custom_audiences,omitempty"`
	AdvantageAudience       *Nullable[bool] `json:"advantage_audience,omitempty"`
	// Meta targeting spec for what Connect doesn't model. Modeled fields always win.
	Raw map[string]any `json:"raw,omitempty"`
}

type ValidateAdsParamsAdsetVariant2Schedule struct {
	Start *Nullable[string] `json:"start,omitempty"`
	End   *Nullable[string] `json:"end,omitempty"`
}

// ValidateAdsParamsAdsetVariant2Targeting: What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups.
type ValidateAdsParamsAdsetVariant2Targeting struct {
	Countries []string       `json:"countries,omitempty"`
	AgeMin    *Nullable[int] `json:"age_min,omitempty"`
	AgeMax    *Nullable[int] `json:"age_max,omitempty"`
	Genders   []string       `json:"genders,omitempty"`
}

type ValidateAdsParamsCampaignVariant1 struct {
	ID string `json:"id"`
}

type ValidateAdsParamsCampaignVariant2 struct {
	Name          *string                                       `json:"name,omitempty"`
	Budget        *Nullable[AdsBudgetInput]                     `json:"budget,omitempty"`
	FacebookAds   *ValidateAdsParamsCampaignVariant2FacebookAds `json:"facebook_ads,omitempty"`
	GoogleAdwords *AdsGoogleCampaignInput                       `json:"google_adwords,omitempty"`
	TiktokAds     *AdsTikTokCampaignInput                       `json:"tiktok_ads,omitempty"`
}

type ValidateAdsParamsCampaignVariant2FacebookAds struct {
	// Required on create. Doesn't change afterwards.
	Objective string `json:"objective"`
	// Required for credit, employment, housing, and politics.
	SpecialAdCategories []string `json:"special_ad_categories,omitempty"`
	// The campaign's spending limit, in the account's currency. `null` removes it.
	SpendCap *Nullable[float64] `json:"spend_cap,omitempty"`
}

// WebhookDelivery: An attempt to deliver an event to an endpoint.
type WebhookDelivery struct {
	// With the `dlv_` prefix.
	ID string `json:"id"`
	// The `id` of the delivered event. Null on a test send.
	EventID   *string `json:"event_id,omitempty"`
	EventType *string `json:"event_type,omitempty"`
	// Attempt number. Also increases between one manual resend and the next.
	Attempt int `json:"attempt"`
	// `pending`: scheduled. `failed`: failed and another attempt is scheduled. `exhausted`: failed and there are no more attempts.
	Status string `json:"status"`
	// The HTTP status your address responded with.
	ResponseStatus *int `json:"response_status,omitempty"`
	// Up to 1024 bytes of the body your address responded with.
	ResponseExcerpt *string `json:"response_excerpt,omitempty"`
	// When there was no usable response: `timeout`, `connection`, `redirect`, `unsafe_address` (the domain doesn't resolve or points to a private network) or `endpoint_disabled`.
	Error      *string `json:"error,omitempty"`
	DurationMs *int    `json:"duration_ms,omitempty"`
	// When a pending attempt will be made.
	NextAttemptAt *string `json:"next_attempt_at,omitempty"`
	// Creation.
	CreatedAt *string `json:"created_at,omitempty"`
}

// WebhookEndpoint: An address in your account that receives events, with its health state.
type WebhookEndpoint struct {
	ID          string   `json:"id"`
	URL         string   `json:"url"`
	Description *string  `json:"description,omitempty"`
	Events      []string `json:"events"`
	// An inactive endpoint still exists and stops receiving.
	Active bool `json:"active"`
	// When it was disabled.
	DisabledAt *string `json:"disabled_at,omitempty"`
	// `failures`: 72 hours failing nonstop. `gone`: the address responded 410. `manual`: disabled by you.
	DisabledReason *string `json:"disabled_reason,omitempty"`
	// Consecutive events that exhausted their attempts. Resets to zero on the first successful delivery.
	ConsecutiveFailures int `json:"consecutive_failures"`
	// Start of the current failure streak. Null while the endpoint is healthy.
	FirstFailureAt *string `json:"first_failure_at,omitempty"`
	// Last failed attempt.
	LastFailureAt *string `json:"last_failure_at,omitempty"`
	// Last successful delivery.
	LastSuccessAt *string `json:"last_success_at,omitempty"`
	// Creation.
	CreatedAt *string `json:"created_at,omitempty"`
	// Last change.
	UpdatedAt *string `json:"updated_at,omitempty"`
	// Present only on creation and rotation. Signs the deliveries: see the Webhooks section.
	Secret *string `json:"secret,omitempty"`
}

// WebhookEvent: The body of every delivery. `data.object` is the resource as its `GET` returns it, at the time of the event.
type WebhookEvent struct {
	// With the `evt_` prefix. Stable across resends: use it to deduplicate.
	ID         string `json:"id"`
	Object     string `json:"object"`
	Type       string `json:"type"`
	APIVersion string `json:"api_version"`
	// Unix timestamp of when the event happened.
	Created int `json:"created"`
	// `false` only on test sends.
	Livemode bool             `json:"livemode"`
	Data     WebhookEventData `json:"data"`
}

type WebhookEventData struct {
	// The resource. Null on a test when the account had no event of that type in the last 30 days.
	Object map[string]any `json:"object"`
	// On `customer_integration.status_updated`: the previous `status`.
	PreviousAttributes map[string]any `json:"previous_attributes,omitempty"`
	// On `customer_integration.status_updated`, when the change came from a token verification failure: the error returned by the platform.
	Error map[string]any `json:"error,omitempty"`
}

// WebhookEventType: An event type. The exact list your account can subscribe to comes in `available_events`, in `GET /webhooks/endpoints`.
type WebhookEventType string

const (
	WebhookEventTypePostPublished                    WebhookEventType = "post.published"
	WebhookEventTypePostPartiallyPublished           WebhookEventType = "post.partially_published"
	WebhookEventTypePostFailed                       WebhookEventType = "post.failed"
	WebhookEventTypeCustomerIntegrationStatusUpdated WebhookEventType = "customer_integration.status_updated"
	WebhookEventTypeCustomerIntegrationDeleted       WebhookEventType = "customer_integration.deleted"
	WebhookEventTypeIntegrationSessionOauthStarted   WebhookEventType = "integration_session.oauth_started"
	WebhookEventTypeIntegrationSessionOauthSaved     WebhookEventType = "integration_session.oauth_saved"
	WebhookEventTypeIntegrationSessionCompleted      WebhookEventType = "integration_session.completed"
)

// WebhookSubscription: An address in your account that receives events. `merchant_id` and the URL's deduplication key never leave here.
type WebhookSubscription struct {
	ID        int      `json:"id"`
	URL       string   `json:"url"`
	Events    []string `json:"events"`
	IsActive  bool     `json:"is_active"`
	CreatedAt *string  `json:"created_at,omitempty"`
	UpdatedAt *string  `json:"updated_at,omitempty"`
}

// WebhookEventTypes lists every value of WebhookEvent.Type.
var WebhookEventTypes = []string{"post.published", "post.partially_published", "post.failed", "customer_integration.status_updated", "customer_integration.deleted", "integration_session.oauth_started", "integration_session.oauth_saved", "integration_session.completed"}
