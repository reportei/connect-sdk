// Generated from spec/openapi.json by codegen. Do not edit.
/* eslint-disable */
import type { Uploadable } from "../core/uploads.js";

export interface AdsAd {
  /** The object's id on the ad platform (on Meta, the same as in Ads Manager). */
  id?: string;
  /** The Connect id. `null` when the object isn't in the Connect database (only with `source=external`). */
  uuid?: string | null;
  /** The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`). */
  customer_uuid?: string | null;
  /** The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted. */
  customer_integration_uuid?: string | null;
  /** `created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect. */
  origin?: "created" | "imported" | null;
  /** The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it. */
  synced_at?: string | null;
  /** Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`. */
  deleted_at?: string | null;
  campaign_id?: string | null;
  adset_id?: string | null;
  name?: string | null;
  status?: "active" | "paused" | null;
  /** The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`). */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info" | null;
  /** Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read. */
  issues?: AdsIssue[] | null;
  /** `post` is a boost. */
  format?: "image" | "video" | "post" | null;
  headline?: string | null;
  body?: string | null;
  description?: string | null;
  link_url?: string | null;
  call_to_action?: string | null;
  thumbnail_url?: string | null;
  facebook_ads?: AdsAdFacebookAds;
  created_at?: string | null;
  updated_at?: string | null;
  /** Google Ads ads only, in place of `facebook_ads`. */
  google_adwords?: AdsAdGoogleAdwords;
  /** TikTok Ads ads only, in place of `facebook_ads`. */
  tiktok_ads?: AdsAdTiktokAds;
  /** ChatGPT Ads ads only, in place of `facebook_ads`. A new ad is reviewed before it can deliver. */
  chatgpt_ads?: AdsAdChatgptAds;
  /** LinkedIn Ads ads only, in place of `facebook_ads`. An ad here is a LinkedIn creative backed by a dark post. */
  linkedin_ads?: AdsAdLinkedinAds;
  /** Pinterest Ads ads only, in place of `facebook_ads`. */
  pinterest_ads?: AdsAdPinterestAds;
}

/** ChatGPT Ads ads only, in place of `facebook_ads`. A new ad is reviewed before it can deliver. */
export interface AdsAdChatgptAds {
  /** The image, as `POST /ads/chatgpt_ads/media` named it. */
  file_id?: string | null;
  review_status?: "in_review" | "rejected" | "approved" | null;
}

export interface AdsAdFacebookAds {
  creative_id?: string | null;
  page_id?: string | null;
  instagram_account_id?: string | null;
  post_id?: string | null;
}

/** Google Ads ads only, in place of `facebook_ads`. */
export interface AdsAdGoogleAdwords {
  /** Google's policy review, e.g. `approved`, `approved_limited`, `disapproved`. */
  approval_status?: string | null;
}

export interface AdsAdInput {
  format: "image" | "video";
  headline?: string | null;
  body?: string | null;
  description?: string | null;
  /** Primary text variations Meta rotates per person (up to 5). With more than one variation of any text, send a single media item named by `hash` or `id` from `POST /ads/facebook_ads/media`: a feed and story pair takes one text of each kind. `body` comes first when both are sent. */
  bodies?: string[];
  /** Headline variations (up to 5). `headline` comes first when both are sent. */
  titles?: string[];
  /** Description variations (up to 5). `description` comes first when both are sent. */
  descriptions?: string[];
  link_url: string;
  /** Values in `GET /ads/options`. */
  call_to_action?: string;
  /** One file for all placements, or two: the feed version and the story version of the same creative, each with `placements`. With two, each file is referenced by what the account already has (`hash` or `id`, from `POST /ads/facebook_ads/media`), never by `url`. */
  media: AdsAdInputMediaItem[];
  facebook_ads: AdsAdInputFacebookAds;
}

export interface AdsAdInputFacebookAds {
  /** Must be a page of the connection's account. */
  page_id: string;
  instagram_account_id?: string;
  url_tags?: string;
  tracking_specs?: unknown[];
}

/** An image by `url` or `hash`; a video by `url` or `id`, with `thumbnail_url`. */
export interface AdsAdInputMediaItem {
  type: "image" | "video";
  url?: string;
  /** Image already uploaded to the account. */
  hash?: string;
  /** Video already uploaded to the account. */
  id?: string;
  thumbnail_url?: string;
  /** Only with two files: `feed` (Facebook and Instagram Feed) or `story` (Stories and Reels). */
  placements?: Array<"feed" | "story">;
}

/** LinkedIn Ads ads only, in place of `facebook_ads`. An ad here is a LinkedIn creative backed by a dark post. */
export interface AdsAdLinkedinAds {
  /** LinkedIn's own status, lowercase: `draft` reads as `paused`. */
  native_status?: string | null;
  /** LinkedIn's review of the ad, lowercase: `pending`, `approved`, `rejected` or `needs_review`. Absent while the ad is a draft. A creative under review cannot be paused (`422 creative_under_review`). */
  review_status?: string | null;
  is_serving?: boolean;
  /** Why the ad is not serving, lowercase, e.g. `under_review`, `campaign_stopped`. */
  serving_hold_reasons?: string[];
  /** The image of an image ad. Only on a read of one ad. */
  image_urn?: string | null;
  /** The video of a video ad. Only on a read of one ad. */
  video_urn?: string | null;
}

/** Pinterest Ads ads only, in place of `facebook_ads`. */
export interface AdsAdPinterestAds {
  /** The Pin the ad promotes. */
  pin_id?: string | null;
  /** Pinterest's summary status, lowercase. */
  secondary_status?: string | null;
}

export interface AdsAdset {
  /** The object's id on the ad platform (on Meta, the same as in Ads Manager). */
  id?: string;
  /** The Connect id. `null` when the object isn't in the Connect database (only with `source=external`). */
  uuid?: string | null;
  /** The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`). */
  customer_uuid?: string | null;
  /** The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted. */
  customer_integration_uuid?: string | null;
  /** `created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect. */
  origin?: "created" | "imported" | null;
  /** The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it. */
  synced_at?: string | null;
  /** Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`. */
  deleted_at?: string | null;
  campaign_id?: string | null;
  name?: string | null;
  status?: "active" | "paused" | null;
  /** The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`). */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info" | null;
  /** Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read. */
  issues?: AdsIssue[] | null;
  budget?: AdsBudget | null;
  schedule?: AdsAdsetSchedule | null;
  targeting?: AdsAdsetTargeting | null;
  facebook_ads?: AdsAdsetFacebookAds;
  created_at?: string | null;
  updated_at?: string | null;
  /** Google Ads objects only, in place of `facebook_ads`. A `demand_gen` ad set is an ad group; a `performance_max` one is an asset group, which carries the creative itself and has no ads. */
  google_adwords?: AdsAdsetGoogleAdwords;
  /** TikTok Ads ad groups only, in place of `facebook_ads`. Places come back as TikTok location ids, countries included. */
  tiktok_ads?: AdsAdsetTiktokAds;
  /** ChatGPT Ads ad groups only, in place of `facebook_ads`. An ad group has no budget, schedule or targeting of its own: they are the campaign's. */
  chatgpt_ads?: AdsAdsetChatgptAds;
  /** LinkedIn Ads ad sets only, in place of `facebook_ads`. An ad set here is a LinkedIn campaign. Places come back as LinkedIn geo ids. */
  linkedin_ads?: AdsAdsetLinkedinAds;
  /** Pinterest Ads ad groups only, in place of `facebook_ads`. The budget and the schedule are the campaign's, so `budget` is `null`. */
  pinterest_ads?: AdsAdsetPinterestAds;
}

/** ChatGPT Ads ad groups only, in place of `facebook_ads`. An ad group has no budget, schedule or targeting of its own: they are the campaign's. */
export interface AdsAdsetChatgptAds {
  /** `fixed_bid` or `maximize_clicks`. */
  bid_strategy?: string | null;
  /** The most it pays per billing event (a click, or an impression), in the account's currency. `null` with `maximize_clicks`. */
  bid_amount?: number | null;
  /** `click` or `impression`, from the campaign's objective. */
  billing_event?: string | null;
  context_hints?: string[];
}

export interface AdsAdsetDuplicateRequest {
  name: string;
  /** Default `paused`. */
  status?: "paused" | "active";
  /** The target campaign, by `id` or `uuid`. Without it, the copy stays in the source's campaign. */
  campaign_id?: string;
  budget?: AdsBudgetInput | null;
  schedule?: AdsAdsetDuplicateRequestSchedule;
}

export interface AdsAdsetDuplicateRequestSchedule {
  start?: string | null;
  end?: string | null;
}

export interface AdsAdsetFacebookAds {
  optimization_goal?: string | null;
  billing_event?: string | null;
  bid_strategy?: string | null;
  bid_amount?: number | null;
  daily_min_spend_target?: number | null;
  daily_spend_cap?: number | null;
  lifetime_min_spend_target?: number | null;
  lifetime_spend_cap?: number | null;
  placements?: Record<string, unknown> | null;
  targeting?: AdsAdsetFacebookAdsTargeting | null;
}

export interface AdsAdsetFacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  raw?: Record<string, unknown>;
}

/** Google Ads objects only, in place of `facebook_ads`. A `demand_gen` ad set is an ad group; a `performance_max` one is an asset group, which carries the creative itself and has no ads. */
export interface AdsAdsetGoogleAdwords {
  type?: "demand_gen" | "performance_max" | null;
}

/** An ad set. On Meta, `targeting` and `facebook_ads` are required. On Google Ads it is a Demand Gen ad group and takes only `campaign_id`, `name` and `status`. On TikTok Ads it is an ad group of a Traffic, Reach or Video views campaign: `campaign_id`, `name`, `status`, a `budget` unless the campaign has one (CBO), `schedule` (`end` required with a lifetime budget), `targeting` (countries, age in TikTok's groups, genders) and `tiktok_ads`. On LinkedIn Ads it is a LinkedIn campaign: `campaign_id`, `name`, `status`, a daily `budget` (required), `schedule` and `linkedin_ads` (the organization, the… */
export interface AdsAdsetInput {
  /** The campaign, by its `id` or by the Connect `uuid`. */
  campaign_id: string;
  name: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  schedule?: AdsAdsetInputSchedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
  targeting?: AdsAdsetInputTargeting;
  facebook_ads?: AdsAdsetInputFacebookAds;
  tiktok_ads?: AdsTikTokAdsetInput;
  chatgpt_ads?: AdsChatgptAdsetInput;
  linkedin_ads?: AdsLinkedInAdsetInput;
  pinterest_ads?: AdsPinterestAdsetInput;
}

export interface AdsAdsetInputFacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: AdsAdsetInputFacebookAdsPlacements;
  targeting?: AdsAdsetInputFacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface AdsAdsetInputFacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface AdsAdsetInputFacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface AdsAdsetInputSchedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
export interface AdsAdsetInputTargeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

/** LinkedIn Ads ad sets only, in place of `facebook_ads`. An ad set here is a LinkedIn campaign. Places come back as LinkedIn geo ids. */
export interface AdsAdsetLinkedinAds {
  /** The organization the ads are published as. */
  organization_id?: string | null;
  /** In the networks' common vocabulary: `traffic` (Website visit), `reach` (Brand awareness), `engagement` or `video_views`. Any other objective reads back as LinkedIn names it, in lowercase (e.g. `lead_generation`), and takes no ads here. */
  objective?: string | null;
  /** Lowercase, e.g. `sponsored_updates`. Only `sponsored_updates` takes ads here. */
  campaign_type?: string | null;
  /** The ads the campaign runs: `image` or `video`. LinkedIn fixes it when the campaign is created, so an ad of the other format is refused. Another format reads back as LinkedIn names it, in lowercase; `null` when LinkedIn has not set one yet. */
  ad_format?: string | null;
  /** LinkedIn's own status, lowercase: `draft` reads as `paused`. */
  native_status?: string | null;
  /** `cpc`, `cpm`, `cpv`, or LinkedIn's own value, lowercase, for a cost type Connect does not create. */
  cost_type?: string | null;
  /** `manual`, `max_clicks`, `max_impressions`, `max_video_views`, or LinkedIn's own value, lowercase, for a goal Connect does not create. */
  optimization_goal?: string | null;
  /** The manual bid, in the account's currency. */
  bid_amount?: number | null;
  location_ids?: string[];
  excluded_location_ids?: string[];
  locale?: AdsAdsetLinkedinAdsLocale | null;
  /** `not_political`, `political` or `not_declared`. */
  political_intent?: string | null;
  audience_expansion?: boolean;
  audience_network?: boolean;
  serving_statuses?: string[];
}

export interface AdsAdsetLinkedinAdsLocale {
  country?: string | null;
  language?: string | null;
}

/** Pinterest Ads ad groups only, in place of `facebook_ads`. The budget and the schedule are the campaign's, so `budget` is `null`. */
export interface AdsAdsetPinterestAds {
  bid_strategy?: "automatic" | "max_bid" | null;
  bid_amount?: number | null;
  placement_group?: "all" | "search" | "browse" | "other" | null;
  regions?: string[];
  locales?: string[];
  interest_ids?: string[];
  audience_ids?: string[];
  excluded_audience_ids?: string[];
  /** Pinterest's summary status, lowercase. */
  secondary_status?: string | null;
}

export interface AdsAdsetSchedule {
  start?: string | null;
  end?: string | null;
}

export interface AdsAdsetTargeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: string[];
}

/** TikTok Ads ad groups only, in place of `facebook_ads`. Places come back as TikTok location ids, countries included. */
export interface AdsAdsetTiktokAds {
  optimization_goal?: string | null;
  bid_strategy?: "lowest_cost" | "cost_cap" | null;
  bid_amount?: number | null;
  frequency?: AdsAdsetTiktokAdsFrequency | null;
  audience_ids?: string[];
  excluded_audience_ids?: string[];
  placements?: string[];
  location_ids?: string[];
  /** TikTok's detail of the status, lowercase, e.g. `adgroup_status_not_start`. */
  secondary_status?: string | null;
}

export interface AdsAdsetTiktokAdsFrequency {
  impressions?: number;
  days?: number;
}

/** Only what is sent changes. A partial targeting is merged with the current one. On ChatGPT Ads an ad group takes `name`, `status` and `chatgpt_ads` (its bid); the budget, schedule and targeting are the campaign's. */
export interface AdsAdsetUpdate {
  /** ChatGPT Ads only. The bid, in the account's currency per billing event. */
  chatgpt_ads?: AdsAdsetUpdateChatgptAds;
  name?: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  schedule?: AdsAdsetUpdateSchedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
  targeting?: AdsAdsetUpdateTargeting;
  facebook_ads?: AdsAdsetUpdateFacebookAds;
}

/** ChatGPT Ads only. The bid, in the account's currency per billing event. */
export interface AdsAdsetUpdateChatgptAds {
  bid_strategy?: "fixed_bid" | "maximize_clicks";
  /** Not with `maximize_clicks`. */
  bid_amount?: number;
}

export interface AdsAdsetUpdateFacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal?: string;
  /** Required on create. */
  billing_event?: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: AdsAdsetUpdateFacebookAdsPlacements;
  targeting?: AdsAdsetUpdateFacebookAdsTargeting;
}

export interface AdsAdsetUpdateFacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface AdsAdsetUpdateFacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface AdsAdsetUpdateSchedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
export interface AdsAdsetUpdateTargeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

/** TikTok Ads ads only, in place of `facebook_ads`. */
export interface AdsAdTiktokAds {
  identity_id?: string | null;
  /** Lowercase: `tt_user`, `bc_auth_tt`, `customized_user`. */
  identity_type?: string | null;
  video_id?: string | null;
  cover_image_id?: string | null;
  /** TikTok's review and delivery detail, lowercase, e.g. `ad_status_audit`, `ad_status_audit_deny`. */
  secondary_status?: string | null;
}

/** Only what is sent changes. Changing a text swaps the creative and sends the ad back to review. `headline` and `description` accept `null` to clear. */
export interface AdsAdUpdate {
  name?: string;
  status?: "active" | "paused";
  headline?: string | null;
  body?: string;
  description?: string | null;
  link_url?: string;
  call_to_action?: string;
}

/** The creative comes from the post. Texts and media aren't part of a boost. */
export interface AdsBoostAdInput {
  /** The post to boost, from `GET /ads/facebook_ads/posts`. */
  post_id: string;
  link_url?: string;
  call_to_action?: string;
  facebook_ads: AdsBoostAdInputFacebookAds;
}

export interface AdsBoostAdInputFacebookAds {
  /** The account that owns the post. Post ownership is proven through it. */
  instagram_account_id: string;
  page_id?: string;
  url_tags?: string;
  tracking_specs?: unknown[];
}

export interface AdsBoostRequest {
  /** The ad's name, and that of the created levels that don't have one. */
  name: string;
  /** The tree's final state. Everything is created paused and activated in the last step. */
  status?: "active" | "paused";
  /** `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. */
  campaign?: AdsBoostRequestCampaignVariant1 | AdsBoostRequestCampaignVariant2;
  /** `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. */
  adset: AdsBoostRequestAdsetVariant1 | AdsBoostRequestAdsetVariant2;
  ad: AdsBoostAdInput;
}

export interface AdsBoostRequestAdsetVariant1 {
  id: string;
}

export interface AdsBoostRequestAdsetVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  schedule?: AdsBoostRequestAdsetVariant2Schedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
  targeting?: AdsBoostRequestAdsetVariant2Targeting;
  facebook_ads?: AdsBoostRequestAdsetVariant2FacebookAds;
}

export interface AdsBoostRequestAdsetVariant2FacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: AdsBoostRequestAdsetVariant2FacebookAdsPlacements;
  targeting?: AdsBoostRequestAdsetVariant2FacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface AdsBoostRequestAdsetVariant2FacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface AdsBoostRequestAdsetVariant2FacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface AdsBoostRequestAdsetVariant2Schedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
export interface AdsBoostRequestAdsetVariant2Targeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface AdsBoostRequestCampaignVariant1 {
  id: string;
}

export interface AdsBoostRequestCampaignVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  facebook_ads?: AdsBoostRequestCampaignVariant2FacebookAds;
}

export interface AdsBoostRequestCampaignVariant2FacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

/** Budget in the **ad account's currency**, never in cents: `50` is fifty reais in a BRL account. */
export interface AdsBudget {
  amount?: number;
  type?: "daily" | "lifetime";
  /** Where the budget lives. Read-only. */
  level?: "campaign" | "adset";
  currency?: string | null;
}

/** Budget in the **ad account's currency**, never in cents. The level is where it sits: on the campaign it's CBO, on the ad set it's ABO. In `facebook_ads` it can sit on either one, never on both. */
export interface AdsBudgetInput {
  amount: number;
  /** `lifetime` requires `schedule.end` on the ad set. */
  type?: "daily" | "lifetime";
}

export interface AdsCampaign {
  /** The object's id on the ad platform (on Meta, the same as in Ads Manager). */
  id?: string;
  /** The Connect id. `null` when the object isn't in the Connect database (only with `source=external`). */
  uuid?: string | null;
  /** The customer that owns the account. `null` when the object isn't in the Connect database (only with `source=external`). */
  customer_uuid?: string | null;
  /** The connection through which Connect last reached the account. `null` when the object isn't in the Connect database, or when that connection was deleted. */
  customer_integration_uuid?: string | null;
  /** `created`: Connect created it. `imported`: it was created elsewhere and entered the database on the first write through Connect. */
  origin?: "created" | "imported" | null;
  /** The last time Connect checked this object at the integration. Database reads show the last known state; `refresh=true` updates it. */
  synced_at?: string | null;
  /** Deleted by Connect, or found to be deleted. Only shows up with `include_deleted=true`. */
  deleted_at?: string | null;
  name?: string | null;
  status?: "active" | "paused" | null;
  /** The status the platform actually applies, combining the object's own, that of the levels above, and review: `pending_review` under review, `disapproved` rejected, `with_issues` with problems (the reason comes in `issues`). */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info" | null;
  /** Why the platform is holding the object: delivery problems at any level and, on an ad, the review rejection reason. Empty list when there's nothing to report. `null` when the object's state wasn't read. */
  issues?: AdsIssue[] | null;
  budget?: AdsBudget | null;
  adsets_count?: number | null;
  facebook_ads?: AdsCampaignFacebookAds;
  created_at?: string | null;
  updated_at?: string | null;
  /** Google Ads objects only, in place of `facebook_ads`. */
  google_adwords?: AdsCampaignGoogleAdwords;
  /** TikTok Ads objects only, in place of `facebook_ads`. */
  tiktok_ads?: AdsCampaignTiktokAds;
  /** ChatGPT Ads campaigns only, in place of `facebook_ads`. The budget is always the campaign's, so `budget` is never `null`. */
  chatgpt_ads?: AdsCampaignChatgptAds;
  /** LinkedIn Ads objects only, in place of `facebook_ads`. A campaign here is a LinkedIn campaign group: it has no budget of its own (`budget` is always `null`), and `paused` also covers a draft, an archived and a completed group. */
  linkedin_ads?: AdsCampaignLinkedinAds;
  /** Pinterest Ads objects only, in place of `facebook_ads`. */
  pinterest_ads?: AdsCampaignPinterestAds;
}

/** ChatGPT Ads campaigns only, in place of `facebook_ads`. The budget is always the campaign's, so `budget` is never `null`. */
export interface AdsCampaignChatgptAds {
  /** Lowercase: `traffic`, `reach`, or `conversions` for a campaign created outside Connect. */
  objective?: string | null;
  schedule?: AdsCampaignChatgptAdsSchedule;
  /** Every place the campaign runs in, by id. A country sent in `countries` is stored by ChatGPT Ads as its location id and comes back here (`BR` is `1000030`). Empty when the campaign runs everywhere. */
  location_ids?: string[];
  /** Empty when the campaign has no platform restriction. */
  platforms?: string[];
}

export interface AdsCampaignChatgptAdsSchedule {
  start?: string | null;
  end?: string | null;
}

export interface AdsCampaignDuplicateRequest {
  name: string;
  /** Default `paused`. */
  status?: "paused" | "active";
  budget?: AdsBudgetInput | null;
}

export interface AdsCampaignFacebookAds {
  objective?: string | null;
  spend_cap?: number | null;
  bid_strategy?: string | null;
}

/** Google Ads objects only, in place of `facebook_ads`. */
export interface AdsCampaignGoogleAdwords {
  type?: "demand_gen" | "performance_max" | null;
}

/** A campaign. `facebook_ads` is required on Meta, `google_adwords` and a daily `budget` on Google Ads. On TikTok Ads, `tiktok_ads`, and a `budget` only for CBO. On ChatGPT Ads, `chatgpt_ads` and a `budget` (daily or lifetime, in the account's currency), always the campaign's. ChatGPT Ads sets the minimum by currency (25 a day in BRL) and says it only when the campaign is written: below it, the create or edit answers `422 budget_below_minimum`, and `POST /ads/validate` does not catch it. On LinkedIn Ads, only `name` and `status`: it is a campaign group, and the budget is the ad set's. */
export interface AdsCampaignInput {
  name: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  facebook_ads?: AdsCampaignInputFacebookAds;
  google_adwords?: AdsGoogleCampaignInput;
  tiktok_ads?: AdsTikTokCampaignInput;
  chatgpt_ads?: AdsChatgptCampaignInput;
  pinterest_ads?: AdsPinterestCampaignInput;
}

export interface AdsCampaignInputFacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

/** LinkedIn Ads objects only, in place of `facebook_ads`. A campaign here is a LinkedIn campaign group: it has no budget of its own (`budget` is always `null`), and `paused` also covers a draft, an archived and a completed group. */
export interface AdsCampaignLinkedinAds {
  /** A total budget given to the group outside Connect: a cap on what its ad sets spend, in the account's currency. The ad sets keep their own daily budgets, so `budget` is `null`. */
  spend_cap?: number | null;
  /** LinkedIn's own status, lowercase: `draft`, `active`, `paused`, `archived`, `completed`, `canceled`, `pending_deletion` or `removed`. */
  native_status?: string | null;
  schedule_start?: string | null;
  schedule_end?: string | null;
  /** Why the group is or is not serving, lowercase, e.g. `billing_hold`. */
  serving_statuses?: string[];
}

/** Pinterest Ads objects only, in place of `facebook_ads`. */
export interface AdsCampaignPinterestAds {
  /** Pinterest's objective, lowercase: `traffic`, `reach` or `video_views`. A campaign of another objective answers it lowercase, as Pinterest names it (e.g. `web_conversion`, or `video_view` for one made before Pinterest retired it). */
  objective?: string | null;
  /** Whether the campaign shares its budget among its ad groups (CBO). Always `true` on what Connect creates. */
  campaign_budget_optimization?: boolean;
  /** A budget set on Pinterest without CBO: a cap on the campaign's spending, in the account's currency. The ad groups keep their own budgets, so `budget` is `null`. */
  spend_cap?: number | null;
  /** Where the schedule lives: the campaign's, since an ad group of a CBO campaign takes none. */
  schedule?: AdsCampaignPinterestAdsSchedule;
  /** Pinterest's summary status, lowercase, e.g. `running`, `not_started`, `completed`. */
  secondary_status?: string | null;
}

/** Where the schedule lives: the campaign's, since an ad group of a CBO campaign takes none. */
export interface AdsCampaignPinterestAdsSchedule {
  start?: string | null;
  end?: string | null;
}

/** TikTok Ads objects only, in place of `facebook_ads`. */
export interface AdsCampaignTiktokAds {
  /** TikTok's objective, lowercase: `traffic`, `reach`, `video_views`… */
  objective?: string | null;
  /** A budget set on TikTok without CBO: a cap on the campaign's spending, in the account's currency. The ad groups keep their own budgets, so `budget` is `null`. */
  spend_cap?: number | null;
  /** TikTok's detail of the status, lowercase, e.g. `campaign_status_disable`. */
  secondary_status?: string | null;
}

/** Only what is sent changes. At least one field. */
export interface AdsCampaignUpdate {
  name?: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  facebook_ads?: AdsCampaignUpdateFacebookAds;
}

export interface AdsCampaignUpdateFacebookAds {
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

/** A ChatGPT Ads ad account. */
export interface AdsChatgptAccount {
  id?: string | null;
  name?: string | null;
  /** The currency of every amount in this account (budgets and bids). */
  currency?: string | null;
  timezone?: string | null;
  /** Lowercase: `active` or `paused`. */
  status?: string | null;
  /** The review of the account's brand. */
  review?: AdsChatgptAccountReview | null;
}

/** The review of the account's brand. */
export interface AdsChatgptAccountReview {
  status?: "in_review" | "rejected" | "approved" | null;
  /** Why, when ChatGPT Ads says, e.g. `missing_favicon`. */
  reason?: string | null;
}

/** The ad on a ChatGPT Ads connection: a chat card with one image. It is reviewed before it can deliver (`chatgpt_ads.review_status`). */
export interface AdsChatgptAdInput {
  format: "image";
  headline: string;
  body: string;
  /** Landing page. It has to be reachable: ChatGPT Ads crawls it. */
  link_url: string;
  chatgpt_ads: AdsChatgptAdInputChatgptAds;
}

export interface AdsChatgptAdInputChatgptAds {
  /** `file_id` of an image from `POST /ads/chatgpt_ads/media`. */
  file_id: string;
}

/** ChatGPT Ads ad groups only: the bid and the context hints. Optional: a Traffic campaign with a daily budget maximizes clicks by default. */
export interface AdsChatgptAdsetInput {
  /** `fixed_bid` takes `bid_amount`. `maximize_clicks` lets ChatGPT Ads adjust the bid, and needs a Traffic campaign with a daily budget. Without it: `fixed_bid` when there is a `bid_amount`, otherwise `maximize_clicks`. */
  bid_strategy?: "fixed_bid" | "maximize_clicks";
  /** In the account's currency per billing event: per click on Traffic, **per impression** on Reach (a CPM of 60 is 0.06). Required on Reach and with `fixed_bid`. */
  bid_amount?: number;
  /** Free-form keywords or descriptions of when the ad is useful, which guide when it shows. */
  context_hints?: string[];
}

/** A new ChatGPT Ads campaign. The budget (in `budget`), the schedule and the places are the campaign's, and every ad group under it shares them. Without a place, it runs everywhere ChatGPT Ads does. Created paused. */
export interface AdsChatgptCampaignInput {
  /** `traffic` (optimizes for clicks, billed per click) or `reach` (billed per impression, with a fixed bid). It does not change afterwards. */
  objective: "traffic" | "reach";
  schedule?: AdsChatgptCampaignInputSchedule;
  /** Countries by ISO code, a shortcut on create: ChatGPT Ads stores each one as its location id, and reads answer it in `location_ids`, never here. To know the id beforehand, `GET /ads/targeting/search?type=geo` answers it with `type` and `country_code`. */
  countries?: string[];
  /** Regions and markets by id, from `GET /ads/targeting/search?type=geo`. Summed with `countries`. */
  location_ids?: string[];
  /** Where in ChatGPT the ads show. Without it, everywhere. */
  platforms?: Array<"ios_app" | "android_app" | "web" | "desktop_web" | "ios_web" | "android_web">;
}

export interface AdsChatgptCampaignInputSchedule {
  start?: string | null;
  /** In the future, after `start`. */
  end?: string | null;
}

export interface AdsChatgptMediaResponse {
  data: AdsChatgptMediaResponseData;
}

export interface AdsChatgptMediaResponseData {
  type: "image";
  status: "ready";
  /** What `ad.chatgpt_ads.file_id` names the image by. */
  file_id: string;
}

export interface AdsDeleted {
  data: AdsDeletedData;
}

export interface AdsDeletedData {
  id?: string;
  deleted?: boolean;
}

export interface AdsDuplicateRequest {
  /** Without a name, the integration assigns one. The copy is always created paused. */
  name?: string;
}

/** The ads module's single error envelope. Branch on `error_code`, never on the message. */
export interface AdsError {
  message: string;
  /** `validation_error`, `forbidden`, `idempotency_key_required`, `idempotency_key_invalid`, `idempotency_key_reused`, `operation_in_progress`, `budget_level_mismatch`, `boosted_creative_not_replaceable`, `asset_feed_creative_not_replaceable`, `ads_connection_expired`, `integration_revoked`, `ads_unsupported_integration`, `ads_object_not_found`, `ads_video_not_ready`, `ads_video_upload_timeout`, `ads_… */
  error_code: string;
  /** Only in `validation_error`: field → messages. */
  errors?: Record<string, string[]>;
  /** Only in `validation_error`, when a refused field is an enum: what was accepted. */
  supported_values?: Record<string, string[]>;
  /** The integration's raw error, when the refusal came from it. */
  integration_error?: AdsErrorIntegrationError | null;
  /** In `ads_connection_expired`: the connection's new status. In `integration_revoked`: `revoked`. */
  integration_status?: string;
  /** What the operation created and **couldn't** undo, for you to remove. Everything is created paused, so it doesn't spend. */
  created?: AdsErrorCreatedItem[];
  /** In `ads_video_not_ready`: the already uploaded video. Repeat the call with the same `Idempotency-Key`: the video is reused. */
  video_id?: string;
  /** In `budget_level_mismatch`: where this campaign's budget lives. */
  budget_level?: "campaign" | "adset";
  /** In `ad_format_mismatch`: the format of the ads the existing ad set runs. */
  ad_format?: string;
  /** In `operation_in_progress`: seconds until you can retry. */
  retry_after?: number;
}

export interface AdsErrorCreatedItem {
  level?: "campaign" | "adset" | "ad";
  id?: string;
}

/** The integration's raw error, when the refusal came from it. */
export interface AdsErrorIntegrationError {
  integration?: string;
  /** The integration's own error code: a number on Meta, Google Ads and TikTok Ads, a word (`invalid_request`) on ChatGPT Ads. */
  code?: number | string | null;
  subcode?: number | null;
  user_message?: string | null;
}

/** The ad on a Google Ads connection. Under Performance Max the assets go into a new asset group or into the existing one the ad set names; under Demand Gen they make a new ad in the ad group named or created. Google's per-type limits apply (PMax: 3–15 titles of 30 characters, 1–5 long headlines, 2–5 descriptions; Demand Gen: 1–5 titles of 40, 1–5 descriptions, `business_name` and a logo). */
export interface AdsGoogleAdInput {
  format: "image" | "video";
  /** Headlines. */
  titles: string[];
  descriptions: string[];
  /** Final URL. */
  link_url: string;
  google_adwords?: AdsGoogleAdInputGoogleAdwords;
}

export interface AdsGoogleAdInputGoogleAdwords {
  long_headlines?: string[];
  business_name?: string;
  images?: AdsGoogleAdInputGoogleAdwordsImagesItem[];
  /** `asset_id` of ready videos. */
  video_asset_ids?: string[];
  logo_asset_ids?: string[];
}

export interface AdsGoogleAdInputGoogleAdwordsImagesItem {
  field: "marketing" | "square" | "portrait" | "logo" | "landscape_logo";
  /** From `POST /ads/google_adwords/media`. */
  asset_id: string;
}

/** A new Google Ads campaign. Its budget is the campaign's `budget`, daily only, and required. */
export interface AdsGoogleCampaignInput {
  type: "demand_gen" | "performance_max";
  /** How the campaign bids. Without it, `maximize_conversions`. */
  bidding?: AdsGoogleCampaignInputBidding;
}

/** How the campaign bids. Without it, `maximize_conversions`. */
export interface AdsGoogleCampaignInputBidding {
  strategy?: "maximize_conversions" | "maximize_conversion_value";
  /** With `maximize_conversions`: the cost per conversion to aim at, in the account's currency. */
  target_cpa?: number;
  /** With `maximize_conversion_value`: the return on ad spend to aim at (4 = 400%). */
  target_roas?: number;
}

/** A TikTok account an ad can run as. */
export interface AdsIdentity {
  id?: string;
  /** Lowercase: `tt_user`, `bc_auth_tt` (a TikTok account authorized through Business Center) or `customized_user`. */
  type?: string | null;
  name?: string | null;
  image_url?: string | null;
}

export interface AdsIssue {
  /** The problem code on the platform. `ad_review` when it comes from the ad review. */
  code: string | null;
  message: string | null;
}

/** The ad on a LinkedIn Ads connection: one image or one video in a dark post of the campaign's organization. The organization comes from the ad set, and the format has to be the ad set's (`adset.linkedin_ads.ad_format`). */
export interface AdsLinkedInAdInput {
  format: "image" | "video";
  /** The text above the image or video. */
  body: string;
  /** Landing page. Required in a `traffic` ad set; optional in the others. */
  link_url?: string;
  /** The button. Required with `link_url`, and refused without it. */
  call_to_action?: "learn_more" | "sign_up" | "download" | "register" | "request_demo" | "apply" | "subscribe" | "shop_now" | "buy_now" | "see_more" | "join" | "attend" | "get_quote";
  linkedin_ads: AdsLinkedInAdInputLinkedinAds;
}

export interface AdsLinkedInAdInputLinkedinAds {
  /** Required with `format: image`, refused otherwise. `image_urn` of an image from `POST /ads/linkedin_ads/media`, or from `GET /ads/linkedin_ads/library`. LinkedIn only takes an image the ad set's organization owns. */
  image_urn?: string;
  /** Required with `format: video`, refused otherwise. `video_urn` of a video from `POST /ads/linkedin_ads/media`, or from `GET /ads/linkedin_ads/library`, once `GET /ads/linkedin_ads/videos/{id}` says `ready` (else `409 ads_video_not_ready`). LinkedIn only takes a video the ad set's organization owns. */
  video_urn?: string;
  /** Image ads only. */
  alt_text?: string;
}

/** LinkedIn Ads ad sets only (a LinkedIn campaign of sponsored content): the objective, the format of its ads, the organization, the places, the language, the political declaration, the cost type and the bid. Values in `GET /ads/options`. */
export interface AdsLinkedInAdsetInput {
  /** `traffic` is LinkedIn's Website visit, `reach` its Brand awareness, `engagement` its Engagement and `video_views` its Video views. */
  objective?: "traffic" | "reach" | "engagement" | "video_views";
  /** The ads the campaign runs. LinkedIn fixes it when the campaign is created. `video_views` takes `video` only; the others take either, `image` by default. Inside `POST /ads` it is the format of `ad`, and a different one is refused. */
  ad_format?: "image" | "video";
  /** The organization the ads are published as, from `GET /ads/linkedin_ads/organizations`. LinkedIn only takes one the connected member administers or posts sponsored content for. */
  organization_id: string;
  /** Where the ads run, by LinkedIn geo id, from `GET /ads/targeting/search?type=geo`. */
  location_ids: string[];
  /** Places to leave out, by geo id. */
  excluded_location_ids?: string[];
  /** The locale of the campaign. LinkedIn only takes the combinations it supports. */
  locale: AdsLinkedInAdsetInputLocale;
  /** The interface languages of the members reached, like `pt_BR`. Without it, the one of `locale`. */
  interface_locales?: string[];
  /** How LinkedIn charges, by objective and goal (default first): `traffic` and `engagement`: `max_clicks` takes `cpm`, `manual` takes `cpc` or `cpm`; `reach`: `max_impressions` and `manual` take `cpm`; `video_views`: `max_video_views` takes `cpv`, `manual` takes `cpv` or `cpm`. Anything else is refused (`422`). */
  cost_type?: "cpc" | "cpm" | "cpv";
  /** By objective (default first): `traffic` and `engagement`: `max_clicks` or `manual`; `reach`: `max_impressions` or `manual`; `video_views`: `max_video_views` or `manual`. `manual` bids `bid_amount` per event; the others let LinkedIn bid for the goal. */
  optimization_goal?: "manual" | "max_clicks" | "max_impressions" | "max_video_views";
  /** Required with `manual`, and refused otherwise, in the account's currency. */
  bid_amount?: number;
  /** The political declaration LinkedIn requires. It is the merchant's to make: Connect never fills it in. */
  political_intent: "not_political" | "political" | "not_declared";
  audience_expansion?: boolean;
  /** Delivery on LinkedIn's Audience Network. */
  audience_network?: boolean;
}

/** The locale of the campaign. LinkedIn only takes the combinations it supports. */
export interface AdsLinkedInAdsetInputLocale {
  /** ISO 3166 country, e.g. `BR`. */
  country: string;
  /** ISO 639 language, e.g. `pt`. */
  language: string;
}

export interface AdsOptions {
  data: AdsOptionsData;
}

export interface AdsOptionsData {
  integration_slug?: "facebook_ads" | "google_adwords" | "tiktok_ads" | "chatgpt_ads" | "linkedin_ads" | "pinterest_ads";
  /** Which levels the budget can sit on, and of which types. */
  budget?: Record<string, unknown>;
  /** The values of the fields every ads integration has. */
  common?: Record<string, unknown>;
  /** This integration's block, level by level: the accepted fields and the values for each. */
  facebook_ads?: Record<string, unknown>;
  /** Google Ads' block: the campaign types an ad goes into and the fields of its `ad.google_adwords`. */
  google_adwords?: AdsOptionsDataGoogleAdwords;
  /** TikTok Ads' block: the objectives a campaign takes, the optimization goals of each, the bid strategies, the age edges and genders of `targeting`, the identity types and the fields of `ad.tiktok_ads`. */
  tiktok_ads?: AdsOptionsDataTiktokAds;
  /** ChatGPT Ads' block: the objectives a campaign takes, the bid strategies of an ad group, the platforms a campaign can be limited to and the fields of `ad.chatgpt_ads`. */
  chatgpt_ads?: AdsOptionsDataChatgptAds;
  /** LinkedIn Ads' block: the objectives an ad set takes, the ad formats, optimization goals and cost types of each, the political intents and the fields of `adset.linkedin_ads` and `ad.linkedin_ads`. */
  linkedin_ads?: AdsOptionsDataLinkedinAds;
  /** Pinterest Ads' block: the objectives a campaign takes, the bid strategies (and which each objective takes), the formats each objective promotes, the placement groups, the age edges and genders of `targeting` and the fields of `ad.pinterest_ads`. */
  pinterest_ads?: AdsOptionsDataPinterestAds;
}

/** ChatGPT Ads' block: the objectives a campaign takes, the bid strategies of an ad group, the platforms a campaign can be limited to and the fields of `ad.chatgpt_ads`. */
export interface AdsOptionsDataChatgptAds {
  objectives?: string[];
  bid_strategies?: string[];
  platforms?: string[];
  ad?: AdsOptionsDataChatgptAdsAd;
}

export interface AdsOptionsDataChatgptAdsAd {
  /** The keys `ad.chatgpt_ads` takes. */
  fields?: string[];
}

/** Google Ads' block: the campaign types an ad goes into and the fields of its `ad.google_adwords`. */
export interface AdsOptionsDataGoogleAdwords {
  campaign_types?: Array<"demand_gen" | "performance_max">;
  ad?: AdsOptionsDataGoogleAdwordsAd;
}

export interface AdsOptionsDataGoogleAdwordsAd {
  /** The keys `ad.google_adwords` takes. */
  fields?: string[];
  /** Where an image goes, in `ad.google_adwords.images[].field`. */
  image_fields?: Array<"marketing" | "square" | "portrait" | "logo" | "landscape_logo">;
}

/** LinkedIn Ads' block: the objectives an ad set takes, the ad formats, optimization goals and cost types of each, the political intents and the fields of `adset.linkedin_ads` and `ad.linkedin_ads`. */
export interface AdsOptionsDataLinkedinAds {
  objectives?: string[];
  /** The ad formats each objective takes, its default first. */
  ad_formats?: Record<string, string[]>;
  /** The goals each objective takes, its default first. */
  optimization_goals?: Record<string, string[]>;
  /** By objective and goal, the cost types LinkedIn charges it with, the default first. */
  cost_types?: Record<string, Record<string, string[]>>;
  political_intents?: string[];
  adset?: AdsOptionsDataLinkedinAdsAdset;
  ad?: AdsOptionsDataLinkedinAdsAd;
}

export interface AdsOptionsDataLinkedinAdsAd {
  /** The keys `ad.linkedin_ads` takes. */
  fields?: string[];
}

export interface AdsOptionsDataLinkedinAdsAdset {
  /** The keys `adset.linkedin_ads` takes. */
  fields?: string[];
}

/** Pinterest Ads' block: the objectives a campaign takes, the bid strategies (and which each objective takes), the formats each objective promotes, the placement groups, the age edges and genders of `targeting` and the fields of `ad.pinterest_ads`. */
export interface AdsOptionsDataPinterestAds {
  objectives?: string[];
  bid_strategies?: string[];
  /** The bid strategies each objective takes: `video_views` bids automatically only. */
  bid_strategies_by_objective?: Record<string, string[]>;
  /** The `ad.format` each objective promotes: `video_views` takes video only. */
  formats_by_objective?: Record<string, string[]>;
  placement_groups?: string[];
  age_min?: number;
  age_max?: number;
  genders?: string[];
  ad?: AdsOptionsDataPinterestAdsAd;
}

export interface AdsOptionsDataPinterestAdsAd {
  /** The keys `ad.pinterest_ads` takes. */
  fields?: string[];
}

/** TikTok Ads' block: the objectives a campaign takes, the optimization goals of each, the bid strategies, the age edges and genders of `targeting`, the identity types and the fields of `ad.tiktok_ads`. */
export interface AdsOptionsDataTiktokAds {
  objectives?: string[];
  /** The goals each objective takes, its default first. */
  optimization_goals?: Record<string, string[]>;
  bid_strategies?: string[];
  age_min?: number[];
  age_max?: number[];
  genders?: string[];
  identity_types?: string[];
  ad?: AdsOptionsDataTiktokAdsAd;
}

export interface AdsOptionsDataTiktokAdsAd {
  /** The keys `ad.tiktok_ads` takes. */
  fields?: string[];
}

/** A LinkedIn organization (company page) an ad can be published as. */
export interface AdsOrganization {
  /** What `adset.linkedin_ads.organization_id` names it by. */
  id?: string;
  urn?: string | null;
  name?: string | null;
  logo_url?: string | null;
}

export interface AdsPageLinks {
  first?: string | null;
  last?: string | null;
  prev?: string | null;
  next?: string | null;
}

/** The standard pagination of Connect resources. With `source=external`, the integration paginates by cursor and doesn't report the total: `total` and `last_page` don't come, and `links.next` is `null` on the last page. */
export interface AdsPageMeta {
  current_page: number;
  from?: number | null;
  last_page?: number;
  links?: AdsPageMetaLinksItem[];
  path: string;
  per_page: number;
  to?: number | null;
  total?: number;
}

export interface AdsPageMetaLinksItem {
  url?: string | null;
  label?: string;
  active?: boolean;
}

/** The ad on a Pinterest Ads connection: a standard image or video Pin of the account, promoted. The text of the ad is the Pin's own title and description, so there is no `body`. The Pin is one of the account (`pin_id`, from the library or an image delivered by `POST /ads/pinterest_ads/media`) or a video delivered there (`video_id`), which the ad turns into an ad-only video Pin with the cover named here, before creating the ad. */
export interface AdsPinterestAdInput {
  /** The Pin's media: `image` or `video`. */
  format: "image" | "video";
  /** Destination of the ad. */
  link_url: string;
  call_to_action?: "learn_more" | "shop_now" | "sign_up" | "subscribe" | "download" | "book_now" | "contact_us" | "get_quote" | "apply_now" | "order_now" | "buy_now" | "get_offer" | "visit_site" | "request_demo" | "register_now" | "watch_now" | "read_more";
  /** One of `pin_id` or `video_id`. With `video_id`, one cover: `cover_image_url` or `cover_frame_time`; `title` and `description` go on the new Pin and are refused with `pin_id`. */
  pinterest_ads: AdsPinterestAdInputPinterestAds;
}

/** One of `pin_id` or `video_id`. With `video_id`, one cover: `cover_image_url` or `cover_frame_time`; `title` and `description` go on the new Pin and are refused with `pin_id`. */
export interface AdsPinterestAdInputPinterestAds {
  /** An image or video Pin of the account's owner, from `POST /ads/pinterest_ads/media` (image) or `GET /ads/pinterest_ads/library`. */
  pin_id?: string;
  /** `format: video` only: a video from `POST /ads/pinterest_ads/media`, once `GET /ads/pinterest_ads/videos/{id}` says `ready`. Only a video this account delivered: any other id answers `404 ads_object_not_found`, on the create and on the validation. */
  video_id?: string;
  /** The cover of the new video Pin: a public JPEG or PNG address. */
  cover_image_url?: string;
  /** The cover of the new video Pin: the frame at these seconds into the video (past the end, the last frame). */
  cover_frame_time?: number;
  /** The new video Pin's title, shown with the ad. */
  title?: string;
  /** The new video Pin's description. */
  description?: string;
}

/** Pinterest Ads ad groups only: the audience, the placement and the bid. The place is `targeting.countries` or `pinterest_ads.regions`, at least one. The budget and the schedule are the campaign's. Values in `GET /ads/options`. */
export interface AdsPinterestAdsetInput {
  /** Regions by Pinterest code (`US-CA`), from `GET /ads/targeting/search?type=geo`. Summed with `targeting.countries`. */
  regions?: string[];
  /** Languages by two-letter code, from `GET /ads/targeting/search?type=language`. */
  locales?: string[];
  /** Interests, from `GET /ads/targeting/search?type=interest`. */
  interest_ids?: string[];
  /** Audiences of the account to reach, from `GET /ads/audiences`. One that is not the account's answers `404 ads_object_not_found`. */
  audience_ids?: string[];
  /** Audiences to leave out, from `GET /ads/audiences`. */
  excluded_audience_ids?: string[];
  /** `automatic` (default) or `max_bid`, which needs `bid_amount`. `video_views` campaigns take `automatic` only, and no `bid_amount`: anything else answers `422`. */
  bid_strategy?: "automatic" | "max_bid";
  /** The maximum bid in the account's currency: for a click on `traffic`, for a thousand impressions on `reach`. */
  bid_amount?: number;
  placement_group?: "all" | "search" | "browse" | "other";
}

/** A new Pinterest Ads campaign. It always carries the budget and the schedule its ad groups share (CBO), so the ad groups take none: an ad group that brings a `budget` or `schedule` answers `409 budget_level_mismatch`. The budget is `budget` on the level above; a lifetime budget needs `schedule.end`. */
export interface AdsPinterestCampaignInput {
  /** `traffic` (clicks to a site): Pinterest's CONSIDERATION objective. `reach` (impressions): AWARENESS. `video_views` (completed views of a video): VIDEO_COMPLETION, which Pinterest offers in place of VIDEO_VIEW, retired on 2025-05-27; it promotes video Pins only and bids automatically only. All three share the budget among the ad groups (CBO). It does not change afterwards. */
  objective: "traffic" | "reach" | "video_views";
  /** When the campaign runs. Without `start`, now; without `end`, no end (not allowed with a lifetime budget). */
  schedule?: AdsPinterestCampaignInputSchedule;
}

/** When the campaign runs. Without `start`, now; without `end`, no end (not allowed with a lifetime budget). */
export interface AdsPinterestCampaignInputSchedule {
  start?: string | null;
  end?: string | null;
}

/** The ad on a TikTok Ads connection: one video with its cover image, running as one of the account's identities. TikTok has no image ads on its own placement. */
export interface AdsTikTokAdInput {
  format: "video";
  /** The ad text. */
  body: string;
  /** Landing page. */
  link_url: string;
  call_to_action: "learn_more" | "shop_now" | "sign_up" | "subscribe" | "download" | "book_now" | "contact_us" | "get_quote" | "apply_now" | "order_now" | "call_now" | "watch_more" | "send_message";
  tiktok_ads: AdsTikTokAdInputTiktokAds;
}

export interface AdsTikTokAdInputTiktokAds {
  /** From `GET /ads/tiktok_ads/identities`. */
  identity_id: string;
  /** The `type` the identity is listed with. */
  identity_type: "tt_user" | "bc_auth_tt" | "customized_user";
  /** From `POST /ads/tiktok_ads/media`, once `GET /ads/tiktok_ads/videos/{id}` says `ready`. */
  video_id: string;
  /** `image_id` of an image from `POST /ads/tiktok_ads/media`, in the aspect ratio of the video. */
  cover_image_id: string;
}

/** TikTok Ads ad groups only: places, audiences, optimization and bid. Values in `GET /ads/options`. */
export interface AdsTikTokAdsetInput {
  /** States, provinces or countries by TikTok location id, from `GET /ads/targeting/search?type=geo`. Summed with `targeting.countries`; at least one of the two is required. TikTok refuses a place inside another one sent too, like a state and its country. */
  location_ids?: string[];
  /** Custom audiences to reach, from `GET /ads/audiences`. */
  audience_ids?: string[];
  /** Custom audiences to leave out, from `GET /ads/audiences`. */
  excluded_audience_ids?: string[];
  /** Per objective: `click` (default) or `landing_page_view` on Traffic; `reach` on Reach; `engaged_view` (6-second focused view, default) or `engaged_view_15s` on Video views. */
  optimization_goal?: "click" | "landing_page_view" | "reach" | "engaged_view" | "engaged_view_15s";
  /** `lowest_cost` spends the budget for the most results; `cost_cap` keeps the cost per result around `bid_amount`. Every ad group of a campaign with a budget (CBO) bids the way its first one does. */
  bid_strategy?: "lowest_cost" | "cost_cap";
  /** Required with `cost_cap`, in the account's currency: per click, per thousand impressions, per view or per landing page view, following the goal. */
  bid_amount?: number;
  /** Reach only: how many times one person sees the ad in `days`. Without it, 3 times every 7 days. */
  frequency?: AdsTikTokAdsetInputFrequency;
}

/** Reach only: how many times one person sees the ad in `days`. Without it, 3 times every 7 days. */
export interface AdsTikTokAdsetInputFrequency {
  /** At most 3 a day. */
  impressions: number;
  days: number;
}

/** A new TikTok Ads campaign. With `budget` (daily or lifetime), TikTok shares it among the ad groups (CBO) and they take none; without it, each ad group carries its own. */
export interface AdsTikTokCampaignInput {
  /** `traffic` (clicks to a site), `reach` (people reached) or `video_views` (focused views). It does not change afterwards. */
  objective: "traffic" | "reach" | "video_views";
}

export interface AdsTreeRequest {
  /** The ad's name, and that of the created levels that don't have one. */
  name: string;
  /** The tree's final state. Everything is created paused and activated in the last step. */
  status?: "active" | "paused";
  /** `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget`. On LinkedIn Ads a new campaign (group) takes a `name` of up to 200 characters, which is required. */
  campaign?: AdsTreeRequestCampaignVariant1 | AdsTreeRequestCampaignVariant2;
  /** `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the ad, `{"name": …}` (or `{}`) creates one first. On TikTok Ads a new ad group takes a `budget` unless… */
  adset: AdsTreeRequestAdsetVariant1 | AdsTreeRequestAdsetVariant2;
  /** `AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads, `AdsChatgptAdInput` on ChatGPT Ads, `AdsLinkedInAdInput` on LinkedIn Ads, `AdsPinterestAdInput` on Pinterest Ads. */
  ad: AdsAdInput | AdsGoogleAdInput | AdsTikTokAdInput | AdsChatgptAdInput | AdsLinkedInAdInput | AdsPinterestAdInput;
}

export interface AdsTreeRequestAdsetVariant1 {
  id: string;
}

export interface AdsTreeRequestAdsetVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  schedule?: AdsTreeRequestAdsetVariant2Schedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
  targeting?: AdsTreeRequestAdsetVariant2Targeting;
  facebook_ads?: AdsTreeRequestAdsetVariant2FacebookAds;
  tiktok_ads?: AdsTikTokAdsetInput;
  chatgpt_ads?: AdsChatgptAdsetInput;
  linkedin_ads?: AdsLinkedInAdsetInput;
  pinterest_ads?: AdsPinterestAdsetInput;
}

export interface AdsTreeRequestAdsetVariant2FacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: AdsTreeRequestAdsetVariant2FacebookAdsPlacements;
  targeting?: AdsTreeRequestAdsetVariant2FacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface AdsTreeRequestAdsetVariant2FacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface AdsTreeRequestAdsetVariant2FacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface AdsTreeRequestAdsetVariant2Schedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
export interface AdsTreeRequestAdsetVariant2Targeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface AdsTreeRequestCampaignVariant1 {
  id: string;
}

export interface AdsTreeRequestCampaignVariant2 {
  /** On LinkedIn Ads, the name of a campaign group goes up to 200 characters. */
  name?: string;
  budget?: AdsBudgetInput | null;
  facebook_ads?: AdsTreeRequestCampaignVariant2FacebookAds;
  google_adwords?: AdsGoogleCampaignInput;
  tiktok_ads?: AdsTikTokCampaignInput;
  chatgpt_ads?: AdsChatgptCampaignInput;
  pinterest_ads?: AdsPinterestCampaignInput;
}

export interface AdsTreeRequestCampaignVariant2FacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

export interface AdsValidation {
  data: AdsValidationData;
}

export interface AdsValidationData {
  results?: AdsValidationDataResultsItem[];
  /** `false` on TikTok Ads and LinkedIn Ads and Pinterest Ads, which have no dry run: each level is checked against the account without writing anything. Absent where the integration ran its own dry run. */
  integration_dry_run?: boolean;
}

export interface AdsValidationDataResultsItem {
  level?: "campaign" | "adset" | "ad";
  /** `skipped`: the level depends on a parent that doesn't exist at the integration yet, and is only validated on the real creation. */
  status?: "validated" | "skipped";
}

/** What a toolkit connection lets a tool execution do. A tool is allowed when its `access` is in `access`, or its slug is in `tools`, or `recommended` is `true` and the tool is one of the toolkit's `recommended`. The three keys are optional, but at least one has to allow something: `{ "recommended": false }` alone is refused. Connections made before `allowed_tools` existed allow every tool, with the five values in `access`; to restrict one of them, use `PATCH /customer-toolkits/{uuid}`. */
export interface AllowedTools {
  /** Allows every tool whose `access` is in the list. The five values together allow every tool of the toolkit. */
  access?: Array<"read" | "create" | "update" | "send" | "delete">;
  /** Slugs of tools of the connection's toolkit, each allowed whatever its `access`. A `deprecated` tool is accepted; a tool of another toolkit is refused with 422. */
  tools?: string[];
  /** `true` allows the tools the toolkit marks as `recommended`: the reading of its main resources and the action that is the reason to use the app, which can be a sending one (`gmail_send_message` is recommended). The set follows the toolkit's spec and can change when the spec is updated; to fix it, list the tools in `tools`. */
  recommended?: boolean;
}

/** A custom audience of the account. The `id` goes in `targeting.custom_audiences`. */
export interface Audience {
  id?: string;
  name?: string | null;
  subtype?: string | null;
  approximate_size?: AudienceApproximateSize;
}

export interface AudienceApproximateSize {
  lower?: number | null;
  upper?: number | null;
}

export interface BoostAdsPostParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** The ad's name, and that of the created levels that don't have one. */
  name: string;
  /** The tree's final state. Everything is created paused and activated in the last step. */
  status?: "active" | "paused";
  /** `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. */
  campaign?: BoostAdsPostParamsCampaignVariant1 | BoostAdsPostParamsCampaignVariant2;
  /** `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. */
  adset: BoostAdsPostParamsAdsetVariant1 | BoostAdsPostParamsAdsetVariant2;
  ad: AdsBoostAdInput;
}

export interface BoostAdsPostParamsAdsetVariant1 {
  id: string;
}

export interface BoostAdsPostParamsAdsetVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  schedule?: BoostAdsPostParamsAdsetVariant2Schedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
  targeting?: BoostAdsPostParamsAdsetVariant2Targeting;
  facebook_ads?: BoostAdsPostParamsAdsetVariant2FacebookAds;
}

export interface BoostAdsPostParamsAdsetVariant2FacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements;
  targeting?: BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface BoostAdsPostParamsAdsetVariant2FacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface BoostAdsPostParamsAdsetVariant2FacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface BoostAdsPostParamsAdsetVariant2Schedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
export interface BoostAdsPostParamsAdsetVariant2Targeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface BoostAdsPostParamsCampaignVariant1 {
  id: string;
}

export interface BoostAdsPostParamsCampaignVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  facebook_ads?: BoostAdsPostParamsCampaignVariant2FacebookAds;
}

export interface BoostAdsPostParamsCampaignVariant2FacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

export interface BoostAdsPostResponse {
  data: AdsAd;
}

export interface CompleteMediaUploadResponse {
  media: MediaMedia;
}

export interface ConnectIntegrationSessionAccountsParams {
  /** The `source_id` of each chosen account, as listed by `GET` on this path. Up to 20 per call. */
  source_ids: string[];
}

export interface ConnectIntegrationSessionAccountsResponse {
  data: CustomerIntegration[];
}

/** A conversion action of the Google Ads account, enabled. Bidding optimizes for the ones with `primary_for_goal`. */
export interface ConversionAction {
  id?: string;
  name?: string | null;
  /** Google's category, lowercase: `purchase`, `lead`, `page_view`… */
  category?: string | null;
  /** Where it is measured, lowercase: `webpage`, `upload_clicks`, `google_analytics_4_custom`… */
  type?: string | null;
  primary_for_goal?: boolean | null;
}

export interface CreateAdsAdsetParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** The campaign, by its `id` or by the Connect `uuid`. */
  campaign_id: string;
  name: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  schedule?: CreateAdsAdsetParamsSchedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
  targeting?: CreateAdsAdsetParamsTargeting;
  facebook_ads?: CreateAdsAdsetParamsFacebookAds;
  tiktok_ads?: AdsTikTokAdsetInput;
  chatgpt_ads?: AdsChatgptAdsetInput;
  linkedin_ads?: AdsLinkedInAdsetInput;
  pinterest_ads?: AdsPinterestAdsetInput;
}

export interface CreateAdsAdsetParamsFacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: CreateAdsAdsetParamsFacebookAdsPlacements;
  targeting?: CreateAdsAdsetParamsFacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface CreateAdsAdsetParamsFacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface CreateAdsAdsetParamsFacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface CreateAdsAdsetParamsSchedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
export interface CreateAdsAdsetParamsTargeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface CreateAdsAdsetResponse {
  data: AdsAdset;
}

export interface CreateAdsCampaignParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  name: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  facebook_ads?: CreateAdsCampaignParamsFacebookAds;
  google_adwords?: AdsGoogleCampaignInput;
  tiktok_ads?: AdsTikTokCampaignInput;
  chatgpt_ads?: AdsChatgptCampaignInput;
  pinterest_ads?: AdsPinterestCampaignInput;
}

export interface CreateAdsCampaignParamsFacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

export interface CreateAdsCampaignResponse {
  data: AdsCampaign;
}

export interface CreateAdsCustomConversionParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  name: string;
  /** Required: the integration refuses the creation without the pixel behind the rule. */
  pixel_id: string;
  /** Exactly one of the two keys. */
  rule: unknown;
  /** The conversion category, from `custom_event_types` in `GET /ads/options`. The integration accepts a closed set, so a value outside it is refused with `422` and the list, instead of refused by the integration with no explanation. Omitted, the integration receives `OTHER`. */
  event_type?: "add_payment_info" | "add_to_cart" | "add_to_wishlist" | "complete_registration" | "contact" | "content_view" | "customize_product" | "donate" | "find_location" | "initiated_checkout" | "lead" | "other" | "purchase" | "schedule" | "search" | "start_trial" | "submit_application" | "subscribe";
}

export interface CreateAdsCustomConversionResponse {
  data: CustomConversion;
}

export interface CreateAdsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** The ad's name, and that of the created levels that don't have one. */
  name: string;
  /** The tree's final state. Everything is created paused and activated in the last step. */
  status?: "active" | "paused";
  /** `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget`. On LinkedIn Ads a new campaign (group) takes a `name` of up to 200 characters, which is required. */
  campaign?: CreateAdsParamsCampaignVariant1 | CreateAdsParamsCampaignVariant2;
  /** `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the ad, `{"name": …}` (or `{}`) creates one first. On TikTok Ads a new ad group takes a `budget` unless… */
  adset: CreateAdsParamsAdsetVariant1 | CreateAdsParamsAdsetVariant2;
  /** `AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads, `AdsChatgptAdInput` on ChatGPT Ads, `AdsLinkedInAdInput` on LinkedIn Ads, `AdsPinterestAdInput` on Pinterest Ads. */
  ad: AdsAdInput | AdsGoogleAdInput | AdsTikTokAdInput | AdsChatgptAdInput | AdsLinkedInAdInput | AdsPinterestAdInput;
}

export interface CreateAdsParamsAdsetVariant1 {
  id: string;
}

export interface CreateAdsParamsAdsetVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  schedule?: CreateAdsParamsAdsetVariant2Schedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
  targeting?: CreateAdsParamsAdsetVariant2Targeting;
  facebook_ads?: CreateAdsParamsAdsetVariant2FacebookAds;
  tiktok_ads?: AdsTikTokAdsetInput;
  chatgpt_ads?: AdsChatgptAdsetInput;
  linkedin_ads?: AdsLinkedInAdsetInput;
  pinterest_ads?: AdsPinterestAdsetInput;
}

export interface CreateAdsParamsAdsetVariant2FacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: CreateAdsParamsAdsetVariant2FacebookAdsPlacements;
  targeting?: CreateAdsParamsAdsetVariant2FacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface CreateAdsParamsAdsetVariant2FacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface CreateAdsParamsAdsetVariant2FacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface CreateAdsParamsAdsetVariant2Schedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
export interface CreateAdsParamsAdsetVariant2Targeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface CreateAdsParamsCampaignVariant1 {
  id: string;
}

export interface CreateAdsParamsCampaignVariant2 {
  /** On LinkedIn Ads, the name of a campaign group goes up to 200 characters. */
  name?: string;
  budget?: AdsBudgetInput | null;
  facebook_ads?: CreateAdsParamsCampaignVariant2FacebookAds;
  google_adwords?: AdsGoogleCampaignInput;
  tiktok_ads?: AdsTikTokCampaignInput;
  chatgpt_ads?: AdsChatgptCampaignInput;
  pinterest_ads?: AdsPinterestCampaignInput;
}

export interface CreateAdsParamsCampaignVariant2FacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

export interface CreateAdsResponse {
  data: AdsAd | AdsAdset;
}

export interface CreateCustomerParams {
  /** Customer name. Doesn't need to be unique. */
  name: string;
}

export interface CreateCustomerResponse {
  customer: CustomerCreated;
}

export interface CreateCustomerToolkitParams {
  /** An enabled toolkit with an `api_key` or `basic` mode. */
  toolkit_slug: string;
  /** The end customer's API key. Only in `api_key` mode. */
  key?: string;
  /** The first part of the credential (an email, in Jira). Only in `basic` mode. */
  username?: string;
  /** The second part of the credential (the API token, in Jira). Only in `basic` mode. */
  password?: string;
  /** Each host variable's value, by name. A single subdomain label: `^[a-z0-9][a-z0-9-]{0,62}$`. */
  base_url_params?: Record<string, string>;
  /** The name of the connection, for a toolkit whose app does not identify the account: the connection's `source_id` is then `fp_` and a fingerprint of the credential. Without it, the connection takes the toolkit's name followed by `····` and the last 4 characters of the key, or of the password in `basic`, when it has 16 characters or more (`OpenAI ····a1b2`), and only the toolkit's name below that. A… */
  source_name?: string | null;
  allowed_tools?: AllowedTools;
}

export interface CreateCustomerToolkitResponse {
  customer_toolkit: CustomerToolkit;
}

export interface CreateIntegrationSessionParams {
  /** Where to send the customer at the end of authorization. Only `http` and `https`. */
  redirect_url?: string;
  /** Language of the authorization screen. */
  locale?: "pt_BR" | "en" | "es" | "fr";
  /** Minutes the session link stays valid, up to 1440 (24 hours). A session also stops opening once the account loses API access. */
  expires_in_minutes?: number;
  /** Closes the tab when finished, instead of redirecting. */
  close_on_finish?: boolean;
  enable_multi_account_selection?: boolean;
  /** Only `http` and `https`. */
  limit_reached_url?: string;
  /** Restrictions applied during authorization. An unsupported name isn't refused here: it fails later, inside the screen. */
  limits?: ResourceLimit[];
  /** Opens the session on a toolkit (`slug` from `GET /toolkits`) instead of the platform catalog: the screen is the toolkit's credential form, or the app's consent when it connects via OAuth. Doesn't accept `source_slug` alongside. A toolkit with `oauth2` mode only connects through consent with your app registered for it in `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` ro… */
  toolkit_slug?: string;
  allowed_tools?: AllowedTools;
  /** Opens the session directly on a platform. Only takes effect together with `source_ids` or with `skip_session_screen`. */
  source_slug?: string;
  /** Takes the customer from `session_link` straight to the consent of the `source_slug` platform, with no Connect screen. Requires `source_slug`, and doesn't accept `toolkit_slug` or `source_ids`. Only platforms whose whole connection is one OAuth that returns accounts accept it: the others answer 422 `skip_session_screen_not_supported`. The accounts are then listed and connected by your backend thro… */
  skip_session_screen?: boolean;
  /** Already known accounts, to reuse authorization across customers of the same merchant. */
  source_ids?: CreateIntegrationSessionParamsSourceIdsItem[];
}

export interface CreateIntegrationSessionParamsSourceIdsItem {
  customer_uuid: string;
  source_id: string;
}

export interface CreateIntegrationSessionResponse {
  integration_session: IntegrationSession;
}

export interface CreateMediaParams {
  /** Up to 8 MB. The type is read from the content. */
  file: Uploadable;
}

export interface CreateMediaResponse {
  media: MediaMedia;
}

export type CreateMerchantCredentialParams = CreateMerchantCredentialParamsBodyVariant1 | MerchantLlmCredentialInput;

export interface CreateMerchantCredentialParamsBodyVariant1 {
  /** Your app's client id (for Meta, the App ID; for `instagram`, the Instagram app's). */
  client_id: string;
  /** Your app's client secret (for Meta, the App Secret; for `instagram`, the Instagram app's). Stored encrypted and never returned. */
  client_secret: string;
  /** Only if you prefer to receive the callback on your domain and redirect from there to the `callback_url`, with the query intact. Must be `https` and registered in your app. If blank, the provider redirects straight to the `callback_url`. */
  redirect_url?: string | null;
  /** Replaces the entire list of permissions requested at consent, including publishing ones. If blank, the default list applies. */
  scopes?: string[] | null;
}

export interface CreateMerchantCredentialResponse {
  credential?: MerchantCredential | MerchantLlmCredential;
}

export interface CreatePinterestBoardParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** Required without `customer_integration`. */
  source_name?: string;
  name: string;
  description?: string | null;
  privacy?: "PUBLIC" | "PROTECTED" | "SECRET" | null;
}

export interface CreatePinterestBoardResponse {
  board: PostsPinterestBoard;
}

export interface CreatePinterestBoardSectionParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** Required without `customer_integration`. */
  source_name?: string;
  name: string;
}

export interface CreatePinterestBoardSectionResponse {
  section: CreatePinterestBoardSectionResponseSection;
}

export interface CreatePinterestBoardSectionResponseSection {
  id: string;
  name: string;
}

export interface CreatePostParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  integration_slug?: "instagram" | "instagram_business" | "facebook" | "threads" | "linkedin" | "linkedin_personal" | "pinterest" | "youtube" | "tiktok" | "tiktok_business" | "google_my_business";
  source_name?: string;
  /** Disambiguates the account when it's connected and active under more than one login of the network (e.g. `instagram` and `instagram_business`). Without it, that case is refused with `integration_ambiguous`. */
  source_id?: string | null;
  /** The post's id in your system. */
  external_reference: string;
  format: "feed" | "reels" | "story" | "shorts" | "photo";
  /** Per-network limit above. Stories carry no caption. */
  caption?: string | null;
  /** Required, except for text feed posts on Facebook, Threads, LinkedIn and Google Business Profile. */
  media?: CreatePostParamsMediaItem[];
  /** Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`. */
  instagram?: CreatePostParamsInstagram;
  /** Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video). */
  facebook?: CreatePostParamsFacebook;
  /** Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment`… */
  threads?: CreatePostParamsThreads;
  /** LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the… */
  linkedin?: CreatePostParamsLinkedin;
  /** Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`. */
  pinterest?: CreatePostParamsPinterest;
  /** YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks. */
  youtube?: CreatePostParamsYoutube;
  /** TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent. */
  tiktok?: CreatePostParamsTiktok;
  /** Google Business Profile options. The fields depend on `topic_type`. */
  google_my_business?: CreatePostParamsGoogleMyBusiness;
}

/** Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video). */
export interface CreatePostParamsFacebook {
  link?: string;
  title?: string;
  cover_url?: string;
  /** Shows the AI info label on the reel, or on the videos of a story. Reels and story only. */
  is_ai_generated?: boolean;
  /** Button of a link post. It opens `link`, which is required. Feed only. */
  call_to_action?: "LEARN_MORE" | "SIGN_UP" | "DOWNLOAD" | "BOOK_TRAVEL" | "WATCH_MORE";
  /** Carousel of links, in order. It does not go with media, `link` or `call_to_action`. Feed only. */
  link_cards?: CreatePostParamsFacebookLinkCardsItem[];
  /** Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only. */
  targeting?: CreatePostParamsFacebookTargeting;
}

export interface CreatePostParamsFacebookLinkCardsItem {
  link: string;
  /** Public https URL of the card image. Square, from 458 x 458 pixels, looks best. */
  image_url: string;
  /** The network usually cuts it after 35 characters. */
  title?: string;
}

/** Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only. */
export interface CreatePostParamsFacebookTargeting {
  /** ISO 3166-1 alpha-2 codes, such as BR. */
  countries?: string[];
  age_min?: number;
}

/** Google Business Profile options. The fields depend on `topic_type`. */
export interface CreatePostParamsGoogleMyBusiness {
  /** `STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused. */
  topic_type?: "STANDARD" | "EVENT" | "OFFER";
  /** BCP 47 tag of the text, such as `pt-BR`. */
  language_code?: string;
  /** `EVENT` and `OFFER` only, and required there. */
  title?: string;
  /** `EVENT` and `OFFER` only, and required there. `Y-m-d`. */
  start_date?: string;
  /** `EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day. */
  start_time?: string;
  /** `EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start. */
  end_date?: string;
  /** `EVENT` and `OFFER` only. `H:i`, with `start_time`. */
  end_time?: string;
  /** `OFFER` only. */
  coupon_code?: string;
  /** `OFFER` only. Where the offer is redeemed. */
  redeem_online_url?: string;
  /** `OFFER` only. */
  terms_conditions?: string;
  /** `STANDARD` and `EVENT` only. The button, with `cta_url`; `CALL` dials the phone of the profile and takes no `cta_url`. */
  cta_type?: "BOOK" | "ORDER" | "SHOP" | "LEARN_MORE" | "SIGN_UP" | "CALL";
  /** `STANDARD` and `EVENT` only. Where the button leads, with every `cta_type` but `CALL`. */
  cta_url?: string;
}

/** Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`. */
export interface CreatePostParamsInstagram {
  collaborators?: string[];
  location_id?: string;
  share_to_feed?: boolean;
  cover_url?: string;
  /** Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound. */
  audio_id?: string;
  audio_volume?: number;
  video_volume?: number;
  trial_graduation_strategy?: "MANUAL" | "SS_PERFORMANCE";
  first_comment?: string;
  comments_disabled?: boolean;
  /** Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item. */
  is_ai_generated?: boolean;
}

/** LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the ones the post has. */
export interface CreatePostParamsLinkedin {
  title?: string;
  /** The cover of the video. If LinkedIn does not take it, the video goes out with the frame LinkedIn picks. */
  cover_url?: string;
  poll?: CreatePostParamsLinkedinPoll;
  /** Published by the account right after the post. A failure does not fail the post. */
  first_comment?: string;
  /** Closes the comments right after the post is published. A failure does not fail the post. */
  comments_disabled?: boolean;
}

export interface CreatePostParamsLinkedinPoll {
  question: string;
  options: string[];
  duration: "ONE_DAY" | "THREE_DAYS" | "SEVEN_DAYS" | "FOURTEEN_DAYS";
}

export interface CreatePostParamsMediaItem {
  type: "image" | "video" | "document";
  /** `https://`, public, downloadable by the network. */
  url: string;
  alt_text?: string | null;
  /** Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags. */
  user_tags?: CreatePostParamsMediaItemUserTagsItem[] | null;
}

export interface CreatePostParamsMediaItemUserTagsItem {
  /** Without `@`. Letters, numbers, periods, and underscores. */
  username: string;
  x?: number;
  y?: number;
}

/** Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`. */
export interface CreatePostParamsPinterest {
  board_id?: string;
  board_section_id?: string;
  title?: string;
  link?: string;
  cover_url?: string;
  /** Declares to Pinterest that the content was generated or modified with AI. */
  is_ai_generated?: boolean;
}

/** Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment` and `text_attachment` go on a text post only, and not together. */
export interface CreatePostParamsThreads {
  reply_control?: "everyone" | "accounts_you_follow" | "mentioned_only" | "parent_post_author_only" | "followers_only";
  link_attachment?: string;
  /** No periods and no `&`. */
  topic_tag?: string;
  first_comment?: string;
  /** Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`. */
  is_ghost_post?: boolean;
  /** Shows the AI-generated label on the post. Not on a ghost post. */
  is_made_with_ai?: boolean;
  /** Replies wait for the account's approval before they show. Not on a ghost post. */
  enable_reply_approvals?: boolean;
  /** Hides the image, video or every carousel item behind a spoiler. Needs media. */
  is_spoiler_media?: boolean;
  /** Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post. */
  allowlisted_country_codes?: string[];
  /** Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap. */
  text_entities?: CreatePostParamsThreadsTextEntitiesItem[];
  /** A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post. */
  poll_attachment?: CreatePostParamsThreadsPollAttachment;
  /** Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`. */
  text_attachment?: CreatePostParamsThreadsTextAttachment;
}

/** A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post. */
export interface CreatePostParamsThreadsPollAttachment {
  option_a: string;
  option_b: string;
  option_c?: string;
  option_d?: string;
}

/** Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`. */
export interface CreatePostParamsThreadsTextAttachment {
  plaintext: string;
  link_attachment_url?: string;
}

export interface CreatePostParamsThreadsTextEntitiesItem {
  entity_type?: "SPOILER";
  offset: number;
  length: number;
}

/** TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent. */
export interface CreatePostParamsTiktok {
  /** Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`. */
  privacy_level?: "PUBLIC_TO_EVERYONE" | "MUTUAL_FOLLOW_FRIENDS" | "FOLLOWER_OF_CREATOR" | "SELF_ONLY";
  disable_comment?: boolean;
  /** Video only. */
  disable_duet?: boolean;
  /** Video only. */
  disable_stitch?: boolean;
  /** Branded content, for a third party. Cannot be `SELF_ONLY`. */
  brand_content?: boolean;
  /** Content of the account's own brand. */
  brand_organic?: boolean;
  /** AI-generated content: TikTok labels the post as such. Video and photo. */
  ai_generated?: boolean;
  /** `photo` only. */
  title?: string;
  /** Video only. The cover frame, in milliseconds. */
  cover_timestamp_ms?: number;
  /** Video on `tiktok_business` only. Cover image. */
  cover_url?: string;
  /** `photo` only. */
  auto_add_music?: boolean;
  /** `photo` only. Position of the cover image in `media`. */
  photo_cover_index?: number;
  /** Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`. */
  music_sound_id?: string;
  /** Video on `tiktok_business` only, with `music_sound_id`. */
  music_sound_volume?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. */
  original_sound_volume?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds. */
  music_sound_start?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`. */
  music_sound_end?: number;
}

/** YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks. */
export interface CreatePostParamsYoutube {
  /** No `<` and `>`. */
  title?: string;
  privacy_status?: "public" | "unlisted" | "private";
  category_id?: string;
  tags?: string[];
  made_for_kids?: boolean;
  notify_subscribers?: boolean;
  cover_url?: string;
  /** Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video. */
  contains_synthetic_media?: boolean;
  /** Without it, YouTube uses the standard license (`youtube`). */
  license?: "youtube" | "creativeCommon";
  /** Whether other sites may embed the video. YouTube defaults to true. */
  embeddable?: boolean;
  /** Whether anyone sees the extended statistics of the video. YouTube defaults to true. */
  public_stats_viewable?: boolean;
  /** Declares a paid promotion in the video. */
  has_paid_product_placement?: boolean;
  /** BCP-47 code of the language of `title` and `caption`, such as `pt-BR`. Required with `localizations`. */
  default_language?: string;
  /** `Y-m-d`. */
  recording_date?: string;
  /** Title and description in other languages, keyed by the BCP-47 code. The `default_language` is not one of them. */
  localizations?: Record<string, CreatePostParamsYoutubeLocalizationsValue>;
}

export interface CreatePostParamsYoutubeLocalizationsValue {
  /** No `<` and `>`. */
  title: string;
  /** Up to 5000 bytes, no `<` and `>`. */
  description?: string;
}

export interface CreatePostResponse {
  post: PostsPost;
}

export interface CreateSharedIntegrationSessionParams {
  /** Where your customer returns when done. */
  redirect_url: string;
  /** The integration slug, as in `GET /merchants/settings`. */
  source_slug: string;
  /** One pair per customer of yours. */
  source_ids: CreateSharedIntegrationSessionParamsSourceIdsItem[];
}

export interface CreateSharedIntegrationSessionParamsSourceIdsItem {
  customer_uuid: string;
  /** The source account id to link to that customer. */
  source_id: string;
}

export interface CreateSharedIntegrationSessionResponse {
  integration_session?: IntegrationSession;
}

export interface CreateWebhookEndpointParams {
  /** `https` address that will receive the events. We refuse `http`, internal or private-network addresses, and the same address twice in the same account. */
  url: string;
  /** Which events this address receives. */
  events: WebhookEventType[];
  /** A name so you can recognize the endpoint. */
  description?: string | null;
}

export interface CreateWebhookEndpointResponse {
  webhook_endpoint: WebhookEndpoint;
}

export interface CreateWebhookSubscriptionParams {
  /** `https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account. */
  url: string;
  /** Which events this address receives. */
  events: Array<"customer_integration.status_updated" | "customer_integration.deleted" | "oauth_started" | "oauth_saved" | "session_completed">;
  /** An inactive registration still exists and stops receiving. */
  is_active?: boolean;
}

export interface CreateWebhookSubscriptionResponse {
  webhook_subscription?: WebhookSubscription;
}

export interface CreativeLibraryItem {
  type: "image" | "video";
  /** Image hash, for `media[].hash`. */
  hash?: string;
  /** Video id, for `media[].id`. */
  id?: string;
  name?: string;
  url?: string;
  thumbnail_url?: string;
  width?: number;
  height?: number;
  length?: number;
  created_time?: string;
  /** Google Ads: the asset id, for `ad.google_adwords.images[].asset_id` or `video_asset_ids`. */
  asset_id?: string;
  /** TikTok Ads: the image id, for `ad.tiktok_ads.cover_image_id`. */
  image_id?: string;
  /** LinkedIn Ads: the image urn, for `ad.linkedin_ads.image_urn`. */
  image_urn?: string;
  /** LinkedIn Ads: the video urn, for `ad.linkedin_ads.video_urn`. */
  video_urn?: string;
  /** Google Ads: the YouTube video id. TikTok Ads: the video id, for `ad.tiktok_ads.video_id`. */
  video_id?: string;
  /** Pinterest Ads: the Pin id, for `ad.pinterest_ads.pin_id`. */
  pin_id?: string;
  /** Pinterest Ads: the Pin was made for ads and is on no board. */
  is_ad_only?: boolean;
}

/** A custom conversion. The `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`. */
export interface CustomConversion {
  id?: string;
  name?: string | null;
  /** Always lowercase, like every enum in this API. */
  event_type?: string | null;
  pixel_id?: string | null;
  is_unavailable?: boolean;
}

/** A custom conversion is defined by the **rule** that decides when it fires, and the rule is what you send. One of the two forms at a time. */
export interface CustomConversionCreateRequest {
  name: string;
  /** Required: the integration refuses the creation without the pixel behind the rule. */
  pixel_id: string;
  /** Exactly one of the two keys. */
  rule: unknown;
  /** The conversion category, from `custom_event_types` in `GET /ads/options`. The integration accepts a closed set, so a value outside it is refused with `422` and the list, instead of refused by the integration with no explanation. Omitted, the integration receives `OTHER`. */
  event_type?: "add_payment_info" | "add_to_cart" | "add_to_wishlist" | "complete_registration" | "contact" | "content_view" | "customize_product" | "donate" | "find_location" | "initiated_checkout" | "lead" | "other" | "purchase" | "schedule" | "search" | "start_trial" | "submit_application" | "subscribe";
}

export interface Customer {
  uuid: string;
  name: string;
  created_at: string;
  updated_at: string;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  trial_ends_at: string | null;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  is_paying: boolean;
  /** Merchant name, not an object. */
  merchant: string;
}

export interface CustomerCreated {
  uuid: string;
  name: string;
  created_at: string;
  updated_at: string;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  trial_ends_at: string | null;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  is_paying: boolean;
  /** Merchant name, not an object. */
  merchant: string;
  /** 64 hexadecimal characters. The value of this customer's `x-customer-token` header. **Returned only here, and unrecoverable.** */
  api_token: string;
}

export interface CustomerIntegration {
  uuid: string;
  /** Account identifier on the source platform. */
  source_id: string;
  /** Connected account name. */
  source_name: string;
  status: IntegrationStatus;
  created_at: string;
  updated_at: string;
  /** Present only on ad platforms that report currency. */
  currency?: string;
  email?: string | null;
  /** The account's profile picture, ready to use in an <img>. Filled for Facebook Pages and for Meta Ads accounts, which use the picture of the Page they advertise. It's null on other platforms and in the first moments after integrating, while the picture is fetched. */
  profile_picture_url?: string | null;
  integration: CustomerIntegrationIntegration;
}

export interface CustomerIntegrationIntegration {
  name: string;
  slug: string;
}

/** An app account linked through a toolkit. The stored credential never shows up. `allowed_tools` is what the connection lets a tool execution do, always present, and `PATCH /customer-toolkits/{uuid}` changes it. */
export interface CustomerToolkit {
  uuid: string;
  toolkit: CustomerToolkitToolkit;
  /** The account's identifier in the app, prefixed by the host variable's value when there is one (`acme:5b10ac8d`). When the app does not identify the account, `fp_` and a fingerprint of the credential: another key is another connection. */
  source_id: string;
  /** The account name, as the app identified it. When the app does not identify the account, the `source_name` typed in the session or sent to `POST /customer-toolkits`, or else the toolkit's name followed by `····` and the last 4 characters of the key or password when it has 16 characters or more. */
  source_name: string;
  /** `expired`: the merchant credential that authorized it was changed or removed, the app refused to renew the token, or the app refused the credential in Connect's daily check, in the check queued after a 401, or, for an OAuth connection Connect cannot check, in the execute itself. Reconnecting brings it back to `active`. */
  status: "active" | "expired";
  /** The host variables filled in on the connection. Empty when the host is fixed. */
  base_url_params: Record<string, string>;
  allowed_tools: AllowedTools;
  /** When the token expires, in ISO-8601. Null when the app didn't report a validity, and always in `api_key` and `basic` modes. */
  expires_at: string | null;
  created_at: string;
  updated_at: string;
}

/** The fields depend on the toolkit's auth mode, in `auth[].fields` of `GET /toolkits/{toolkit_slug}`: `key` for `api_key`; `username` and `password` for `basic`. `base_url_params` takes one entry per `base_url_params` variable of the toolkit. `allowed_tools` is optional: without it, a new connection allows reading only (`{ "access": ["read"] }`), and an account that connects again keeps what its connection already allowed. `source_name` is optional, and only for a toolkit whose app does not identify the account. */
export interface CustomerToolkitRequest {
  /** An enabled toolkit with an `api_key` or `basic` mode. */
  toolkit_slug: string;
  /** The end customer's API key. Only in `api_key` mode. */
  key?: string;
  /** The first part of the credential (an email, in Jira). Only in `basic` mode. */
  username?: string;
  /** The second part of the credential (the API token, in Jira). Only in `basic` mode. */
  password?: string;
  /** Each host variable's value, by name. A single subdomain label: `^[a-z0-9][a-z0-9-]{0,62}$`. */
  base_url_params?: Record<string, string>;
  /** The name of the connection, for a toolkit whose app does not identify the account: the connection's `source_id` is then `fp_` and a fingerprint of the credential. Without it, the connection takes the toolkit's name followed by `····` and the last 4 characters of the key, or of the password in `basic`, when it has 16 characters or more (`OpenAI ····a1b2`), and only the toolkit's name below that. A… */
  source_name?: string | null;
  allowed_tools?: AllowedTools;
}

export interface CustomerToolkitToolkit {
  slug: string;
  name: string;
}

export interface CustomerWithIntegrations {
  uuid: string;
  name: string;
  created_at: string;
  updated_at: string;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  trial_ends_at: string | null;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  is_paying: boolean;
  /** Merchant name, not an object. */
  merchant: string;
  integrations: CustomerWithIntegrationsIntegrationsItem[];
}

/** A customer as `GET /customers/integrations` lists it: its integrations and the toolkits it connected. */
export interface CustomerWithIntegrationsAndToolkits {
  uuid: string;
  name: string;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  trial_ends_at: string | null;
  /** Legacy: only merchants still billed per paying customer use it. For every other merchant the customer is created as paying and this never changes. */
  is_paying: boolean;
  created_at: string;
  integrations: CustomerWithIntegrationsAndToolkitsIntegrationsItem[];
  /** The customer's toolkit connections, an empty list when it connected none. */
  toolkits: CustomerWithIntegrationsAndToolkitsToolkitsItem[];
}

export interface CustomerWithIntegrationsAndToolkitsIntegrationsItem {
  /** This is the uuid the metrics endpoints ask for. */
  uuid: string;
  /** Platform name. */
  integration: string | null;
  /** Connected account name. */
  name: string;
  slug: string | null;
  status: IntegrationStatus;
  /** When you last changed this connection from `active` to another status. It stays set after the connection is active again, and is null if you never did. */
  deactivated_at: string | null;
  icon: CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon | null;
}

export interface CustomerWithIntegrationsAndToolkitsIntegrationsItemIcon {
  name?: string;
  color?: string;
}

export interface CustomerWithIntegrationsAndToolkitsToolkitsItem {
  /** The connection's `uuid`: the `customer_toolkit` of `POST /tools/{tool_slug}/execute` and the `{uuid}` of `/customer-toolkits/{uuid}`. */
  uuid: string;
  /** The toolkit's `slug`. */
  slug: string;
  /** The toolkit's name. */
  name: string;
  /** The connection's `source_name`, as in `GET /customer-toolkits/{uuid}`. */
  source_name: string;
  /** The connection's `status`, as in `GET /customer-toolkits/{uuid}`. */
  status: "active" | "expired";
  allowed_tools: AllowedTools;
}

export interface CustomerWithIntegrationsIntegrationsItem {
  /** This is the uuid the metrics endpoints ask for. */
  uuid: string;
  /** Platform name. */
  integration: string | null;
  /** Connected account name. */
  name: string;
  slug: string | null;
  status: IntegrationStatus;
  icon?: CustomerWithIntegrationsIntegrationsItemIcon | null;
}

export interface CustomerWithIntegrationsIntegrationsItemIcon {
  name?: string;
  color?: string;
}

export interface DeleteAdParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface DeleteAdsAdsetParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface DeleteAdsCampaignParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface DeleteCustomerIntegrationParams {
  /** `session_uuid` of a valid, unexpired integration session. */
  session_id: string;
}

export interface DeleteMerchantCredentialResponse {
  message: string;
  /** How many active connections issued by the app were marked `expired`. */
  invalidated_connections?: number;
}

export interface DeleteWebhookEndpointResponse {
  success: boolean;
}

export interface DeliverAdsMediaParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Public https address. Image: JPEG or PNG. */
  url: string;
  /** Name in the account's library. Without it, the file name in the URL. */
  name?: string;
}

export interface DeliverAdsMediaResponse {
  data: DeliverAdsMediaResponseData;
}

export interface DeliverAdsMediaResponseData {
  type: "image" | "video";
  status: "ready" | "processing";
  /** Image only. */
  hash?: string;
  /** Video only. */
  id?: string;
}

export interface DeliverChatgptAdsMediaParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Only `image` is delivered; `video` is accepted by the request and refused with `422 ads_unsupported_operation`. */
  type: "image" | "video";
  /** Public https address. */
  url: string;
  name?: string;
}

export interface DeliverGoogleAdsMediaParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Public https address. Image: JPEG or PNG. */
  url: string;
  /** Name in the account's library. Without it, the file name in the URL. */
  name?: string;
}

export interface DeliverGoogleAdsMediaResponse {
  data: DeliverGoogleAdsMediaResponseData;
}

export interface DeliverGoogleAdsMediaResponseData {
  type: "image" | "video";
  status: "ready" | "processing";
  /** Video only: the upload to poll, or the asset of an imported YouTube video. */
  id?: string;
  /** What ads name the file by. Absent for a video still processing. */
  asset_id?: string;
  /** Imported YouTube videos only. */
  video_id?: string;
}

export interface DeliverLinkedInAdsMediaParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Public https address of a JPEG or PNG image, or of an MP4 video. */
  url: string;
  /** Name in the account's library. Without it, the file name in the URL. */
  name?: string;
}

export interface DeliverLinkedInAdsMediaResponse {
  data: DeliverLinkedInAdsMediaResponseData;
}

export interface DeliverLinkedInAdsMediaResponseData {
  type: "image" | "video";
  /** `ready` for an image; `processing` for a video, until `GET /ads/linkedin_ads/videos/{id}` says otherwise. */
  status: "ready" | "processing";
  /** What `ad.linkedin_ads.image_urn` names the image by. */
  image_urn?: string;
  /** What `ad.linkedin_ads.video_urn` and `GET /ads/linkedin_ads/videos/{id}` name the video by. */
  video_urn?: string;
}

export interface DeliverPinterestAdsMediaParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `image` becomes a Pin now; `video` is processed by Pinterest before an ad can name it. */
  type: "image" | "video";
  /** Public https address. Image: JPEG or PNG. Video: MP4, MOV or M4V, up to 2 GB, 4 s to 15 min (Pinterest's ad video specs), and the host must send its size. */
  url: string;
  /** Image: the Pin's title (100 characters at most are kept). Without it, the file name in the URL. Video: kept on the operation only; the Pin's title comes with the ad. */
  name?: string;
}

export interface DeliverPinterestAdsMediaResponse {
  data: DeliverPinterestAdsMediaResponseData;
}

export interface DeliverPinterestAdsMediaResponseData {
  type: "image" | "video";
  status: "ready" | "processing";
  /** Image: what `ad.pinterest_ads.pin_id` names it by, the ad-only Pin made from it. */
  pin_id?: string;
  /** Video: Pinterest's media id, for `GET /ads/pinterest_ads/videos/{id}` and `ad.pinterest_ads.video_id`. */
  id?: string;
}

export interface DeliverTikTokAdsMediaParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Public https address. Image: JPEG or PNG. */
  url: string;
  /** Name in the account's library. Without it, the file name in the URL. */
  name?: string;
}

export interface DeliverTikTokAdsMediaResponse {
  data: DeliverTikTokAdsMediaResponseData;
}

export interface DeliverTikTokAdsMediaResponseData {
  type: "image" | "video";
  status: "ready" | "processing";
  /** Video only: the TikTok video id, to poll and then to name in ads. */
  id?: string;
  /** Image only: what `ad.tiktok_ads.cover_image_id` names it by. */
  image_id?: string;
}

export interface DiscoveryListMeta {
  /** Whether this response came from Connect's cache. Discovery is the module's longest cache (600 s), and `refresh=true` bypasses it. */
  cached: boolean;
  /** When the read was fetched from the integration. A newly published post only appears after this. */
  cached_at: string | null;
}

export interface DuplicateAdParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Without a name, the integration assigns one. The copy is always created paused. */
  name?: string;
}

export interface DuplicateAdResponse {
  data: AdsAd;
}

export interface DuplicateAdsetParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  name: string;
  /** Default `paused`. */
  status?: "paused" | "active";
  /** The target campaign, by `id` or `uuid`. Without it, the copy stays in the source's campaign. */
  campaign_id?: string;
  budget?: AdsBudgetInput | null;
  schedule?: DuplicateAdsetParamsSchedule;
}

export interface DuplicateAdsetParamsSchedule {
  start?: string | null;
  end?: string | null;
}

export interface DuplicateAdsetResponse {
  data: AdsAdset;
}

export interface DuplicateCampaignParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  name: string;
  /** Default `paused`. */
  status?: "paused" | "active";
  budget?: AdsBudgetInput | null;
}

export interface DuplicateCampaignResponse {
  data: AdsCampaign;
}

export interface ExecuteToolParams {
  /** The customer's connection, from `GET /customer-toolkits`. Must belong to the tool's toolkit and be `active`. */
  customer_toolkit: string;
  /** The tool's arguments, per its `input`. An object up to 64 KB; it goes to the app as it came. */
  arguments?: Record<string, unknown>;
  /** `summary` answers a successful JSON or text response as `{ summary, body }`, with the tool's `essentials` read on the app's body. A body larger than 2 MB (2,097,152 bytes) is not summarized: it is relayed as it came. Without `view`, the response is the app's body as it came. */
  view?: "summary";
}

export type ExecuteToolResponse = unknown;

/** With `view: "summary"`. */
export interface ExecuteToolResponseVariant1 {
  /** `null` when the tool has no `essentials` or the body is not a JSON object or list. */
  summary: ToolExecutionSummary | null;
  /** The app's body, untransformed: the JSON it sent, or a string when it sent text. An integer beyond 64 bits comes as a string. */
  body: unknown;
}

export interface FailureMessage {
  success: boolean;
  message: string;
  error?: string;
}

/** The most common validation envelope: a map of field to list of messages. */
export interface FormValidationError {
  message: string;
  error_code: string;
  errors: Record<string, string[]>;
  /** Present when a refused field is an enum: lists, for each failed field, what was accepted. A nested field responds under its prefix: `targeting.genders` shows up as `targeting`. */
  supported_values?: Record<string, string[]>;
}

export interface GetAdParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect. */
  source?: "connect" | "external";
  /** With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache. */
  refresh?: boolean;
}

export interface GetAdResponse {
  data: AdsAd;
}

export interface GetAdsAdsetParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect. */
  source?: "connect" | "external";
  /** With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache. */
  refresh?: boolean;
}

export interface GetAdsAdsetResponse {
  data: AdsAdset;
}

export interface GetAdsCampaignParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect. */
  source?: "connect" | "external";
  /** With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache. */
  refresh?: boolean;
}

export interface GetAdsCampaignResponse {
  data: AdsCampaign;
}

export interface GetAdsOptionsParams {
  integration_slug: "facebook_ads" | "google_adwords" | "tiktok_ads" | "chatgpt_ads" | "linkedin_ads" | "pinterest_ads";
}

export interface GetChatgptAdsAccountParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface GetChatgptAdsAccountResponse {
  data: AdsChatgptAccount;
  meta: DiscoveryListMeta;
}

export interface GetCustomerIntegrationResponse {
  customer_integration: CustomerIntegration;
}

export interface GetCustomerResponse {
  customer: Customer;
}

export interface GetCustomerSettingsResponse {
  customer: CustomerWithIntegrations;
  include_settings: boolean;
}

export interface GetCustomerToolkitResponse {
  customer_toolkit: CustomerToolkit;
}

export interface GetMerchantCredentialResponse {
  credential?: MerchantCredential | MerchantLlmCredential;
}

export interface GetMerchantSettingsResponse {
  merchant: MerchantSettings;
  /** Constant. Signals that the payload carries the settings block; not a decision field. */
  include_settings: boolean;
}

export interface GetMerchantStatsResponse {
  data: MerchantStats;
}

export interface GetMerchantToolExecutionResponse {
  execution: ToolkitExecution;
}

export interface GetMetricsAsyncParams {
  /** The connection to read. `uuid` from `/customers/settings`. */
  customer_integration: string;
  /** Must be less than or equal to `end`. */
  start: string;
  end: string;
  /** Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`. */
  comparison_start?: string;
  /** End of the comparison period. Send it together with `comparison_start`. */
  comparison_end?: string;
  /** Timezone identifier, such as `America/Sao_Paulo`. */
  client_timezone?: string;
  /** Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests. */
  metrics: MetricRequestItem[];
  /** Deprecated: leave it out. When sent, it must be the URL of an active webhook endpoint of the account that listens to `metrics.completed`. */
  metrics_webhook_url?: string;
}

export interface GetMetricsAsyncResponse {
  success: boolean;
  message: string;
  /** Identifies this request. It comes back as `data.object.request_id` in `metrics.completed` or `metrics.failed`. */
  request_id: string;
}

export interface GetMetricsParams {
  /** The connection to read. `uuid` from `/customers/settings`. */
  customer_integration: string;
  /** Must be less than or equal to `end`. */
  start: string;
  end: string;
  /** Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`. */
  comparison_start?: string;
  /** End of the comparison period. Send it together with `comparison_start`. */
  comparison_end?: string;
  /** Timezone identifier, such as `America/Sao_Paulo`. */
  client_timezone?: string;
  /** Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests. */
  metrics: MetricRequestItem[];
}

export interface GetMetricsResponse {
  /** Map from metric `id` to its result. The result's shape depends on the `component`. When a single metric fails on its own, the value is an error object instead of the result (see MetricFailure). */
  data: Record<string, unknown>;
}

export interface GetTikTokCreatorInfoParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** The connected account's name (the connection's `source_name`). Required without `customer_integration`. */
  source_name?: string;
}

export interface GetTikTokCreatorInfoResponse {
  creator_info: GetTikTokCreatorInfoResponseCreatorInfo;
}

export interface GetTikTokCreatorInfoResponseCreatorInfo {
  /** The `privacy_level` values the account accepts. */
  privacy_level_options: string[];
  /** The account turned comments off: the post goes out with them off. */
  comment_disabled: boolean;
  duet_disabled: boolean;
  stitch_disabled: boolean;
  /** The longest video the account may post. */
  max_video_post_duration_sec: number | null;
}

export interface GetToolkitExecutionResponse {
  execution: ToolkitExecution;
}

export interface GetToolkitResponse {
  toolkit: Toolkit;
}

export interface GetToolResponse {
  tool: Tool;
}

export interface GetWebhookEndpointResponse {
  webhook_endpoint: WebhookEndpoint;
}

export interface GetWebhookSubscriptionResponse {
  webhook_subscription?: WebhookSubscription;
}

/** An Instagram account the ad account can use. */
export interface InstagramAccount {
  id?: string;
  username?: string | null;
}

/** A platform in the Connect catalog. */
export interface Integration {
  id: number;
  name: string;
  /** The identifier used in `available_integrations`, in sessions, and in `GET /metrics/{integration_slug}`. */
  slug: string;
  /** Internal platform code. Of no use to the merchant. */
  type: number;
  /** Brand color, in hexadecimal. */
  color: string;
  icon: IntegrationIcon;
  /** `false` is a platform Connect doesn't offer to any merchant yet. */
  enabled: boolean;
  /** `null` on the oldest platforms, recorded before the catalogue kept timestamps. */
  created_at: string | null;
  /** `null` on the oldest platforms, recorded before the catalogue kept timestamps. */
  updated_at: string | null;
}

export interface IntegrationIcon {
  name: string;
  color: string;
}

export interface IntegrationSession {
  session_uuid: string;
  /** The URL to send the customer to. It's the only field your application needs to use. */
  session_link: string;
  /** ISO-8601. */
  expires_at: string;
  merchant: string;
  merchant_uuid: string;
  customer: string;
  customer_uuid: string;
  redirect_url?: string | null;
  close_on_finish: boolean;
  locale?: string | null;
  limits?: ResourceLimit[] | null;
  limit_reached_url?: string | null;
  enable_multi_account_selection: boolean;
  /** Present only in a toolkit session. `allowed_tools` comes with it when the session was opened with one. */
  toolkit_slug?: string;
  allowed_tools?: AllowedTools;
  /** Whether `session_link` goes straight to the platform's consent, with no Connect screen. */
  skip_session_screen: boolean;
  /** Present only when sent together with `source_ids` or with `skip_session_screen`. */
  source_slug?: string;
  source_ids?: Array<Record<string, unknown>>;
}

/** The accounts of the authorization of a session created with `skip_session_screen`. It never carries a credential. */
export interface IntegrationSessionAccounts {
  integration: IntegrationSessionAccountsIntegration;
  accounts: IntegrationSessionAccountsAccountsItem[];
}

export interface IntegrationSessionAccountsAccountsItem {
  /** The account's id on the platform. It's what `source_ids` takes when connecting, and the `source_id` the connection will have. On `instagram` it already carries the `_user` suffix the connection is stored with. */
  source_id: string;
  source_name: string | null;
  /** A second line to tell accounts with the same name apart: the account's URL or handle when the platform has one, otherwise its id. */
  subtitle: string | null;
  currency: string | null;
}

export interface IntegrationSessionAccountsIntegration {
  name: string;
  slug: string;
}

export interface IntegrationSessionRequest {
  /** Where to send the customer at the end of authorization. Only `http` and `https`. */
  redirect_url?: string;
  /** Language of the authorization screen. */
  locale?: "pt_BR" | "en" | "es" | "fr";
  /** Minutes the session link stays valid, up to 1440 (24 hours). A session also stops opening once the account loses API access. */
  expires_in_minutes?: number;
  /** Closes the tab when finished, instead of redirecting. */
  close_on_finish?: boolean;
  enable_multi_account_selection?: boolean;
  /** Only `http` and `https`. */
  limit_reached_url?: string;
  /** Restrictions applied during authorization. An unsupported name isn't refused here: it fails later, inside the screen. */
  limits?: ResourceLimit[];
  /** Opens the session on a toolkit (`slug` from `GET /toolkits`) instead of the platform catalog: the screen is the toolkit's credential form, or the app's consent when it connects via OAuth. Doesn't accept `source_slug` alongside. A toolkit with `oauth2` mode only connects through consent with your app registered for it in `POST /merchants/credentials/{toolkit_slug}` (the `/merchants/credentials` ro… */
  toolkit_slug?: string;
  allowed_tools?: AllowedTools;
  /** Opens the session directly on a platform. Only takes effect together with `source_ids` or with `skip_session_screen`. */
  source_slug?: string;
  /** Takes the customer from `session_link` straight to the consent of the `source_slug` platform, with no Connect screen. Requires `source_slug`, and doesn't accept `toolkit_slug` or `source_ids`. Only platforms whose whole connection is one OAuth that returns accounts accept it: the others answer 422 `skip_session_screen_not_supported`. The accounts are then listed and connected by your backend thro… */
  skip_session_screen?: boolean;
  /** Already known accounts, to reuse authorization across customers of the same merchant. */
  source_ids?: IntegrationSessionRequestSourceIdsItem[];
}

export interface IntegrationSessionRequestSourceIdsItem {
  customer_uuid: string;
  source_id: string;
}

/** Only `active` is meant for use. `expired` is refused by metrics, posts and live ads calls, even if the access still works, until the customer reauthorizes through a new session. `revoked` is refused by every call that uses the connection, until it is set back to `active` or the customer reauthorizes. */
export type IntegrationStatus = "active" | "expired" | "revoked" | "synchronizing" | "synchronization_error";

export interface ListAdsAdsetsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect. */
  source?: "connect" | "external";
  /** Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`. */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info";
  /** With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`. */
  status?: "active" | "paused";
  /** The campaign `id` or the Connect `uuid`. */
  campaign_id?: string;
  /** Includes deleted ones, with `deleted_at`. */
  include_deleted?: boolean;
  page?: number;
  per_page?: number;
  /** With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache. */
  refresh?: boolean;
}

export interface ListAdsAdsetsResponse {
  data: AdsAdset[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListAdsAudiencesParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsAudiencesResponse {
  data: Audience[];
  meta: DiscoveryListMeta;
}

export interface ListAdsCampaignsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect. */
  source?: "connect" | "external";
  /** Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`. */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info";
  /** With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`. */
  status?: "active" | "paused";
  /** Includes deleted ones, with `deleted_at`. */
  include_deleted?: boolean;
  page?: number;
  per_page?: number;
  /** With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache. */
  refresh?: boolean;
}

export interface ListAdsCampaignsResponse {
  data: AdsCampaign[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListAdsCreativeLibraryParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Cursor from the previous page. */
  after?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsCreativeLibraryResponse {
  data: CreativeLibraryItem[];
  paging: ListAdsCreativeLibraryResponsePaging;
  meta: DiscoveryListMeta;
}

export interface ListAdsCreativeLibraryResponsePaging {
  after?: string | null;
}

export interface ListAdsCustomConversionsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsCustomConversionsResponse {
  data: CustomConversion[];
  meta: DiscoveryListMeta;
}

export interface ListAdsInstagramAccountsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsInstagramAccountsResponse {
  data: InstagramAccount[];
  meta: DiscoveryListMeta;
}

export interface ListAdsPagesParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsPagesResponse {
  data: Page[];
  meta: DiscoveryListMeta;
}

export interface ListAdsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** `connect` (default) reads from Connect's database: what Connect created or has already written in this account, like `GET /posts`. `external` reads the account live from the integration, including what was created outside Connect. */
  source?: "connect" | "external";
  /** Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`. */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info";
  /** With `source=connect`, filters by the last known status. With `source=external`, by the current status, and the page may return slightly more than `per_page`. */
  status?: "active" | "paused";
  /** The campaign `id` or the Connect `uuid`. */
  campaign_id?: string;
  /** The ad set `id` or the Connect `uuid`. */
  adset_id?: string;
  /** Includes deleted ones, with `deleted_at`. */
  include_deleted?: boolean;
  page?: number;
  per_page?: number;
  /** With `source=connect`, re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). With `source=external`, bypasses the 120 s cache. */
  refresh?: boolean;
}

export interface ListAdsPixelEventsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsPixelEventsResponse {
  data: PixelEvent[];
  meta: DiscoveryListMeta;
}

export interface ListAdsPixelsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsPixelsResponse {
  data: Pixel[];
  meta: DiscoveryListMeta;
}

export interface ListAdsPostsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Default `instagram`. */
  source?: "instagram" | "facebook";
  /** Required with `source=instagram`. */
  instagram_account_id?: string;
  /** Required with `source=facebook`. */
  page_id?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListAdsPostsResponse {
  data: Post[];
  meta: DiscoveryListMeta;
}

export interface ListAdsResponse {
  data: AdsAd[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListCustomerIntegrationsParams {
  page?: number;
  /** The API doesn't enforce a maximum. Request reasonable pages. */
  per_page?: number;
  /** Column name. The value `rand` sorts randomly. */
  sortBy?: string;
  descending?: boolean;
  /** Partial filter by the connected account's name. */
  source_name?: string;
  /** Filter by connection state. */
  status?: IntegrationStatus;
}

export interface ListCustomerIntegrationsResponse {
  data: CustomerIntegration[];
  meta: PaginationMeta;
}

export interface ListCustomersParams {
  page?: number;
  /** The API doesn't enforce a maximum. Request reasonable pages. */
  per_page?: number;
  /** Column name. The value `rand` sorts randomly. */
  sortBy?: string;
  descending?: boolean;
  /** Partial filter by customer name. */
  name?: string;
}

export interface ListCustomersResponse {
  data: Customer[];
  meta: PaginationMeta;
}

export interface ListCustomersWithIntegrationsParams {
  /** Filters by customer name. */
  name?: string;
  /** `expired`: only customers with at least one `expired` integration. `none`: only customers with no integration. Both look at integrations only, never at `toolkits`. The response's `meta.total` is the filtered count. */
  integrations?: "expired" | "none";
}

export interface ListCustomersWithIntegrationsResponse {
  data?: CustomerWithIntegrationsAndToolkits[];
  meta?: PaginationMeta;
}

export interface ListCustomerToolkitsResponse {
  data: CustomerToolkit[];
}

export interface ListGoogleAdsConversionActionsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListGoogleAdsConversionActionsResponse {
  data: ConversionAction[];
  meta: DiscoveryListMeta;
}

export interface ListGoogleAdsCreativeLibraryParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Cursor from the previous page. */
  after?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListGoogleAdsCreativeLibraryResponse {
  data: CreativeLibraryItem[];
  paging: ListGoogleAdsCreativeLibraryResponsePaging;
  meta: DiscoveryListMeta;
}

export interface ListGoogleAdsCreativeLibraryResponsePaging {
  after?: string | null;
}

export interface ListInstagramAudiosParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** The connected account's name (the connection's `source_name`). Required without `customer_integration`. */
  source_name?: string;
  /** Title or artist. Without it, Instagram's suggestions for the account. */
  search?: string;
  /** `next_cursor` of the previous page. */
  after?: string;
}

export interface ListInstagramAudiosResponse {
  audios: ListInstagramAudiosResponseAudiosItem[];
  /** Goes in `after` for the next page. `null` on an empty page. */
  next_cursor: string | null;
}

export interface ListInstagramAudiosResponseAudiosItem {
  /** Goes in `instagram.audio_id` of `POST /posts`. */
  id: string;
  title: string | null;
  artist: string | null;
  duration_ms: number | null;
  /** Cover thumbnail. Signed by Instagram: it expires. */
  cover_url: string | null;
  /** The audio file, to play before choosing. Signed by Instagram: it expires. */
  preview_url: string | null;
}

export interface ListIntegrationsResponse {
  data: Integration[];
}

export interface ListLinkedInAdsCreativeLibraryParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Cursor from the previous page. */
  after?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListLinkedInAdsCreativeLibraryResponse {
  data: CreativeLibraryItem[];
  paging: ListLinkedInAdsCreativeLibraryResponsePaging;
  meta: DiscoveryListMeta;
}

export interface ListLinkedInAdsCreativeLibraryResponsePaging {
  after?: string | null;
}

export interface ListLinkedInAdsOrganizationsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListLinkedInAdsOrganizationsResponse {
  data: AdsOrganization[];
  meta: DiscoveryListMeta;
}

export interface ListMediaParams {
  status?: "uploading" | "ready";
  per_page?: number;
  page?: number;
}

export interface ListMediaResponse {
  data: MediaMedia[];
  meta: PaginationMeta;
}

export interface ListMerchantAdsAdsetsParams {
  /** The `uuid` of one of your customers. Without it, the response includes all customers. */
  customer?: string;
  /** The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer. */
  customer_integration?: string;
  /** Filters by the last known status. */
  status?: "active" | "paused";
  /** Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`. */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info";
  /** The campaign `id` or the Connect `uuid`. */
  campaign_id?: string;
  /** Includes deleted ones, with `deleted_at`. */
  include_deleted?: boolean;
  page?: number;
  per_page?: number;
  /** Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read. */
  refresh?: boolean;
}

export interface ListMerchantAdsAdsetsResponse {
  data: AdsAdset[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListMerchantAdsCampaignsParams {
  /** The `uuid` of one of your customers. Without it, the response includes all customers. */
  customer?: string;
  /** The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer. */
  customer_integration?: string;
  /** Filters by the last known status. */
  status?: "active" | "paused";
  /** Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`. */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info";
  /** Includes deleted ones, with `deleted_at`. */
  include_deleted?: boolean;
  page?: number;
  per_page?: number;
  /** Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read. */
  refresh?: boolean;
}

export interface ListMerchantAdsCampaignsResponse {
  data: AdsCampaign[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListMerchantAdsParams {
  /** The `uuid` of one of your customers. Without it, the response includes all customers. */
  customer?: string;
  /** The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer. */
  customer_integration?: string;
  /** Filters by the last known status. */
  status?: "active" | "paused";
  /** Filters by the last `effective_status` Connect saw, such as `pending_review`, `disapproved` or `with_issues`. Only with `source=connect`. */
  effective_status?: "active" | "paused" | "deleted" | "archived" | "in_process" | "with_issues" | "campaign_paused" | "adset_paused" | "disapproved" | "pending_review" | "preapproved" | "pending_billing_info";
  /** The campaign `id` or the Connect `uuid`. */
  campaign_id?: string;
  /** The ad set `id` or the Connect `uuid`. */
  adset_id?: string;
  /** Includes deleted ones, with `deleted_at`. */
  include_deleted?: boolean;
  page?: number;
  per_page?: number;
  /** Re-reads this response's objects from the integration and updates `status`, `effective_status`, `issues`, `name` and `synced_at` (an object that disappeared gets `deleted_at`). Requires `customer_integration`, the connection through which the account is read. */
  refresh?: boolean;
}

export interface ListMerchantAdsResponse {
  data: AdsAd[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListMerchantMediaParams {
  /** The `uuid` of one of your customers. Without it, the response includes all customers. */
  customer?: string;
  status?: "uploading" | "ready";
  per_page?: number;
  page?: number;
}

export interface ListMerchantMediaResponse {
  data: MediaMedia[];
  meta: PaginationMeta;
}

export interface ListMerchantPostsParams {
  /** The `uuid` of one of your customers. Without it, the response includes all customers. */
  customer?: string;
  /** The `uuid` of a connection of one of your customers, to narrow to its account only. With `customer`, the connection must belong to that customer. */
  customer_integration?: string;
  external_reference?: string;
  status?: "created" | "publishing" | "published" | "failed";
  per_page?: number;
  page?: number;
}

export interface ListMerchantPostsResponse {
  data: PostsPost[];
  meta: PaginationMeta;
}

export interface ListMerchantToolExecutionsParams {
  /** The `uuid` of one of your customers. Without it, the response includes all customers. */
  customer?: string;
  /** Only this connection's executions. */
  customer_toolkit?: string;
  toolkit_slug?: string;
  tool_slug?: string;
  per_page?: number;
  page?: number;
}

export interface ListMerchantToolExecutionsResponse {
  data: ToolkitExecution[];
  links: AdsPageLinks;
  meta: AdsPageMeta;
}

export interface ListMetricDefinitionsParams {
  /** Language of `references` and of the `label` values in `meta.setup`. Does not change any key. */
  language?: "en" | "pt_br" | "es" | "fr" | "it" | "de";
  /** `true` for only the main metrics of the platform, most relevant first, `false` for only the others. `1` and `0` are accepted too. Without it, the whole catalog is listed. A platform without main metrics answers an empty list with `true`: choose from the whole catalog then. */
  recommended?: boolean;
}

export interface ListMetricDefinitionsResponse {
  data: MetricDefinition[];
  meta: ListMetricDefinitionsResponseMeta;
}

export interface ListMetricDefinitionsResponseMeta {
  integration_slug: string;
  language: string;
  setup: MetricDefinitionsSetup;
}

export interface ListPinterestAdsCreativeLibraryParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Cursor from the previous page. */
  after?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListPinterestAdsCreativeLibraryResponse {
  data: CreativeLibraryItem[];
  paging: ListPinterestAdsCreativeLibraryResponsePaging;
  meta: DiscoveryListMeta;
}

export interface ListPinterestAdsCreativeLibraryResponsePaging {
  after?: string | null;
}

export interface ListPinterestBoardSectionsParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** The connected account's name (the connection's `source_name`). Required without `customer_integration`. */
  source_name?: string;
}

export interface ListPinterestBoardSectionsResponse {
  sections: ListPinterestBoardSectionsResponseSectionsItem[];
}

export interface ListPinterestBoardSectionsResponseSectionsItem {
  id: string;
  name: string;
}

export interface ListPinterestBoardsParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** The connected account's name (the connection's `source_name`). Required without `customer_integration`. */
  source_name?: string;
}

export interface ListPinterestBoardsResponse {
  boards: PostsPinterestBoard[];
}

export interface ListPostsParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  external_reference?: string;
  status?: "created" | "publishing" | "published" | "failed";
  per_page?: number;
  page?: number;
}

export interface ListPostsResponse {
  data: PostsPost[];
  meta: PaginationMeta;
}

export interface ListTikTokAdsCreativeLibraryParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  type: "image" | "video";
  /** Cursor from the previous page. */
  after?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListTikTokAdsCreativeLibraryResponse {
  data: CreativeLibraryItem[];
  paging: ListTikTokAdsCreativeLibraryResponsePaging;
  meta: DiscoveryListMeta;
}

export interface ListTikTokAdsCreativeLibraryResponsePaging {
  after?: string | null;
}

export interface ListTikTokAdsIdentitiesParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface ListTikTokAdsIdentitiesResponse {
  data: AdsIdentity[];
  meta: DiscoveryListMeta;
}

export interface ListTikTokBusinessMusicParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** The connected account's name (the connection's `source_name`). Required without `customer_integration`. */
  source_name?: string;
  /** Genre, as TikTok names it (e.g. `ALL`). */
  genre?: string;
  /** Country, ISO 3166-1 alpha-2. */
  country_code?: string;
  /** Window of the trending tracks, as TikTok names it (e.g. `7DAY`). */
  date_range?: string;
}

export interface ListTikTokBusinessMusicResponse {
  music: ListTikTokBusinessMusicResponseMusicItem[];
}

export interface ListTikTokBusinessMusicResponseMusicItem {
  commercial_music_id?: string;
  full_duration_song_clip?: ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip;
}

export interface ListTikTokBusinessMusicResponseMusicItemFullDurationSongClip {
  /** The `music_sound_id` of `POST /posts`. */
  song_clip_id?: string;
}

export interface ListToolkitsParams {
  /** Only toolkits in this category. */
  category?: "ai_ml" | "analytics" | "communication" | "crm" | "design" | "developer_tools" | "ecommerce" | "education" | "email_marketing" | "file_storage" | "finance" | "hr" | "marketing" | "media" | "productivity" | "project_management" | "scheduling" | "security" | "social_media" | "support";
  /** Text searched in the `slug`, the name and the English description, case-insensitive. */
  search?: string;
  /** `true` for only the toolkits your account can connect right now, `false` for only the ones waiting for your OAuth app. `1` and `0` are accepted too. */
  ready?: boolean;
}

export interface ListToolkitsResponse {
  data: Toolkit[];
}

export interface ListToolkitToolsParams {
  /** Only the tools with one of these accesses: a comma-separated list of `read`, `create`, `update`, `send` and `delete`. */
  access?: string;
  /** Only the tools of this group: a `key` from the toolkit's `groups`. A key the toolkit does not have answers an empty list. */
  group?: string;
  /** `true` for only the recommended tools, `false` for only the others. `1` and `0` are accepted too. */
  recommended?: boolean;
  /** `false` hides the tools the app is retiring, `true` lists only them. Without it, every tool is listed. `1` and `0` are accepted too. */
  deprecated?: boolean;
}

export interface ListToolkitToolsResponse {
  data: Tool[];
}

export interface ListWebhookDeliveriesResponse {
  data: WebhookDelivery[];
}

export interface ListWebhookEndpointsResponse {
  data: WebhookEndpoint[];
  /** The event types this account can subscribe to. */
  available_events: string[];
  /** How many endpoints the account can have. */
  limit: number;
}

export interface ListWebhookSubscriptionsParams {
  /** How many per page. */
  per_page?: number;
}

export interface ListWebhookSubscriptionsResponse {
  data?: WebhookSubscription[];
  meta?: PaginationMeta;
}

export interface ListYouTubeCategoriesParams {
  /** The connection's `uuid`. Identifies the account. Always goes in the query; in the body it's ignored. Alternative to naming the account: sending both is refused with `422`. */
  customer_integration?: string;
  /** The connected account's name (the connection's `source_name`). Required without `customer_integration`. */
  source_name?: string;
  /** Country, ISO 3166-1 alpha-2. Default `BR`. */
  region_code?: string;
  /** Language of the titles, such as `pt-BR`. */
  hl?: string;
}

export interface ListYouTubeCategoriesResponse {
  categories: ListYouTubeCategoriesResponseCategoriesItem[];
}

export interface ListYouTubeCategoriesResponseCategoriesItem {
  id: string;
  title: string;
}

/** The non-streamed response, in OpenAI's `chat.completion` format. */
export interface LlmChatCompletion {
  id: string;
  object: "chat.completion";
  created: number;
  /** The model that responded: `model`, or one of `models` if there was a fallback. */
  model: string;
  choices: LlmChatCompletionChoicesItem[];
  usage?: LlmUsage;
}

export interface LlmChatCompletionChoicesItem {
  index?: number;
  message?: LlmChatCompletionChoicesItemMessage;
  finish_reason?: "stop" | "length" | "tool_calls" | "content_filter" | null;
}

export interface LlmChatCompletionChoicesItemMessage {
  role?: "assistant";
  content?: string | null;
  tool_calls?: Array<Record<string, unknown>>;
}

/** A stream event, in OpenAI's `chat.completion.chunk` format. */
export interface LlmChatCompletionChunk {
  id: string;
  object: "chat.completion.chunk";
  created: number;
  model: string;
  choices: LlmChatCompletionChunkChoicesItem[];
  /** Only in the last chunk, and only with `stream_options.include_usage`. */
  usage?: LlmUsage | null;
}

export interface LlmChatCompletionChunkChoicesItem {
  index?: number;
  delta?: LlmChatCompletionChunkChoicesItemDelta;
  finish_reason?: string | null;
}

export interface LlmChatCompletionChunkChoicesItemDelta {
  role?: string;
  content?: string | null;
  tool_calls?: Array<Record<string, unknown>>;
}

/** The body of OpenAI's `POST /v1/chat/completions`. The fields below are the ones the gateway checks or handles; the body goes to the model exactly as sent. */
export interface LlmChatCompletionRequest {
  /** The `id` of a model from `GET /llm/models`. */
  model: string;
  /** Fallback: up to 3 models from `GET /llm/models`, tried in order if `model` fails before the first token. */
  models?: string[];
  /** The conversation, as in OpenAI. `role`: `system`, `developer`, `user`, `assistant`, or `tool`. `content`: text, or `text` and `image_url` parts. */
  messages: LlmChatCompletionRequestMessagesItem[];
  /** Required (or `max_completion_tokens`). Up to the account cap and the `max_output_tokens` of each model in the call. */
  max_tokens?: number;
  /** The same as `max_tokens`, under OpenAI's new name. If you send both, both are checked. */
  max_completion_tokens?: number;
  stream?: boolean;
  stream_options?: LlmChatCompletionRequestStreamOptions;
  temperature?: number;
  stop?: string | string[];
  /** Functions the model can call, as in OpenAI, or the `mcp` tools `POST /llm/mcp/tools` returned (`LlmMcpTool`), never both in one call. A `function` tool comes back in `tool_calls` for you to run; an `mcp` tool is run by the gateway. Only on models with `supports_tools`: if a model in the call doesn't have it, the response is `400 llm_unsupported_field`. */
  tools?: Array<Record<string, unknown>>;
  /** With `mcp` tools: the token their MCP server asks for, sent to it as `Authorization: Bearer`. Never sent to the model. Not with `mcp_customer_integration`. */
  mcp_authorization_token?: string | null;
  /** With `mcp` tools that `POST /llm/mcp/tools` returned for a `customer_integration`: the same uuid. Connect uses the token it stores for that connection, so you send none. */
  mcp_customer_integration?: string | null;
  /** `auto` or `none` on all models. With `mcp` tools, only `auto` or left out. */
  tool_choice?: string | Record<string, unknown>;
  /** Only `1`. */
  n?: number;
}

export interface LlmChatCompletionRequestMessagesItem {
  role: "system" | "developer" | "user" | "assistant" | "tool";
  content?: string | unknown[] | null;
  tool_calls?: Array<Record<string, unknown>>;
  tool_call_id?: string;
}

export interface LlmChatCompletionRequestStreamOptions {
  include_usage?: boolean;
}

/** The OpenAI API error format. Branch on `error.code`. */
export interface LlmError {
  error: LlmErrorError;
}

export interface LlmErrorError {
  message: string;
  type: "invalid_request_error" | "permission_error" | "not_found_error" | "rate_limit_error" | "api_error";
  /** `llm_not_enabled`, `llm_credential_missing`, `llm_provider_credential_invalid`, `llm_model_not_allowed`, `llm_max_tokens_required`, `llm_max_tokens_exceeded`, `llm_unsupported_field`, `llm_invalid_request`, `llm_mcp_tools_mixed`, `llm_mcp_server_mismatch`, `llm_mcp_url_not_allowed`, `llm_mcp_tool_choice_unsupported`, `llm_mcp_connection_server_mismatch`, `llm_mcp_round_limit`, `mcp_connection_not… */
  code: string;
  /** Only with `too_many_requests`: the window that ran out. */
  window?: "second" | "minute" | "day";
  /** Only with `too_many_requests`: how many calls that window allows. */
  limit?: number;
  /** Only with `too_many_requests`: seconds to wait before retrying. Same value as the `Retry-After` header. */
  retry_after?: number;
}

/** A tool of an MCP server, as `POST /llm/mcp/tools` returns it and as `tools` of `POST /llm/chat/completions` takes it. */
export interface LlmMcpTool {
  type: "mcp";
  /** The MCP server the tool runs on. */
  server_url: string;
  name: string;
  description?: string;
  /** The JSON Schema of the tool's arguments. */
  parameters?: Record<string, unknown>;
}

export interface LlmModel {
  /** The `model` value. Always `{provider}/{model}`. */
  id: string;
  object: "model";
  /** When the model entered the Connect catalog, in Unix seconds. */
  created: number;
  /** The provider. */
  owned_by: "openai" | "anthropic" | "meta";
  /** Input and output tokens that fit in one call. */
  context_window: number;
  /** The largest `max_tokens` the model accepts. */
  max_output_tokens: number;
  /** Whether the model handles `tools` and returns `tool_calls` in this API. */
  supports_tools: boolean;
  /** Whether the model accepts `image_url` in messages. */
  supports_vision: boolean;
  /** The price in dollars per 1 million tokens. Each call's cost is recorded with the price at that time. */
  pricing: LlmModelPricing;
}

/** The price in dollars per 1 million tokens. Each call's cost is recorded with the price at that time. */
export interface LlmModelPricing {
  input_per_mtok: number;
  output_per_mtok: number;
  /** The long-prompt tier, when the provider charges more above an input size. A call with more than `above_input_tokens` input tokens is charged in full, input and output, at these prices. `null` when the model has a single price. */
  long_context: LlmModelPricingLongContext | null;
}

/** The long-prompt tier, when the provider charges more above an input size. A call with more than `above_input_tokens` input tokens is charged in full, input and output, at these prices. `null` when the model has a single price. */
export interface LlmModelPricingLongContext {
  above_input_tokens: number;
  input_per_mtok: number;
  output_per_mtok: number;
}

export interface LlmUsage {
  prompt_tokens: number;
  completion_tokens: number;
  total_tokens: number;
}

export interface McpToolsError {
  message: string;
  /** `llm_not_enabled`, `merchant_access_denied`, `customer_trial_ended`, `mcp_url_not_allowed`, `mcp_connection_not_found`, `mcp_integration_unsupported`, `mcp_connection_expired`, `mcp_server_unauthorized`, `mcp_server_timeout` or `mcp_server_error`. Branch on it, not on the message. */
  error_code: string;
}

export interface MediaMedia {
  uuid: string;
  customer_uuid: string;
  /** `uploading` while an upload in parts hasn't been completed; `ready` when the file is stored and has a `url`. */
  status: "uploading" | "ready";
  /** Read from the file. In an upload in parts, it only exists after part 1. */
  type: "image" | "video" | null;
  mime_type: "image/jpeg" | "image/png" | "image/webp" | "image/gif" | "video/mp4" | "video/quicktime" | null;
  /** The name the file was uploaded with. */
  name: string;
  size_bytes: number;
  /** Where the file is read, until `expires_at`, on Connect's public domain. Only exists with `status` `ready`, and is the same on every read. Anyone with the link can read the file: treat it as a secret until you publish. */
  url: string | null;
  /** When the URL stops being valid and the file is deleted: 30 days after the media becomes ready. */
  expires_at: string | null;
  /** The upload in parts that is still open. `null` for a single-request upload and after completion. */
  upload: MediaMediaUpload | null;
  created_at: string;
}

/** The upload in parts that is still open. `null` for a single-request upload and after completion. */
export interface MediaMediaUpload {
  /** Bytes per part. The last one carries the remainder. */
  part_size: number;
  /** How many parts the file has, numbered from 1. */
  parts: number;
  /** Until when the upload can be completed. After that, the parts are discarded. */
  expires_at: string;
}

/** The merchant's own OAuth app for an integration. The `client_secret` never leaves here. */
export interface MerchantCredential {
  /** The integration slug: `facebook_ads`, `facebook`, `instagram_business`, `instagram`, or that of an OAuth toolkit. */
  integration: string;
  client_id: string;
  /** Callback on the merchant's domain, when registered. Null: Meta redirects straight to the `callback_url`. */
  redirect_url?: string | null;
  /** The permission list that replaces the default one. Null: the default applies. */
  scopes?: string[] | null;
  /** The address to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect URIs"; for `instagram`, in the Instagram app's "Business login settings"). */
  callback_url: string;
  /** Active connections issued by this app. */
  active_connections: number;
  created_at?: string | null;
  updated_at?: string | null;
}

/** Your API key at an LLM provider. The key never leaves here, only its last characters. */
export interface MerchantLlmCredential {
  /** The provider. */
  integration: "openai" | "anthropic" | "meta";
  /** The key's last 4 characters, so you know which one is registered. */
  api_key_hint: string;
  created_at: string;
  updated_at: string;
}

export interface MerchantLlmCredentialInput {
  /** Your API key at the provider (`openai`, `anthropic` or `meta`). Stored encrypted and never returned. */
  api_key: string;
}

export interface MerchantSettings {
  uuid: string;
  name: string;
  app_url: string;
  redirect_url: string;
  logo_url: string | null;
  /** ISO-8601. Differs from `created_at`/`updated_at`, which come in `Y-m-d H:i:s` format. */
  trial_ends_at: string | null;
  is_paying: boolean;
  /** When the account was blocked for pending payment. Null when it is not blocked. */
  access_blocked_at: string | null;
  /** The plan the account is on now. It follows the trial date and the payment, so it can change without any call of yours. */
  plan: "trial" | "free" | "paid" | "internal" | "blocked";
  /** The limits of the plan, with any exception agreed for the account. Null means no limit. */
  limits: MerchantSettingsLimits;
  /** What the account has connected right now, whatever the status. A free account above `limits` is refused with `free_plan_over_limit` until it removes connections. */
  usage: MerchantSettingsUsage;
  created_at: string;
  updated_at: string;
  /** Absent when the account has no limits configuration. String, not number. */
  rate_limit_per_minute?: string;
  rate_limit_per_second?: string;
  total_customers: number;
  /** What the merchant's plan enables. */
  available_integrations: MerchantSettingsAvailableIntegrationsItem[];
}

export interface MerchantSettingsAvailableIntegrationsItem {
  name: string;
  slug: string;
}

/** The limits of the plan, with any exception agreed for the account. Null means no limit. */
export interface MerchantSettingsLimits {
  /** Accounts connected while not paying, removed ones included. */
  connections: number | null;
  /** Toolkit accounts connected right now, active or expired. */
  toolkits: number | null;
  /** How many days back `start` and `comparison_start` of the metrics may go. */
  history_days: number | null;
  /** How many items `metrics` may carry per request. */
  metrics_per_request: number | null;
  /** Endpoint limits per group (`metrics`, `llm`, `tools`, `posts_publish`, `posts_live`, `ads_write`, `ads_read`), each with `second`, `minute` and `day`. A row agreed for the account replaces these values. */
  endpoints: Record<string, MerchantSettingsLimitsEndpointsValue>;
}

export interface MerchantSettingsLimitsEndpointsValue {
  second?: number | null;
  minute?: number | null;
  day?: number | null;
}

/** What the account has connected right now, whatever the status. A free account above `limits` is refused with `free_plan_over_limit` until it removes connections. */
export interface MerchantSettingsUsage {
  connections: number;
  toolkits: number;
}

export interface MerchantStats {
  /** Customers in the account. */
  customers: number;
  /** Your customers' platform connections, in any status; toolkit connections are left out. */
  customer_integrations: number;
  /** Your customers' platform connections with status `expired`: the customer needs to authorize the network again. Toolkit connections are left out. */
  expired_customer_integrations: number;
  posts: MerchantStatsPosts;
  ads: MerchantStatsAds;
  tools: MerchantStatsTools;
}

export interface MerchantStatsAds {
  /** Ads Connect created, deleted ones included. */
  total: number;
  /** Ad creations (`POST /ads`, `/ads/boost`, `/ads/{id}/duplicate`) that failed. An ad that failed doesn't exist in the account, so it doesn't count in `total`. */
  failed: number;
}

export interface MerchantStatsPosts {
  /** Posts requested through the API, in any status. */
  total: number;
  published: number;
  failed: number;
}

export interface MerchantStatsTools {
  /** Tool executions of your customers, the same records `GET /merchants/tools/executions` lists, each counted by its `outcome`. `succeeded`, `failed` and `refused` add up to it. */
  total: number;
  /** The app responded with a 2xx status. */
  succeeded: number;
  /** Every other execution: the app responded with an error or a redirect, didn't respond in time, the integration failed, or the arguments were refused. */
  failed: number;
  /** Refused with `tool_not_allowed`: the connection's `allowed_tools` didn't allow the tool, and nothing reached the app. */
  refused: number;
}

export interface MessageError {
  message: string;
  /** Stable identifier of the refusal. Every error response has one. Branch and translate on it, not on the message. */
  error_code: string;
}

/** A metric the platform offers. The first five fields are exactly a MetricRequestItem: copy them into `metrics[]` of `/metrics/get-data`. The rest describes the metric and can be ignored. */
export interface MetricDefinition {
  /** Generated on each response. Use it as the requested item's `id`, or generate your own. */
  id: string;
  reference_key: string;
  /** The default format of this metric's result. */
  component: string;
  /** The values the metric returns by default. Any key from `meta.setup.metrics` can replace them. */
  metrics: string[];
  /** The default breakdown. Tables bring `{"field": ...}` objects; send them as they came. Any key from `meta.setup.dimensions` can replace them. */
  dimensions: Array<string | MetricDefinitionDimensionsItemVariant2>;
  /** Whether this is one of the main metrics of the platform, the ones `recommended=true` returns. */
  recommended: boolean;
  /** How the metric presents itself to a person, in the requested language. */
  references: MetricDefinitionReferences;
}

export interface MetricDefinitionDimensionsItemVariant2 {
  field: string;
}

/** How the metric presents itself to a person, in the requested language. */
export interface MetricDefinitionReferences {
  title?: string | null;
  description?: string | null;
  tags?: Record<string, unknown>;
}

/** Everything the platform accepts in `metrics` and `dimensions`, keyed by the value to send. `label` is the readable name, in the requested language. */
export interface MetricDefinitionsSetup {
  metrics: Record<string, MetricDefinitionsSetupMetricsValue>;
  dimensions: Record<string, MetricDefinitionsSetupDimensionsValue>;
}

export interface MetricDefinitionsSetupDimensionsValue {
  label?: string;
}

export interface MetricDefinitionsSetupMetricsValue {
  label?: string;
}

/** Replaces the result of a metric that failed on its own. The request stays 200: the other metrics in the batch come normally. */
export interface MetricFailure {
  message: string;
  type: "invalid_metrics_combination" | "no_data_in_period" | "internal_error" | "expired_token";
}

export interface MetricRequestItem {
  /** **Must be a uuid.** It's the key under which the result comes back, so generate one per requested metric. */
  id: string;
  /** The metric's identifier on the platform, such as `ig:story_replies`. Find the available ones in Connect Explorer. */
  reference_key: string;
  /** Result format. Determines the shape of the returned value. */
  component: string;
  /** The values requested within that metric. */
  metrics: string[];
  /** Result breakdown. */
  dimensions?: string[];
  entity_id?: string;
  entity_type?: string;
}

export interface MetricsRequest {
  /** The connection to read. `uuid` from `/customers/settings`. */
  customer_integration: string;
  /** Must be less than or equal to `end`. */
  start: string;
  end: string;
  /** Start of the comparison period. Send it together with `comparison_end`, on or before it. On trial it follows the same oldest date as `start`. */
  comparison_start?: string;
  /** End of the comparison period. Send it together with `comparison_start`. */
  comparison_end?: string;
  /** Timezone identifier, such as `America/Sao_Paulo`. */
  client_timezone?: string;
  /** Up to 50 items per request (15 on trial), unless the account has its own limit. The 422 states the limit in effect. Split larger reads into several requests. */
  metrics: MetricRequestItem[];
}

/** The other 422 envelope, used by the metrics endpoints' refusals. */
export interface MetricsValidationError {
  message: string;
  /** Stable identifier of the refusal: `validation_error`, `integration_expired` (expired connection), `integration_revoked` (revoked connection), `trial_history_limit`, `trial_metrics_limit` and, on the async request, `metrics_webhook_not_configured` or `metrics_webhook_not_registered`. */
  error_code: string;
  /** Context of the refusal. For an expired connection, carries `integration_status`. */
  extra?: Record<string, unknown> | null;
  /** Only on `integration_revoked`: the connection's status. */
  integration_status?: string;
  /** Only on `trial_history_limit` and `trial_metrics_limit`: the plan whose limit refused the request. */
  plan?: "trial" | "free";
  /** Only on `trial_history_limit`: how many days back the plan reads. */
  max_history_days?: number;
  /** Only on `trial_history_limit`: the oldest `start` accepted. */
  oldest_start?: string;
  /** Only on `trial_metrics_limit`: how many `metrics` items are accepted per request. */
  max_metrics?: number;
}

export interface OpenMediaUploadParams {
  file_name: string;
  /** The exact file size, in bytes. */
  size: number;
}

export interface OpenMediaUploadResponse {
  media: MediaMedia;
}

/** A Facebook Page the token manages. The `id` is an ad's `creative.page_id`. */
export interface Page {
  id?: string;
  name?: string | null;
  picture_url?: string | null;
  /** Whether the token can post as this Page. */
  can_post?: boolean;
  /** The Instagram account linked to this Page, when there is one. It's the `creative.instagram_account_id`. */
  instagram_account_id?: string | null;
}

/** There are no `links`. `sortBy` and `descending` echo the parameters sent. */
export interface PaginationMeta {
  current_page: number;
  from?: number | null;
  last_page: number;
  path: string;
  per_page: number;
  to?: number | null;
  total: number;
  sortBy?: string | null;
  descending?: boolean | string;
}

export interface PatchCustomerParams {
  name: string;
}

export interface PatchCustomerResponse {
  customer: Customer;
}

export interface PatchWebhookSubscriptionParams {
  /** `https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account. */
  url?: string;
  /** Which events this address receives. */
  events?: Array<"customer_integration.status_updated" | "customer_integration.deleted" | "oauth_started" | "oauth_saved" | "session_completed">;
  /** An inactive registration still exists and stops receiving. */
  is_active?: boolean;
}

export interface PatchWebhookSubscriptionResponse {
  webhook_subscription?: WebhookSubscription;
}

/** A pixel of the ad account. The `id` goes in an ad set's `adset.facebook_ads.promoted_object.pixel_id`. */
export interface Pixel {
  id?: string;
  name?: string | null;
  last_fired_at?: string | null;
  created_at?: string | null;
  is_unavailable?: boolean;
}

/** An event the pixel recorded in the last 90 days, with the period's count. */
export interface PixelEvent {
  event_name?: string | null;
  count?: number | null;
}

export interface PlanLimitError {
  message: string;
  /** Stable identifier of the refusal: `merchant_access_denied`, `free_plan_over_limit`, `trial_connection_limit`, `free_connection_limit`, `toolkit_connection_limit` or `trial_account_in_use`. */
  error_code: string;
  /** Only on `trial_connection_limit`, `free_connection_limit` and `toolkit_connection_limit`: how many connections or toolkit accounts the plan allows. */
  limit?: number;
  /** Only on `free_connection_limit`: the accounts that hold a slot. */
  active?: number;
}

/** Organic content an ad can boost. Both sources arrive in the same shape, but **only a `source: instagram` post can go in `creative.source_post_id`**. */
export interface Post {
  id?: string;
  source?: "instagram" | "facebook";
  /** `image`, `video`, `carousel_album`, … as the integration classifies it. */
  type?: string | null;
  caption?: string | null;
  permalink?: string | null;
  thumbnail_url?: string | null;
  published_at?: string | null;
}

/** Sem `customer_integration` na query, `integration_slug` e `source_name` são obrigatórios. Com ele, não mande nenhum dos dois. */
export interface PostsCreateRequest {
  integration_slug?: "instagram" | "instagram_business" | "facebook" | "threads" | "linkedin" | "linkedin_personal" | "pinterest" | "youtube" | "tiktok" | "tiktok_business" | "google_my_business";
  source_name?: string;
  /** Disambiguates the account when it's connected and active under more than one login of the network (e.g. `instagram` and `instagram_business`). Without it, that case is refused with `integration_ambiguous`. */
  source_id?: string | null;
  /** The post's id in your system. */
  external_reference: string;
  format: "feed" | "reels" | "story" | "shorts" | "photo";
  /** Per-network limit above. Stories carry no caption. */
  caption?: string | null;
  /** Required, except for text feed posts on Facebook, Threads, LinkedIn and Google Business Profile. */
  media?: PostsCreateRequestMediaItem[];
  /** Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`. */
  instagram?: PostsCreateRequestInstagram;
  /** Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video). */
  facebook?: PostsCreateRequestFacebook;
  /** Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment`… */
  threads?: PostsCreateRequestThreads;
  /** LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the… */
  linkedin?: PostsCreateRequestLinkedin;
  /** Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`. */
  pinterest?: PostsCreateRequestPinterest;
  /** YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks. */
  youtube?: PostsCreateRequestYoutube;
  /** TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent. */
  tiktok?: PostsCreateRequestTiktok;
  /** Google Business Profile options. The fields depend on `topic_type`. */
  google_my_business?: PostsCreateRequestGoogleMyBusiness;
}

/** Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video). */
export interface PostsCreateRequestFacebook {
  link?: string;
  title?: string;
  cover_url?: string;
  /** Shows the AI info label on the reel, or on the videos of a story. Reels and story only. */
  is_ai_generated?: boolean;
  /** Button of a link post. It opens `link`, which is required. Feed only. */
  call_to_action?: "LEARN_MORE" | "SIGN_UP" | "DOWNLOAD" | "BOOK_TRAVEL" | "WATCH_MORE";
  /** Carousel of links, in order. It does not go with media, `link` or `call_to_action`. Feed only. */
  link_cards?: PostsCreateRequestFacebookLinkCardsItem[];
  /** Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only. */
  targeting?: PostsCreateRequestFacebookTargeting;
}

export interface PostsCreateRequestFacebookLinkCardsItem {
  link: string;
  /** Public https URL of the card image. Square, from 458 x 458 pixels, looks best. */
  image_url: string;
  /** The network usually cuts it after 35 characters. */
  title?: string;
}

/** Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only. */
export interface PostsCreateRequestFacebookTargeting {
  /** ISO 3166-1 alpha-2 codes, such as BR. */
  countries?: string[];
  age_min?: number;
}

/** Google Business Profile options. The fields depend on `topic_type`. */
export interface PostsCreateRequestGoogleMyBusiness {
  /** `STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused. */
  topic_type?: "STANDARD" | "EVENT" | "OFFER";
  /** BCP 47 tag of the text, such as `pt-BR`. */
  language_code?: string;
  /** `EVENT` and `OFFER` only, and required there. */
  title?: string;
  /** `EVENT` and `OFFER` only, and required there. `Y-m-d`. */
  start_date?: string;
  /** `EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day. */
  start_time?: string;
  /** `EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start. */
  end_date?: string;
  /** `EVENT` and `OFFER` only. `H:i`, with `start_time`. */
  end_time?: string;
  /** `OFFER` only. */
  coupon_code?: string;
  /** `OFFER` only. Where the offer is redeemed. */
  redeem_online_url?: string;
  /** `OFFER` only. */
  terms_conditions?: string;
  /** `STANDARD` and `EVENT` only. The button, with `cta_url`; `CALL` dials the phone of the profile and takes no `cta_url`. */
  cta_type?: "BOOK" | "ORDER" | "SHOP" | "LEARN_MORE" | "SIGN_UP" | "CALL";
  /** `STANDARD` and `EVENT` only. Where the button leads, with every `cta_type` but `CALL`. */
  cta_url?: string;
}

/** Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`. */
export interface PostsCreateRequestInstagram {
  collaborators?: string[];
  location_id?: string;
  share_to_feed?: boolean;
  cover_url?: string;
  /** Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound. */
  audio_id?: string;
  audio_volume?: number;
  video_volume?: number;
  trial_graduation_strategy?: "MANUAL" | "SS_PERFORMANCE";
  first_comment?: string;
  comments_disabled?: boolean;
  /** Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item. */
  is_ai_generated?: boolean;
}

/** LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the ones the post has. */
export interface PostsCreateRequestLinkedin {
  title?: string;
  /** The cover of the video. If LinkedIn does not take it, the video goes out with the frame LinkedIn picks. */
  cover_url?: string;
  poll?: PostsCreateRequestLinkedinPoll;
  /** Published by the account right after the post. A failure does not fail the post. */
  first_comment?: string;
  /** Closes the comments right after the post is published. A failure does not fail the post. */
  comments_disabled?: boolean;
}

export interface PostsCreateRequestLinkedinPoll {
  question: string;
  options: string[];
  duration: "ONE_DAY" | "THREE_DAYS" | "SEVEN_DAYS" | "FOURTEEN_DAYS";
}

export interface PostsCreateRequestMediaItem {
  type: "image" | "video" | "document";
  /** `https://`, public, downloadable by the network. */
  url: string;
  alt_text?: string | null;
  /** Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags. */
  user_tags?: PostsCreateRequestMediaItemUserTagsItem[] | null;
}

export interface PostsCreateRequestMediaItemUserTagsItem {
  /** Without `@`. Letters, numbers, periods, and underscores. */
  username: string;
  x?: number;
  y?: number;
}

/** Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`. */
export interface PostsCreateRequestPinterest {
  board_id?: string;
  board_section_id?: string;
  title?: string;
  link?: string;
  cover_url?: string;
  /** Declares to Pinterest that the content was generated or modified with AI. */
  is_ai_generated?: boolean;
}

/** Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment` and `text_attachment` go on a text post only, and not together. */
export interface PostsCreateRequestThreads {
  reply_control?: "everyone" | "accounts_you_follow" | "mentioned_only" | "parent_post_author_only" | "followers_only";
  link_attachment?: string;
  /** No periods and no `&`. */
  topic_tag?: string;
  first_comment?: string;
  /** Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`. */
  is_ghost_post?: boolean;
  /** Shows the AI-generated label on the post. Not on a ghost post. */
  is_made_with_ai?: boolean;
  /** Replies wait for the account's approval before they show. Not on a ghost post. */
  enable_reply_approvals?: boolean;
  /** Hides the image, video or every carousel item behind a spoiler. Needs media. */
  is_spoiler_media?: boolean;
  /** Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post. */
  allowlisted_country_codes?: string[];
  /** Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap. */
  text_entities?: PostsCreateRequestThreadsTextEntitiesItem[];
  /** A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post. */
  poll_attachment?: PostsCreateRequestThreadsPollAttachment;
  /** Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`. */
  text_attachment?: PostsCreateRequestThreadsTextAttachment;
}

/** A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post. */
export interface PostsCreateRequestThreadsPollAttachment {
  option_a: string;
  option_b: string;
  option_c?: string;
  option_d?: string;
}

/** Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`. */
export interface PostsCreateRequestThreadsTextAttachment {
  plaintext: string;
  link_attachment_url?: string;
}

export interface PostsCreateRequestThreadsTextEntitiesItem {
  entity_type?: "SPOILER";
  offset: number;
  length: number;
}

/** TikTok options. `privacy_level` is required. The fields depend on the format and the account, and a field outside them is refused. What the account turned off (comments, duet, stitch in `creator-info`) goes off when publishing, whatever was sent. */
export interface PostsCreateRequestTiktok {
  /** Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`. */
  privacy_level?: "PUBLIC_TO_EVERYONE" | "MUTUAL_FOLLOW_FRIENDS" | "FOLLOWER_OF_CREATOR" | "SELF_ONLY";
  disable_comment?: boolean;
  /** Video only. */
  disable_duet?: boolean;
  /** Video only. */
  disable_stitch?: boolean;
  /** Branded content, for a third party. Cannot be `SELF_ONLY`. */
  brand_content?: boolean;
  /** Content of the account's own brand. */
  brand_organic?: boolean;
  /** AI-generated content: TikTok labels the post as such. Video and photo. */
  ai_generated?: boolean;
  /** `photo` only. */
  title?: string;
  /** Video only. The cover frame, in milliseconds. */
  cover_timestamp_ms?: number;
  /** Video on `tiktok_business` only. Cover image. */
  cover_url?: string;
  /** `photo` only. */
  auto_add_music?: boolean;
  /** `photo` only. Position of the cover image in `media`. */
  photo_cover_index?: number;
  /** Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`. */
  music_sound_id?: string;
  /** Video on `tiktok_business` only, with `music_sound_id`. */
  music_sound_volume?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. */
  original_sound_volume?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds. */
  music_sound_start?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`. */
  music_sound_end?: number;
}

/** YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks. */
export interface PostsCreateRequestYoutube {
  /** No `<` and `>`. */
  title?: string;
  privacy_status?: "public" | "unlisted" | "private";
  category_id?: string;
  tags?: string[];
  made_for_kids?: boolean;
  notify_subscribers?: boolean;
  cover_url?: string;
  /** Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video. */
  contains_synthetic_media?: boolean;
  /** Without it, YouTube uses the standard license (`youtube`). */
  license?: "youtube" | "creativeCommon";
  /** Whether other sites may embed the video. YouTube defaults to true. */
  embeddable?: boolean;
  /** Whether anyone sees the extended statistics of the video. YouTube defaults to true. */
  public_stats_viewable?: boolean;
  /** Declares a paid promotion in the video. */
  has_paid_product_placement?: boolean;
  /** BCP-47 code of the language of `title` and `caption`, such as `pt-BR`. Required with `localizations`. */
  default_language?: string;
  /** `Y-m-d`. */
  recording_date?: string;
  /** Title and description in other languages, keyed by the BCP-47 code. The `default_language` is not one of them. */
  localizations?: Record<string, PostsCreateRequestYoutubeLocalizationsValue>;
}

export interface PostsCreateRequestYoutubeLocalizationsValue {
  /** No `<` and `>`. */
  title: string;
  /** Up to 5000 bytes, no `<` and `>`. */
  description?: string;
}

/** The posts module's business refusals. Branch on `error_code`. */
export interface PostsError {
  message: string;
  /** `idempotency_key_reused`, `integration_not_found`, `integration_ambiguous` (more than one active connection with that name: use `customer_integration`), `integration_inactive`, `carousel_tags_not_supported`, `comments_disabled_not_supported` (`linkedin.comments_disabled` on a `linkedin_personal` connection), `audio_search_not_supported` (audio search on an `instagram` connection), `post_in_progre… */
  error_code: string;
  /** Only on `409`: the post that already holds that `external_reference` in the account. */
  post_uuid?: string;
}

export interface PostsMedia {
  position: number;
  type: "image" | "video" | "document";
  url: string;
  alt_text: string | null;
  /** Instagram only. Up to 20 per media. On an image, `x` and `y` (from 0 to 1) go together or not at all (without them, the tag sits in the center). On a video, without `x` and `y`. A carousel from an account connected through Instagram Login doesn't accept tags. */
  user_tags: PostsMediaUserTagsItem[] | null;
  publishing: PostsPublishing | null;
}

export interface PostsMediaUserTagsItem {
  /** Without `@`. Letters, numbers, periods, and underscores. */
  username: string;
  x?: number;
  y?: number;
}

export interface PostsPinterestBoard {
  id: string;
  name: string;
  description: string | null;
  privacy: string | null;
}

export interface PostsPost {
  uuid: string;
  /** The customer that owns the post. */
  customer_uuid?: string | null;
  external_reference: string;
  /** The integration of the connection that published. By name, `instagram` and `instagram_business` are the same network: the active connection found is used. */
  integration_slug: string;
  source_id: string;
  source_name: string;
  format: "feed" | "reels" | "story" | "shorts" | "photo";
  caption: string | null;
  status: "created" | "publishing" | "published" | "failed";
  permalink: string | null;
  publishing: PostsPublishing | null;
  media: PostsMedia[];
  /** Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`. */
  instagram?: PostsPostInstagram | null;
  /** Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video). */
  facebook?: PostsPostFacebook | null;
  /** Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment`… */
  threads?: PostsPostThreads | null;
  /** LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the… */
  linkedin?: PostsPostLinkedin | null;
  /** Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`. */
  pinterest?: PostsPostPinterest | null;
  /** YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks. */
  youtube?: PostsPostYoutube | null;
  /** `Y-m-d H:i:s`. */
  created_at: string;
  /** TikTok options sent on creation, without the empty fields. */
  tiktok?: PostsPostTiktok | null;
  /** Google Business Profile options sent on creation, without the empty fields. */
  google_my_business?: PostsPostGoogleMyBusiness | null;
}

/** Facebook (Page) options. Feed: `link` (a post with a link carries no media), `call_to_action` (needs `link`), `link_cards` (instead of `link` and media) and `targeting`. Reels: `title`, `cover_url` (cover; if the network refuses the image, the reel goes out with the cover it picks), `is_ai_generated` and `targeting`. Story: `is_ai_generated` (needs a video). */
export interface PostsPostFacebook {
  link?: string;
  title?: string;
  cover_url?: string;
  /** Shows the AI info label on the reel, or on the videos of a story. Reels and story only. */
  is_ai_generated?: boolean;
  /** Button of a link post. It opens `link`, which is required. Feed only. */
  call_to_action?: "LEARN_MORE" | "SIGN_UP" | "DOWNLOAD" | "BOOK_TRAVEL" | "WATCH_MORE";
  /** Carousel of links, in order. It does not go with media, `link` or `call_to_action`. Feed only. */
  link_cards?: PostsPostFacebookLinkCardsItem[];
  /** Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only. */
  targeting?: PostsPostFacebookTargeting;
}

export interface PostsPostFacebookLinkCardsItem {
  link: string;
  /** Public https URL of the card image. Square, from 458 x 458 pixels, looks best. */
  image_url: string;
  /** The network usually cuts it after 35 characters. */
  title?: string;
}

/** Who can see the post. Everyone else, including people without a Facebook login, does not see it. Feed and reels only. */
export interface PostsPostFacebookTargeting {
  /** ISO 3166-1 alpha-2 codes, such as BR. */
  countries?: string[];
  age_min?: number;
}

/** Google Business Profile options sent on creation, without the empty fields. */
export interface PostsPostGoogleMyBusiness {
  /** `STANDARD` (an update) when absent. The other fields depend on it, and a field outside them is refused. */
  topic_type?: "STANDARD" | "EVENT" | "OFFER";
  /** BCP 47 tag of the text, such as `pt-BR`. */
  language_code?: string;
  /** `EVENT` and `OFFER` only, and required there. */
  title?: string;
  /** `EVENT` and `OFFER` only, and required there. `Y-m-d`. */
  start_date?: string;
  /** `EVENT` and `OFFER` only. `H:i`, with `end_time`; without both the dates take the whole day. */
  start_time?: string;
  /** `EVENT` and `OFFER` only, and required there. `Y-m-d`; the end comes after the start. */
  end_date?: string;
  /** `EVENT` and `OFFER` only. `H:i`, with `start_time`. */
  end_time?: string;
  /** `OFFER` only. */
  coupon_code?: string;
  /** `OFFER` only. Where the offer is redeemed. */
  redeem_online_url?: string;
  /** `OFFER` only. */
  terms_conditions?: string;
  /** `STANDARD` and `EVENT` only. The button, with `cta_url`; `CALL` dials the phone of the profile and takes no `cta_url`. */
  cta_type?: "BOOK" | "ORDER" | "SHOP" | "LEARN_MORE" | "SIGN_UP" | "CALL";
  /** `STANDARD` and `EVENT` only. Where the button leads, with every `cta_type` but `CALL`. */
  cta_url?: string;
}

/** Instagram options (`instagram` and `instagram_business`). Feed: `collaborators`, `location_id`, `first_comment`, `comments_disabled`. Reels: the feed ones plus `share_to_feed`, `cover_url`, `audio_id`, `audio_volume`, `video_volume`, `trial_graduation_strategy`. Story: `collaborators`. */
export interface PostsPostInstagram {
  collaborators?: string[];
  location_id?: string;
  share_to_feed?: boolean;
  cover_url?: string;
  /** Licensed music from `GET /posts/instagram/audios`. Instagram applies only licensed music, and only on `instagram_business`: any other audio is dropped and the Reel is published with its own sound. */
  audio_id?: string;
  audio_volume?: number;
  video_volume?: number;
  trial_graduation_strategy?: "MANUAL" | "SS_PERFORMANCE";
  first_comment?: string;
  comments_disabled?: boolean;
  /** Shows the AI info label on the post. Feed and reels only; on a carousel it goes on the post, not on each item. */
  is_ai_generated?: boolean;
}

/** LinkedIn options (`linkedin` and `linkedin_personal`), feed only. `title` goes only on a single video or document, and is required on a document. `cover_url` goes on a single video only. `poll` goes on a text post only. `comments_disabled` goes on a page only (`linkedin_personal` answers 422 `comments_disabled_not_supported`) and does not go with `first_comment`: closing the comments deletes the ones the post has. */
export interface PostsPostLinkedin {
  title?: string;
  /** The cover of the video. If LinkedIn does not take it, the video goes out with the frame LinkedIn picks. */
  cover_url?: string;
  poll?: PostsPostLinkedinPoll;
  /** Published by the account right after the post. A failure does not fail the post. */
  first_comment?: string;
  /** Closes the comments right after the post is published. A failure does not fail the post. */
  comments_disabled?: boolean;
}

export interface PostsPostLinkedinPoll {
  question: string;
  options: string[];
  duration: "ONE_DAY" | "THREE_DAYS" | "SEVEN_DAYS" | "FOURTEEN_DAYS";
}

/** Opções do Pinterest. `board_id` é obrigatório. Os ids de board e seção vêm de `GET /posts/pinterest/boards`. `cover_url` é a capa do pin de vídeo, recusada em pin de imagem: sem ela, a capa é o primeiro frame. O `alt_text` da mídia vai até 500 caracteres; no carrossel, só a primeira mídia leva `alt_text`. */
export interface PostsPostPinterest {
  board_id?: string;
  board_section_id?: string;
  title?: string;
  link?: string;
  cover_url?: string;
  /** Declares to Pinterest that the content was generated or modified with AI. */
  is_ai_generated?: boolean;
}

/** Threads options, feed only. `link_attachment` goes on a text-only post. A ghost post (`is_ghost_post`) is a text-only post the network archives after 24 hours: it takes no media and none of the other options except `first_comment` and `text_entities`. A post has at most 5 unique links, counting the ones in the caption, `link_attachment` and `text_attachment.link_attachment_url`. `poll_attachment` and `text_attachment` go on a text post only, and not together. */
export interface PostsPostThreads {
  reply_control?: "everyone" | "accounts_you_follow" | "mentioned_only" | "parent_post_author_only" | "followers_only";
  link_attachment?: string;
  /** No periods and no `&`. */
  topic_tag?: string;
  first_comment?: string;
  /** Ghost post: text only, archived by the network after 24 hours. Refused with media or any other option except `first_comment`. */
  is_ghost_post?: boolean;
  /** Shows the AI-generated label on the post. Not on a ghost post. */
  is_made_with_ai?: boolean;
  /** Replies wait for the account's approval before they show. Not on a ghost post. */
  enable_reply_approvals?: boolean;
  /** Hides the image, video or every carousel item behind a spoiler. Needs media. */
  is_spoiler_media?: boolean;
  /** Only people in these countries see the post. Works only for accounts Threads enabled for geo-gating; otherwise the publish fails. Not on a ghost post. */
  allowlisted_country_codes?: string[];
  /** Text spoilers: ranges of the caption the network blurs until tapped. `offset` and `length` count the caption's characters as shown: an emoji, a flag or a letter with an accent is one. Ranges must fall inside the caption and may not overlap. */
  text_entities?: PostsPostThreadsTextEntitiesItem[];
  /** A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post. */
  poll_attachment?: PostsPostThreadsPollAttachment;
  /** Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`. */
  text_attachment?: PostsPostThreadsTextAttachment;
}

/** A poll of two to four options, on a text post only. `option_d` needs `option_c`. Not with `text_attachment` nor on a ghost post. */
export interface PostsPostThreadsPollAttachment {
  option_a: string;
  option_b: string;
  option_c?: string;
  option_d?: string;
}

/** Long text attached to a text post, up to 10,000 characters, with an optional link. Not with `poll_attachment` nor on a ghost post. The link is refused when the post has `link_attachment`. */
export interface PostsPostThreadsTextAttachment {
  plaintext: string;
  link_attachment_url?: string;
}

export interface PostsPostThreadsTextEntitiesItem {
  entity_type?: "SPOILER";
  offset: number;
  length: number;
}

/** TikTok options sent on creation, without the empty fields. */
export interface PostsPostTiktok {
  /** Required. One the account allows: `privacy_level_options` of `GET /posts/{integration_slug}/creator-info`. */
  privacy_level?: "PUBLIC_TO_EVERYONE" | "MUTUAL_FOLLOW_FRIENDS" | "FOLLOWER_OF_CREATOR" | "SELF_ONLY";
  disable_comment?: boolean;
  /** Video only. */
  disable_duet?: boolean;
  /** Video only. */
  disable_stitch?: boolean;
  /** Branded content, for a third party. Cannot be `SELF_ONLY`. */
  brand_content?: boolean;
  /** Content of the account's own brand. */
  brand_organic?: boolean;
  /** AI-generated content: TikTok labels the post as such. Video and photo. */
  ai_generated?: boolean;
  /** `photo` only. */
  title?: string;
  /** Video only. The cover frame, in milliseconds. */
  cover_timestamp_ms?: number;
  /** Video on `tiktok_business` only. Cover image. */
  cover_url?: string;
  /** `photo` only. */
  auto_add_music?: boolean;
  /** `photo` only. Position of the cover image in `media`. */
  photo_cover_index?: number;
  /** Video on `tiktok_business` only. The `song_clip_id` of a track from `GET /posts/tiktok_business/music`. */
  music_sound_id?: string;
  /** Video on `tiktok_business` only, with `music_sound_id`. */
  music_sound_volume?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. */
  original_sound_volume?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. Where the track starts, in milliseconds. */
  music_sound_start?: number;
  /** Video on `tiktok_business` only, with `music_sound_id`. Where the track ends, in milliseconds; after `music_sound_start`. */
  music_sound_end?: number;
}

/** YouTube options, Shorts only. `title` and `privacy_status` are required. `category_id` comes from `GET /posts/youtube/categories`. The tags together go up to 500 characters, counted the way YouTube shows them. `cover_url` is the cover (JPEG or PNG), set once the video is processed: if YouTube refuses it, the Short stays published with the frame YouTube picks. */
export interface PostsPostYoutube {
  /** No `<` and `>`. */
  title?: string;
  privacy_status?: "public" | "unlisted" | "private";
  category_id?: string;
  tags?: string[];
  made_for_kids?: boolean;
  notify_subscribers?: boolean;
  cover_url?: string;
  /** Discloses realistic altered or synthetic content (made or edited with AI). YouTube shows the label on the video. */
  contains_synthetic_media?: boolean;
  /** Without it, YouTube uses the standard license (`youtube`). */
  license?: "youtube" | "creativeCommon";
  /** Whether other sites may embed the video. YouTube defaults to true. */
  embeddable?: boolean;
  /** Whether anyone sees the extended statistics of the video. YouTube defaults to true. */
  public_stats_viewable?: boolean;
  /** Declares a paid promotion in the video. */
  has_paid_product_placement?: boolean;
  /** BCP-47 code of the language of `title` and `caption`, such as `pt-BR`. Required with `localizations`. */
  default_language?: string;
  /** `Y-m-d`. */
  recording_date?: string;
  /** Title and description in other languages, keyed by the BCP-47 code. The `default_language` is not one of them. */
  localizations?: Record<string, PostsPostYoutubeLocalizationsValue>;
}

export interface PostsPostYoutubeLocalizationsValue {
  /** No `<` and `>`. */
  title: string;
  /** Up to 5000 bytes, no `<` and `>`. */
  description?: string;
}

/** The publishing state. `error` is filled in when it failed. */
export interface PostsPublishing {
  status: "pending" | "processing" | "ready" | "publishing" | "published" | "partially_published" | "failed";
  /** The id the network gave the post or the media. */
  external_id: string | null;
  error: PostsPublishingError | null;
  /** Post only. `Y-m-d H:i:s`. */
  published_at?: string | null;
}

export interface PostsPublishingError {
  code: string;
  message: string | null;
}

export interface RateLimitError {
  message: string;
  error_code: "too_many_requests";
  /** The window that ran out. */
  window: "second" | "minute" | "day";
  /** How many calls that window allows. */
  limit: number;
  /** Seconds to wait before retrying. Same value as the `Retry-After` header. */
  retry_after: number;
}

export interface RedeliverWebhookDeliveryResponse {
  webhook_delivery: WebhookDelivery;
}

export type ReplaceMerchantCredentialParams = ReplaceMerchantCredentialParamsBodyVariant1 | MerchantLlmCredentialInput;

export interface ReplaceMerchantCredentialParamsBodyVariant1 {
  /** Your app's client id (for Meta, the App ID; for `instagram`, the Instagram app's). */
  client_id: string;
  /** Your app's client secret (for Meta, the App Secret; for `instagram`, the Instagram app's). Stored encrypted and never returned. */
  client_secret: string;
  /** Only if you prefer to receive the callback on your domain and redirect from there to the `callback_url`, with the query intact. Must be `https` and registered in your app. If blank, the provider redirects straight to the `callback_url`. */
  redirect_url?: string | null;
  /** Replaces the entire list of permissions requested at consent, including publishing ones. If blank, the default list applies. */
  scopes?: string[] | null;
}

export interface ReplaceMerchantCredentialResponse {
  credential?: MerchantCredential | MerchantLlmCredential;
  /** How many active connections issued by the previous app were marked `expired`. */
  invalidated_connections?: number;
}

export interface ResourceLimit {
  name: "integration_count" | "same_type_integration" | "same_integration_across_customers" | "available_integrations";
  /** An integer for the first three; an array of slugs for `available_integrations`. */
  value: number | string[];
}

export interface RotateWebhookEndpointSecretResponse {
  webhook_endpoint: WebhookEndpoint;
}

export interface SearchAdsTargetingParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** Meta Ads: `interest`, `geo`, `behavior`. Google Ads and TikTok Ads: `geo`, `language`. ChatGPT Ads: `geo` (regions and markets, for `ad.chatgpt_ads` campaign `location_ids`). LinkedIn Ads: `geo`. Pinterest Ads: `geo` (regions like `US-CA`), `interest`, `language`. */
  type: "interest" | "geo" | "behavior" | "language";
  /** Required for `interest` and `geo`. */
  q?: string;
  /** Only takes effect on `geo`. LinkedIn Ads has no country filter and refuses it (`422`). */
  country_code?: string;
  limit?: number;
  /** Bypasses the cache and fetches from the integration. */
  refresh?: boolean;
}

export interface SearchAdsTargetingResponse {
  data: TargetingResult[];
  meta: DiscoveryListMeta;
}

export interface ShowAdsVideoParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface ShowAdsVideoResponse {
  data: ShowAdsVideoResponseData;
}

export interface ShowAdsVideoResponseData {
  id: string;
  status: "processing" | "ready" | "failed";
  thumbnail_url: string | null;
}

export interface ShowGoogleAdsVideoParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface ShowGoogleAdsVideoResponse {
  data: ShowGoogleAdsVideoResponseData;
}

export interface ShowGoogleAdsVideoResponseData {
  id: string;
  status: "processing" | "ready" | "failed";
  thumbnail_url: string | null;
  asset_id?: string | null;
  /** The YouTube video id. */
  video_id?: string | null;
}

export interface ShowLinkedInAdsVideoParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface ShowLinkedInAdsVideoResponse {
  data: ShowLinkedInAdsVideoResponseData;
}

export interface ShowLinkedInAdsVideoResponseData {
  id: string;
  video_urn?: string;
  status: "processing" | "ready" | "failed";
  thumbnail_url: string | null;
}

export interface ShowMediaResponse {
  media: MediaMedia;
}

export interface ShowMediaUploadResponse {
  media: MediaMedia;
  received_parts: number[];
}

export interface ShowPinterestAdsVideoParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface ShowPinterestAdsVideoResponse {
  data: ShowPinterestAdsVideoResponseData;
}

export interface ShowPinterestAdsVideoResponseData {
  id: string;
  status: "processing" | "ready" | "failed";
  thumbnail_url: string | null;
}

export interface ShowPostResponse {
  post: PostsPost;
}

export interface ShowTikTokAdsVideoParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
}

export interface ShowTikTokAdsVideoResponse {
  data: ShowTikTokAdsVideoResponseData;
}

export interface ShowTikTokAdsVideoResponseData {
  id: string;
  status: "processing" | "ready" | "failed";
  thumbnail_url: string | null;
}

export interface SuccessMessage {
  success: boolean;
  message: string;
}

/** A targeting search result, in the same shape for all three types: the integration responds in three different formats and identifies places by `key` instead of `id`. */
export interface TargetingResult {
  /** The id the targeting expects. For geo, it's the integration's `key`. */
  id?: string;
  name?: string | null;
  /** The search type that produced the result. */
  type?: "interest" | "geo" | "behavior" | "language";
  /** Only in geo: `country`, `region`, `city`, `neighborhood`, `zip`. Without it the result isn't usable, because each goes in a different field. */
  subtype?: string | null;
  /** The category hierarchy, from most general to most specific. Empty in geo. */
  path?: string[];
  description?: string | null;
  /** Geo only. */
  country_code?: string | null;
  /** The range the integration estimates. It's a range, not a number, and geo doesn't have one. */
  audience_size?: TargetingResultAudienceSize | null;
}

/** The range the integration estimates. It's a range, not a number, and geo doesn't have one. */
export interface TargetingResultAudienceSize {
  lower?: number | null;
  upper?: number | null;
}

export interface TestWebhookEndpointResponse {
  webhook_delivery: WebhookDelivery;
}

export interface Tool {
  /** Global, already with the toolkit prefix. */
  slug: string;
  toolkit_slug: string;
  /** In the language of `Accept-Language`, like the `description` and the descriptions inside `input` and `output`. */
  name: string;
  /** What the tool does and what the app expects, written for an agent to pick the right tool. */
  description: string;
  /** The call's verb in the app. What the tool does to the account is in `access`: a search by `POST` reads. */
  method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  /** The group of the toolkit the tool belongs to, one of the toolkit's `groups`. `null` in a toolkit without groups. */
  group: ToolGroup | null;
  /** What the tool does to the account, written in the spec and never derived from `method`: `read` changes nothing, `create` adds a resource, `update` changes one that exists, `send` has an effect outside the account (a message, an email, a publication, a payment) and `delete` removes or cancels. `null` in a toolkit without groups. */
  access: "read" | "create" | "update" | "send" | "delete" | null;
  /** One of the tools to start with: the listing and the reading of the central resources, and the action the app is used for. */
  recommended: boolean;
  /** The app is retiring what this tool calls. It still executes, and it is never `recommended`. */
  deprecated: boolean;
  /** JSON Schema of the execution's `arguments`: an object with `properties`, `required`, and `additionalProperties: false`. */
  input: Record<string, unknown>;
  /** JSON Schema of the body the app answers on success, with a `description` on every first-level property: an `object`, an `array`, or `{ "type": "null" }` when the app answers without a body. `null` in a toolkit without groups. */
  output: Record<string, unknown> | null;
  /** The key fields of the app's answer, the ones `view: "summary"` of an execution reads. Empty when `output` is `null` or of type `null`. */
  essentials: ToolEssential[];
}

/** A key field of the app's answer: the id the other tools ask for, or what a person reads first. */
export interface ToolEssential {
  /** Stable identifier of the field, unique in the tool. It names the field in the `summary` of an execution. */
  key: string;
  /** In the language of `Accept-Language`. */
  label: string;
  /** Where the value is in the app's body: keys joined by `.`, each with at most one selector, `[]` (every element of a list), `[N]` (the element N, from 0) or `[key=value]` (the first element whose `key` equals `value`). A key with a dot or an at sign goes in brackets and quotes. A tool walks one list at most: the paths without `[]` are fields of the page, such as the cursor. */
  path: string;
}

export interface ToolExecuteRequest {
  /** The customer's connection, from `GET /customer-toolkits`. Must belong to the tool's toolkit and be `active`. */
  customer_toolkit: string;
  /** The tool's arguments, per its `input`. An object up to 64 KB; it goes to the app as it came. */
  arguments?: Record<string, unknown>;
  /** `summary` answers a successful JSON or text response as `{ summary, body }`, with the tool's `essentials` read on the app's body. A body larger than 2 MB (2,097,152 bytes) is not summarized: it is relayed as it came. Without `view`, the response is the app's body as it came. */
  view?: "summary";
}

/** The `essentials` of the tool read on the app's body. A tool whose essentials walk a list answers one record per element and its other essentials in `fields`; any other tool answers one record. */
export interface ToolExecutionSummary {
  /** The label of each essential by its `key`, in the language of `Accept-Language`. */
  labels: Record<string, string>;
  /** Each record maps the `key` of an essential to the value its `path` reaches in the body, `null` when the body does not have it. */
  records: Array<Record<string, unknown>>;
  /** The essentials outside the list of a tool that lists, such as the cursor of the next page, by `key`. `null` when there are none. */
  fields: Record<string, unknown> | null;
}

/** The group of the toolkit the tool belongs to, one of the toolkit's `groups`. `null` in a toolkit without groups. */
export interface ToolGroup {
  key: string;
  /** In the language of `Accept-Language`. */
  name: string;
}

export interface Toolkit {
  /** The toolkit identifier, the one the integration session and `/merchants/credentials/{integration_slug}` receive. */
  slug: string;
  name: string;
  /** In the language of `Accept-Language`. */
  description: string;
  category: "ai_ml" | "analytics" | "communication" | "crm" | "design" | "developer_tools" | "ecommerce" | "education" | "email_marketing" | "file_storage" | "finance" | "hr" | "marketing" | "media" | "productivity" | "project_management" | "scheduling" | "security" | "social_media" | "support";
  /** The name of the category, in the language of `Accept-Language`. */
  category_name: string;
  /** The date of the spec's last change, as `YYYY-MM-DD`. */
  version: string;
  /** The app's official documentation the spec was written from. */
  docs_url: string;
  /** The app's official logo, served by Connect at `/img/toolkits/{toolkit_slug}.svg`, or `.png` when the brand only publishes the icon as PNG, for the merchant's catalog. `null` when the app has no logo; the session screen shows the name's initial in that case. */
  logo_url: string | null;
  /** Whether your account can connect this toolkit right now: `true` when it has an `api_key` or `basic` mode, or an `oauth2` mode with your app registered. */
  ready: boolean;
  auth: ToolkitAuth[];
  /** The host variables the end customer fills in when connecting, by name. Empty for most apps. */
  base_url_params: Record<string, ToolkitBaseUrlParamsValue>;
  /** How the toolkit organizes its tools, in display order. */
  groups: ToolkitGroup[];
  tools_count: number;
  /** How many of the tools are `recommended`. */
  recommended_count: number;
}

/** An app error, relayed with the app's status. `error` and `api_error` are what the integration and the app answered; `error_code` and `message` are how Connect names it. */
export interface ToolkitAppError {
  /** What Connect says about the error, in English. It can change: branch on `error_code`. */
  message: string;
  /** What the app's status means: `app_redirect` (3xx), `app_invalid_request` (400 and 422), `app_unauthorized` (401, the app refused the credential of the connection: reconnect it), `app_forbidden` (403, missing permission or scope), `app_not_found` (404), `app_conflict` (409), `app_rate_limited` (429, retry after `api_error.headers.retry-after`), `app_error` (any other 4xx) and `app_unavailable` (5x… */
  error_code: "app_redirect" | "app_invalid_request" | "app_unauthorized" | "app_forbidden" | "app_not_found" | "app_conflict" | "app_rate_limited" | "app_error" | "app_unavailable";
  error: string;
  api_error: ToolkitAppErrorApiError;
  /** The execution record at `GET /tools/executions/{uuid}`. */
  execution_id?: string;
}

export interface ToolkitAppErrorApiError {
  status_code: number;
  /** `retry-after`, `x-ratelimit-limit`, `x-ratelimit-remaining`, `x-ratelimit-reset`, `x-request-id` and, on a redirect, `location`, when the app sent them. */
  headers: Record<string, string>;
  /** The app's error body, as it came. An integer beyond 64 bits comes as a string. */
  body: unknown;
}

/** A toolkit connection mode. In `api_key` and `basic`, `fields` says what the end customer types (`key`, or `username` and `password`) and `steps` where they find it in the app. In `oauth2` there's no field: the connection goes through consent in the app, with the merchant's own app. `merchant_credential_registered` says whether it is already registered, `callback_url` is the redirect to register in it and `setup` says how to create it. */
export interface ToolkitAuth {
  mode: "api_key" | "basic" | "oauth2";
  /** `true` only in `oauth2`: connecting through this mode requires your app registered for the toolkit at `POST /merchants/credentials/{integration_slug}`, with the toolkit slug in place of `integration_slug`. */
  merchant_credential_required: boolean;
  /** The fields the end customer types, by name: `key`, or `username` and `password`. Only in `api_key` and `basic`. */
  fields?: Record<string, ToolkitFormField>;
  /** Where the end customer finds the credential in the app, step by step. Only in `api_key` and `basic`. */
  steps?: string[];
  /** The scopes requested at consent. The merchant credential can replace the list. Only in `oauth2`. */
  scopes?: string[];
  /** Whether your account already registered its app for this toolkit. Only in `oauth2`. */
  merchant_credential_registered?: boolean;
  /** The redirect URL to register in your OAuth app. Only in `oauth2`. */
  callback_url?: string;
  /** How to create your OAuth app for this toolkit. Only in `oauth2`. */
  setup?: ToolkitOauthSetup | null;
}

export interface ToolkitBaseUrlParamsValue {
  label: string;
  placeholder?: string;
  format: "subdomain";
}

export interface ToolkitExecution {
  uuid: string;
  tool_slug: string;
  toolkit_slug: string;
  /** Null when the connection has already been removed. */
  customer_toolkit: string | null;
  /** The execution's customer, which `GET /merchants/tools/executions` needs to report. */
  customer_uuid: string;
  method: string;
  /** The URL reached in the app, without the query string, and with `[credential]` where the toolkit puts the key in the path. On a `tool_not_allowed` refusal, the URL the tool would have reached. */
  url: string;
  /** The `arguments` sent, decoded: a nested `{}` comes back as `[]`. */
  payload: Record<string, unknown> | null;
  /** How the execution ended. `succeeded`: the app responded with a 2xx status. `refused`: a `tool_not_allowed` refusal, which never reaches the app. `failed`: every other execution, where the app responded with an error or a redirect, didn't respond in time, the integration failed, or the arguments were refused. It is what `tools` in `GET /merchants/stats` counts by. */
  outcome: "succeeded" | "failed" | "refused";
  /** The status the app responded with. Null when the app didn't respond, and on a `tool_not_allowed` refusal, which never reaches it. */
  http_status: number | null;
  /** The app's body, decoded, when it's JSON up to 64 KB: a nested `{}` comes back as `[]`. Above that, or when it isn't JSON, `{ truncated, body }` with the text cut at 64 KB. Null when the app didn't respond. The connection's credential never shows up. */
  response: Record<string, unknown> | unknown[] | null;
  /** When the app didn't respond: Connect's sentence (the app didn't respond in time, the integration failed, the tool is not allowed by the connection) or the refused argument. Null when the app responded. */
  error_message: string | null;
  duration_ms: number | null;
  created_at: string;
}

export interface ToolkitExecutionError {
  message: string;
  /** Stable identifier of the refusal. Branch on it, not on the message. */
  error_code: string;
  /** The execution record at `GET /tools/executions/{uuid}`, present when the call was actually made. */
  execution_id?: string;
}

export interface ToolkitFormField {
  label: string;
  placeholder?: string;
}

export interface ToolkitGroup {
  /** The identifier of the group, the value of the `group` filter of `GET /toolkits/{toolkit_slug}/tools`. */
  key: string;
  /** In the language of `Accept-Language`. */
  name: string;
  tools_count: number;
}

/** How to create the OAuth app a toolkit connects with, in the developer console of the app. The texts come in the language of `Accept-Language`. */
export interface ToolkitOauthSetup {
  /** The page of the console where the app is created. */
  portal_url: string;
  /** The kind of app to create. */
  app_type: string;
  review: ToolkitOauthSetupReview;
  /** What to do, in order. One of the steps registers the `callback_url` of the mode as the redirect of the app. */
  steps: string[];
}

export interface ToolkitOauthSetupReview {
  /** Whether the provider reviews the app before it serves any account. */
  required: boolean;
  /** What triggers the review and what works before it. */
  note: string;
}

/** The connection's `allowed_tools` doesn't allow the tool, and nothing reached the app. `PATCH /customer-toolkits/{uuid}` changes what the connection allows. */
export interface ToolNotAllowedError {
  message: string;
  error_code: "tool_not_allowed";
  /** The record of the refusal at `GET /tools/executions/{uuid}`, with `http_status` null. */
  execution_id?: string;
  allowed_tools: AllowedTools;
}

export interface UpdateAdParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  name?: string;
  status?: "active" | "paused";
  headline?: string | null;
  body?: string;
  description?: string | null;
  link_url?: string;
  call_to_action?: string;
}

export interface UpdateAdResponse {
  data: AdsAd;
}

export interface UpdateAdsAdsetParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** ChatGPT Ads only. The bid, in the account's currency per billing event. */
  chatgpt_ads?: UpdateAdsAdsetParamsChatgptAds;
  name?: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  schedule?: UpdateAdsAdsetParamsSchedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
  targeting?: UpdateAdsAdsetParamsTargeting;
  facebook_ads?: UpdateAdsAdsetParamsFacebookAds;
}

/** ChatGPT Ads only. The bid, in the account's currency per billing event. */
export interface UpdateAdsAdsetParamsChatgptAds {
  bid_strategy?: "fixed_bid" | "maximize_clicks";
  /** Not with `maximize_clicks`. */
  bid_amount?: number;
}

export interface UpdateAdsAdsetParamsFacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal?: string;
  /** Required on create. */
  billing_event?: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: UpdateAdsAdsetParamsFacebookAdsPlacements;
  targeting?: UpdateAdsAdsetParamsFacebookAdsTargeting;
}

export interface UpdateAdsAdsetParamsFacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface UpdateAdsAdsetParamsFacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface UpdateAdsAdsetParamsSchedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. */
export interface UpdateAdsAdsetParamsTargeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface UpdateAdsAdsetResponse {
  data: AdsAdset;
}

export interface UpdateAdsCampaignParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  name?: string;
  status?: "active" | "paused";
  budget?: AdsBudgetInput | null;
  facebook_ads?: UpdateAdsCampaignParamsFacebookAds;
}

export interface UpdateAdsCampaignParamsFacebookAds {
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

export interface UpdateAdsCampaignResponse {
  data: AdsCampaign;
}

export interface UpdateCustomerIntegrationStatusParams {
  status: IntegrationStatus;
}

export interface UpdateCustomerIntegrationStatusResponse {
  success: boolean;
  old_status: IntegrationStatus;
  new_status: IntegrationStatus;
  message: string;
}

export interface UpdateCustomerParams {
  name: string;
}

export interface UpdateCustomerPaymentStatusParams {
  /** Must differ from the customer's current state. */
  is_paying: boolean;
}

export interface UpdateCustomerResponse {
  customer: Customer;
}

export interface UpdateCustomerToolkitParams {
  allowed_tools: AllowedTools;
}

export interface UpdateCustomerToolkitResponse {
  customer_toolkit: CustomerToolkit;
}

export interface UpdateWebhookEndpointParams {
  /** Same rules as creation. */
  url?: string;
  events?: WebhookEventType[];
  description?: string | null;
  active?: boolean;
}

export interface UpdateWebhookEndpointResponse {
  webhook_endpoint: WebhookEndpoint;
}

export interface UpdateWebhookSubscriptionParams {
  /** `https` address that will receive the events. We refuse internal or private-network addresses, and the same address cannot be registered twice in the same account. */
  url?: string;
  /** Which events this address receives. */
  events?: Array<"customer_integration.status_updated" | "customer_integration.deleted" | "oauth_started" | "oauth_saved" | "session_completed">;
  /** An inactive registration still exists and stops receiving. */
  is_active?: boolean;
}

export interface UpdateWebhookSubscriptionResponse {
  webhook_subscription?: WebhookSubscription;
}

export interface ValidateAdsParams {
  /** The connection's `uuid`. Identifies the ad account and the integration. Goes **always in the query**, on every ads route; in the body it's ignored. */
  customer_integration: string;
  /** The ad's name, and that of the created levels that don't have one. */
  name: string;
  /** The tree's final state. Everything is created paused and activated in the last step. */
  status?: "active" | "paused";
  /** `{"id": …}` uses an existing campaign; without `id`, describes the one to be created. Forbidden when `adset.id` is sent. On Google Ads a new campaign takes `budget` (daily) and `google_adwords.type`. On TikTok Ads a new campaign takes `tiktok_ads.objective` and, for CBO, a daily or lifetime `budget`. On LinkedIn Ads a new campaign (group) takes a `name` of up to 200 characters, which is required. */
  campaign?: ValidateAdsParamsCampaignVariant1 | ValidateAdsParamsCampaignVariant2;
  /** `{"id": …}` uses an existing ad set; without `id`, describes the one to be created. On Google Ads, under Performance Max: `{"id": …}` adds the ad's assets to that asset group, `{"name": …}` (or `{}`) creates a new asset group with them. Under Demand Gen: `{"id": …}` names the ad group that gets the ad, `{"name": …}` (or `{}`) creates one first. On TikTok Ads a new ad group takes a `budget` unless… */
  adset: ValidateAdsParamsAdsetVariant1 | ValidateAdsParamsAdsetVariant2;
  /** `AdsAdInput` on Meta, `AdsGoogleAdInput` on Google Ads, `AdsTikTokAdInput` on TikTok Ads, `AdsChatgptAdInput` on ChatGPT Ads, `AdsLinkedInAdInput` on LinkedIn Ads, `AdsPinterestAdInput` on Pinterest Ads. */
  ad: AdsAdInput | AdsGoogleAdInput | AdsTikTokAdInput | AdsChatgptAdInput | AdsLinkedInAdInput | AdsPinterestAdInput;
}

export interface ValidateAdsParamsAdsetVariant1 {
  id: string;
}

export interface ValidateAdsParamsAdsetVariant2 {
  name?: string;
  budget?: AdsBudgetInput | null;
  schedule?: ValidateAdsParamsAdsetVariant2Schedule;
  /** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
  targeting?: ValidateAdsParamsAdsetVariant2Targeting;
  facebook_ads?: ValidateAdsParamsAdsetVariant2FacebookAds;
  tiktok_ads?: AdsTikTokAdsetInput;
  chatgpt_ads?: AdsChatgptAdsetInput;
  linkedin_ads?: AdsLinkedInAdsetInput;
  pinterest_ads?: AdsPinterestAdsetInput;
}

export interface ValidateAdsParamsAdsetVariant2FacebookAds {
  /** Required on create. Values in `GET /ads/options`. */
  optimization_goal: string;
  /** Required on create. */
  billing_event: string;
  bid_strategy?: "lowest_cost" | "bid_cap" | "cost_cap";
  /** Requires `bid_strategy`. */
  bid_amount?: number;
  /** Daily minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a daily budget. `0` or `null` removes it. */
  daily_min_spend_target?: number | null;
  /** Daily maximum spend for this ad set, in the account's currency. Only under a campaign with a daily budget. `null` removes it. */
  daily_spend_cap?: number | null;
  /** Lifetime minimum spend for this ad set, in the account's currency. Meta aims for it, without guaranteeing it. Only under a campaign with a lifetime budget. `0` or `null` removes it. */
  lifetime_min_spend_target?: number | null;
  /** Lifetime maximum spend for this ad set, in the account's currency. Only under a campaign with a lifetime budget. `null` removes it. */
  lifetime_spend_cap?: number | null;
  placements?: ValidateAdsParamsAdsetVariant2FacebookAdsPlacements;
  targeting?: ValidateAdsParamsAdsetVariant2FacebookAdsTargeting;
  /** Create only. Pixel, page, or custom conversion must belong to the connection's account. */
  promoted_object?: Record<string, unknown>;
  /** Create only. */
  destination_type?: string;
  /** Create only. */
  attribution_spec?: unknown[];
}

export interface ValidateAdsParamsAdsetVariant2FacebookAdsPlacements {
  publisher_platforms?: string[];
  facebook_positions?: string[];
  instagram_positions?: string[];
}

export interface ValidateAdsParamsAdsetVariant2FacebookAdsTargeting {
  interests?: unknown[];
  custom_audiences?: unknown[];
  excluded_custom_audiences?: unknown[];
  advantage_audience?: boolean | null;
  /** Meta targeting spec for what Connect doesn't model. Modeled fields always win. */
  raw?: Record<string, unknown>;
}

export interface ValidateAdsParamsAdsetVariant2Schedule {
  start?: string | null;
  end?: string | null;
}

/** What every ads integration understands. The rest of the targeting goes in `facebook_ads.targeting`. On TikTok Ads, `age_min` is 13, 18, 25, 35, 45 or 55 and `age_max` 17, 24, 34, 44, 54 or 65 (55 and over), TikTok's age groups. */
export interface ValidateAdsParamsAdsetVariant2Targeting {
  countries?: string[];
  age_min?: number | null;
  age_max?: number | null;
  genders?: Array<"all" | "male" | "female">;
}

export interface ValidateAdsParamsCampaignVariant1 {
  id: string;
}

export interface ValidateAdsParamsCampaignVariant2 {
  /** On LinkedIn Ads, the name of a campaign group goes up to 200 characters. */
  name?: string;
  budget?: AdsBudgetInput | null;
  facebook_ads?: ValidateAdsParamsCampaignVariant2FacebookAds;
  google_adwords?: AdsGoogleCampaignInput;
  tiktok_ads?: AdsTikTokCampaignInput;
  chatgpt_ads?: AdsChatgptCampaignInput;
  pinterest_ads?: AdsPinterestCampaignInput;
}

export interface ValidateAdsParamsCampaignVariant2FacebookAds {
  /** Required on create. Doesn't change afterwards. */
  objective: "awareness" | "traffic" | "engagement" | "leads" | "app_promotion" | "sales";
  /** Required for credit, employment, housing, and politics. */
  special_ad_categories?: string[];
  /** The campaign's spending limit, in the account's currency. `null` removes it. */
  spend_cap?: number | null;
}

/** An attempt to deliver an event to an endpoint. */
export interface WebhookDelivery {
  /** With the `dlv_` prefix. */
  id: string;
  /** The `id` of the delivered event. Null on a test send. */
  event_id?: string | null;
  event_type?: string | null;
  /** Attempt number. Also increases between one manual resend and the next. */
  attempt: number;
  /** `pending`: scheduled. `failed`: failed and another attempt is scheduled. `exhausted`: failed and there are no more attempts. */
  status: "pending" | "succeeded" | "failed" | "exhausted";
  /** The HTTP status your address responded with. */
  response_status?: number | null;
  /** Up to 1024 bytes of the body your address responded with. */
  response_excerpt?: string | null;
  /** When there was no usable response: `timeout`, `connection`, `redirect`, `unsafe_address` (the domain doesn't resolve or points to a private network) or `endpoint_disabled`. */
  error?: string | null;
  duration_ms?: number | null;
  /** When a pending attempt will be made. */
  next_attempt_at?: string | null;
  /** Creation. */
  created_at?: string | null;
}

/** An address in your account that receives events, with its health state. */
export interface WebhookEndpoint {
  id: string;
  url: string;
  description?: string | null;
  events: string[];
  /** An inactive endpoint still exists and stops receiving. */
  active: boolean;
  /** When it was disabled. */
  disabled_at?: string | null;
  /** `failures`: 72 hours failing nonstop. `gone`: the address responded 410. `manual`: disabled by you. */
  disabled_reason?: "failures" | "gone" | "manual" | null;
  /** Consecutive events that exhausted their attempts. Resets to zero on the first successful delivery. */
  consecutive_failures: number;
  /** Start of the current failure streak. Null while the endpoint is healthy. */
  first_failure_at?: string | null;
  /** Last failed attempt. */
  last_failure_at?: string | null;
  /** Last successful delivery. */
  last_success_at?: string | null;
  /** Creation. */
  created_at?: string | null;
  /** Last change. */
  updated_at?: string | null;
  /** Present only on creation and rotation. Signs the deliveries: see the Webhooks section. */
  secret?: string;
}

/** The body of every delivery. `data.object` is the resource as its `GET` returns it, at the time of the event. On `metrics.completed` and `metrics.failed` it is the answer to an async metrics request (see those events). */
export interface WebhookEvent {
  /** With the `evt_` prefix. Stable across resends: use it to deduplicate. */
  id: string;
  object: "event";
  type: string;
  api_version: "v1";
  /** Unix timestamp of when the event happened. */
  created: number;
  /** `false` only on test sends. */
  livemode: boolean;
  data: WebhookEventData;
}

export interface WebhookEventData {
  /** The resource. Null on a test when the account had no event of that type in the last 30 days. */
  object: Record<string, unknown> | null;
  /** On `customer_integration.status_updated`: the previous `status`. */
  previous_attributes?: Record<string, unknown>;
  /** On `customer_integration.status_updated`, when the change came from a token verification failure: the error returned by the platform. On `metrics.failed`: why the collection failed, as `message` and `type`. */
  error?: Record<string, unknown>;
}

/** An event type. The exact list your account can subscribe to comes in `available_events`, in `GET /webhooks/endpoints`. */
export type WebhookEventType = "post.published" | "post.partially_published" | "post.failed" | "customer_integration.status_updated" | "customer_integration.deleted" | "integration_session.oauth_started" | "integration_session.oauth_saved" | "integration_session.completed" | "metrics.completed" | "metrics.failed";

/** An address in your account that receives events. `merchant_id` and the URL's deduplication key never leave here. */
export interface WebhookSubscription {
  id: number;
  url: string;
  events: string[];
  is_active: boolean;
  created_at?: string | null;
  updated_at?: string | null;
}

/** Every webhook event type, as `WebhookEvent.type` carries it. */
export const WEBHOOK_EVENT_TYPES = ["post.published","post.partially_published","post.failed","customer_integration.status_updated","customer_integration.deleted","integration_session.oauth_started","integration_session.oauth_saved","integration_session.completed","metrics.completed","metrics.failed"] as const;
