<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/** Ad management in your customers' ad accounts. */
final class Ads extends ApiResource
{
    /**
     * Lists the campaigns of all your customers
     *
     * Your account overview: what Connect stores, like `source=connect` on `GET /ads/campaigns`,
     * across all your customers and with just the API key, no `x-customer-token`.
     *
     * GET /merchants/ads/campaigns
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     status?: 'active'|'paused',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         adsets_count?: int|null,
     *         facebook_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             bid_strategy?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             objective?: string|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             location_ids?: list<string>,
     *             platforms?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             spend_cap?: int|float|null,
     *             native_status?: string|null,
     *             schedule_start?: string|null,
     *             schedule_end?: string|null,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             objective?: string|null,
     *             campaign_budget_optimization?: bool,
     *             spend_cap?: int|float|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             secondary_status?: string|null
     *         }
     *     }>,
     *     links: array{
     *         first?: string|null,
     *         last?: string|null,
     *         prev?: string|null,
     *         next?: string|null
     *     },
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page?: int,
     *         links?: list<array{
     *             url?: string|null,
     *             label?: string,
     *             active?: bool
     *         }>,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total?: int
     *     }
     * } ListMerchantAdsCampaignsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantAdsCampaigns(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/ads/campaigns', 'query' => ['customer', 'customer_integration', 'status', 'effective_status', 'include_deleted', 'page', 'per_page', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantAdsCampaigns()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     status?: 'active'|'paused',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id?: string,
     *     uuid?: string|null,
     *     customer_uuid?: string|null,
     *     customer_integration_uuid?: string|null,
     *     origin?: 'created'|'imported'|null,
     *     synced_at?: string|null,
     *     deleted_at?: string|null,
     *     name?: string|null,
     *     status?: 'active'|'paused'|null,
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *     issues?: list<array{
     *         code: string|null,
     *         message: string|null
     *     }>|null,
     *     budget?: array{
     *         amount?: int|float,
     *         type?: 'daily'|'lifetime',
     *         level?: 'campaign'|'adset',
     *         currency?: string|null
     *     }|null,
     *     adsets_count?: int|null,
     *     facebook_ads?: array{
     *         objective?: string|null,
     *         spend_cap?: int|float|null,
     *         bid_strategy?: string|null
     *     },
     *     created_at?: string|null,
     *     updated_at?: string|null,
     *     google_adwords?: array{
     *         type?: 'demand_gen'|'performance_max'|null
     *     },
     *     tiktok_ads?: array{
     *         objective?: string|null,
     *         spend_cap?: int|float|null,
     *         secondary_status?: string|null
     *     },
     *     chatgpt_ads?: array{
     *         objective?: string|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         location_ids?: list<string>,
     *         platforms?: list<string>
     *     },
     *     linkedin_ads?: array{
     *         spend_cap?: int|float|null,
     *         native_status?: string|null,
     *         schedule_start?: string|null,
     *         schedule_end?: string|null,
     *         serving_statuses?: list<string>
     *     },
     *     pinterest_ads?: array{
     *         objective?: string|null,
     *         campaign_budget_optimization?: bool,
     *         spend_cap?: int|float|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         secondary_status?: string|null
     *     }
     * }> AdsCampaign items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantAdsCampaignsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantAdsCampaigns([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Lists the ad sets of all your customers
     *
     * Your account overview: what Connect stores, like `source=connect` on `GET /ads/adsets`, across
     * all your customers and with just the API key, no `x-customer-token`.
     *
     * GET /merchants/ads/adsets
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     status?: 'active'|'paused',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     campaign_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }>,
     *     links: array{
     *         first?: string|null,
     *         last?: string|null,
     *         prev?: string|null,
     *         next?: string|null
     *     },
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page?: int,
     *         links?: list<array{
     *             url?: string|null,
     *             label?: string,
     *             active?: bool
     *         }>,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total?: int
     *     }
     * } ListMerchantAdsAdsetsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantAdsAdsets(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/ads/adsets', 'query' => ['customer', 'customer_integration', 'status', 'effective_status', 'campaign_id', 'include_deleted', 'page', 'per_page', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantAdsAdsets()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     status?: 'active'|'paused',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     campaign_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id?: string,
     *     uuid?: string|null,
     *     customer_uuid?: string|null,
     *     customer_integration_uuid?: string|null,
     *     origin?: 'created'|'imported'|null,
     *     synced_at?: string|null,
     *     deleted_at?: string|null,
     *     campaign_id?: string|null,
     *     name?: string|null,
     *     status?: 'active'|'paused'|null,
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *     issues?: list<array{
     *         code: string|null,
     *         message: string|null
     *     }>|null,
     *     budget?: array{
     *         amount?: int|float,
     *         type?: 'daily'|'lifetime',
     *         level?: 'campaign'|'adset',
     *         currency?: string|null
     *     }|null,
     *     schedule?: array{
     *         start?: string|null,
     *         end?: string|null
     *     }|null,
     *     targeting?: array{
     *         countries?: list<string>,
     *         age_min?: int|null,
     *         age_max?: int|null,
     *         genders?: list<string>
     *     }|null,
     *     facebook_ads?: array{
     *         optimization_goal?: string|null,
     *         billing_event?: string|null,
     *         bid_strategy?: string|null,
     *         bid_amount?: int|float|null,
     *         daily_min_spend_target?: int|float|null,
     *         daily_spend_cap?: int|float|null,
     *         lifetime_min_spend_target?: int|float|null,
     *         lifetime_spend_cap?: int|float|null,
     *         placements?: array<string, mixed>|null,
     *         targeting?: array{
     *             interests?: list<mixed>,
     *             custom_audiences?: list<mixed>,
     *             excluded_custom_audiences?: list<mixed>,
     *             advantage_audience?: bool|null,
     *             raw?: array<string, mixed>
     *         }|null
     *     },
     *     created_at?: string|null,
     *     updated_at?: string|null,
     *     google_adwords?: array{
     *         type?: 'demand_gen'|'performance_max'|null
     *     },
     *     tiktok_ads?: array{
     *         optimization_goal?: string|null,
     *         bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *         bid_amount?: int|float|null,
     *         frequency?: array{
     *             impressions?: int,
     *             days?: int
     *         }|null,
     *         audience_ids?: list<string>,
     *         excluded_audience_ids?: list<string>,
     *         placements?: list<string>,
     *         location_ids?: list<string>,
     *         secondary_status?: string|null
     *     },
     *     chatgpt_ads?: array{
     *         bid_strategy?: string|null,
     *         bid_amount?: int|float|null,
     *         billing_event?: string|null,
     *         context_hints?: list<string>
     *     },
     *     linkedin_ads?: array{
     *         organization_id?: string|null,
     *         objective?: string|null,
     *         campaign_type?: string|null,
     *         ad_format?: string|null,
     *         native_status?: string|null,
     *         cost_type?: string|null,
     *         optimization_goal?: string|null,
     *         bid_amount?: int|float|null,
     *         location_ids?: list<string>,
     *         excluded_location_ids?: list<string>,
     *         locale?: array{
     *             country?: string|null,
     *             language?: string|null
     *         }|null,
     *         political_intent?: string|null,
     *         audience_expansion?: bool,
     *         audience_network?: bool,
     *         serving_statuses?: list<string>
     *     },
     *     pinterest_ads?: array{
     *         bid_strategy?: 'automatic'|'max_bid'|null,
     *         bid_amount?: int|float|null,
     *         placement_group?: 'all'|'search'|'browse'|'other'|null,
     *         regions?: list<string>,
     *         locales?: list<string>,
     *         interest_ids?: list<string>,
     *         audience_ids?: list<string>,
     *         excluded_audience_ids?: list<string>,
     *         secondary_status?: string|null
     *     }
     * }> AdsAdset items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantAdsAdsetsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantAdsAdsets([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Lists the ads of all your customers
     *
     * Your account overview: what Connect stores, like `source=connect` on `GET /ads`, across all your
     * customers and with just the API key, no `x-customer-token`.
     *
     * GET /merchants/ads
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     status?: 'active'|'paused',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     campaign_id?: string,
     *     adset_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }>,
     *     links: array{
     *         first?: string|null,
     *         last?: string|null,
     *         prev?: string|null,
     *         next?: string|null
     *     },
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page?: int,
     *         links?: list<array{
     *             url?: string|null,
     *             label?: string,
     *             active?: bool
     *         }>,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total?: int
     *     }
     * } ListMerchantAdsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantAds(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/ads', 'query' => ['customer', 'customer_integration', 'status', 'effective_status', 'campaign_id', 'adset_id', 'include_deleted', 'page', 'per_page', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantAds()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     status?: 'active'|'paused',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     campaign_id?: string,
     *     adset_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id?: string,
     *     uuid?: string|null,
     *     customer_uuid?: string|null,
     *     customer_integration_uuid?: string|null,
     *     origin?: 'created'|'imported'|null,
     *     synced_at?: string|null,
     *     deleted_at?: string|null,
     *     campaign_id?: string|null,
     *     adset_id?: string|null,
     *     name?: string|null,
     *     status?: 'active'|'paused'|null,
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *     issues?: list<array{
     *         code: string|null,
     *         message: string|null
     *     }>|null,
     *     format?: 'image'|'video'|'post'|null,
     *     headline?: string|null,
     *     body?: string|null,
     *     description?: string|null,
     *     link_url?: string|null,
     *     call_to_action?: string|null,
     *     thumbnail_url?: string|null,
     *     facebook_ads?: array{
     *         creative_id?: string|null,
     *         page_id?: string|null,
     *         instagram_account_id?: string|null,
     *         post_id?: string|null
     *     },
     *     created_at?: string|null,
     *     updated_at?: string|null,
     *     google_adwords?: array{
     *         approval_status?: string|null
     *     },
     *     tiktok_ads?: array{
     *         identity_id?: string|null,
     *         identity_type?: string|null,
     *         video_id?: string|null,
     *         cover_image_id?: string|null,
     *         secondary_status?: string|null
     *     },
     *     chatgpt_ads?: array{
     *         file_id?: string|null,
     *         review_status?: 'in_review'|'rejected'|'approved'|null
     *     },
     *     linkedin_ads?: array{
     *         native_status?: string|null,
     *         review_status?: string|null,
     *         is_serving?: bool,
     *         serving_hold_reasons?: list<string>,
     *         image_urn?: string|null,
     *         video_urn?: string|null
     *     },
     *     pinterest_ads?: array{
     *         pin_id?: string|null,
     *         secondary_status?: string|null
     *     }
     * }> AdsAd items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantAdsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantAds([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The vocabulary of an ads integration
     *
     * What the integration accepts, level by level: the values of the common fields and the block only
     * it knows. Does not depend on a connection.
     *
     * GET /ads/options
     *
     * @param array{
     *     integration_slug: 'facebook_ads'|'google_adwords'|'tiktok_ads'|'chatgpt_ads'|'linkedin_ads'|'pinterest_ads'
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         integration_slug?: 'facebook_ads'|'google_adwords'|'tiktok_ads'|'chatgpt_ads'|'linkedin_ads'|'pinterest_ads',
     *         budget?: array<string, mixed>,
     *         common?: array<string, mixed>,
     *         facebook_ads?: array<string, mixed>,
     *         google_adwords?: array{
     *             campaign_types?: list<'demand_gen'|'performance_max'>,
     *             ad?: array{
     *                 fields?: list<string>,
     *                 image_fields?: list<'marketing'|'square'|'portrait'|'logo'|'landscape_logo'>
     *             }
     *         },
     *         tiktok_ads?: array{
     *             objectives?: list<string>,
     *             optimization_goals?: array<string, list<string>>,
     *             bid_strategies?: list<string>,
     *             age_min?: list<int>,
     *             age_max?: list<int>,
     *             genders?: list<string>,
     *             identity_types?: list<string>,
     *             ad?: array{
     *                 fields?: list<string>
     *             }
     *         },
     *         chatgpt_ads?: array{
     *             objectives?: list<string>,
     *             bid_strategies?: list<string>,
     *             platforms?: list<string>,
     *             ad?: array{
     *                 fields?: list<string>
     *             }
     *         },
     *         linkedin_ads?: array{
     *             objectives?: list<string>,
     *             ad_formats?: array<string, list<string>>,
     *             optimization_goals?: array<string, list<string>>,
     *             cost_types?: array<string, array<string, list<string>>>,
     *             political_intents?: list<string>,
     *             adset?: array{
     *                 fields?: list<string>
     *             },
     *             ad?: array{
     *                 fields?: list<string>
     *             }
     *         },
     *         pinterest_ads?: array{
     *             objectives?: list<string>,
     *             bid_strategies?: list<string>,
     *             bid_strategies_by_objective?: array<string, list<string>>,
     *             formats_by_objective?: array<string, list<string>>,
     *             placement_groups?: list<string>,
     *             age_min?: int,
     *             age_max?: int,
     *             genders?: list<string>,
     *             ad?: array{
     *                 fields?: list<string>
     *             }
     *         }
     *     }
     * } AdsOptions.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getAdsOptions(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/options', 'query' => ['integration_slug'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Lists campaigns
     *
     * Reads from the Connect database by default (`source=connect`): what Connect created or has
     * already written in this account, like `GET /posts`. With `source=external`, reads the account
     * live.
     *
     * GET /ads/campaigns
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     status?: 'active'|'paused',
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         adsets_count?: int|null,
     *         facebook_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             bid_strategy?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             objective?: string|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             location_ids?: list<string>,
     *             platforms?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             spend_cap?: int|float|null,
     *             native_status?: string|null,
     *             schedule_start?: string|null,
     *             schedule_end?: string|null,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             objective?: string|null,
     *             campaign_budget_optimization?: bool,
     *             spend_cap?: int|float|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             secondary_status?: string|null
     *         }
     *     }>,
     *     links: array{
     *         first?: string|null,
     *         last?: string|null,
     *         prev?: string|null,
     *         next?: string|null
     *     },
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page?: int,
     *         links?: list<array{
     *             url?: string|null,
     *             label?: string,
     *             active?: bool
     *         }>,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total?: int
     *     }
     * } ListAdsCampaignsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsCampaigns(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/campaigns', 'query' => ['customer_integration', 'source', 'effective_status', 'status', 'include_deleted', 'page', 'per_page', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listAdsCampaigns()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     status?: 'active'|'paused',
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id?: string,
     *     uuid?: string|null,
     *     customer_uuid?: string|null,
     *     customer_integration_uuid?: string|null,
     *     origin?: 'created'|'imported'|null,
     *     synced_at?: string|null,
     *     deleted_at?: string|null,
     *     name?: string|null,
     *     status?: 'active'|'paused'|null,
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *     issues?: list<array{
     *         code: string|null,
     *         message: string|null
     *     }>|null,
     *     budget?: array{
     *         amount?: int|float,
     *         type?: 'daily'|'lifetime',
     *         level?: 'campaign'|'adset',
     *         currency?: string|null
     *     }|null,
     *     adsets_count?: int|null,
     *     facebook_ads?: array{
     *         objective?: string|null,
     *         spend_cap?: int|float|null,
     *         bid_strategy?: string|null
     *     },
     *     created_at?: string|null,
     *     updated_at?: string|null,
     *     google_adwords?: array{
     *         type?: 'demand_gen'|'performance_max'|null
     *     },
     *     tiktok_ads?: array{
     *         objective?: string|null,
     *         spend_cap?: int|float|null,
     *         secondary_status?: string|null
     *     },
     *     chatgpt_ads?: array{
     *         objective?: string|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         location_ids?: list<string>,
     *         platforms?: list<string>
     *     },
     *     linkedin_ads?: array{
     *         spend_cap?: int|float|null,
     *         native_status?: string|null,
     *         schedule_start?: string|null,
     *         schedule_end?: string|null,
     *         serving_statuses?: list<string>
     *     },
     *     pinterest_ads?: array{
     *         objective?: string|null,
     *         campaign_budget_optimization?: bool,
     *         spend_cap?: int|float|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         secondary_status?: string|null
     *     }
     * }> AdsCampaign items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsCampaignsAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listAdsCampaigns([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Creates a campaign
     *
     * Created **paused** without `status`. With `budget`, the budget sits on the campaign (CBO);
     * without it, on each ad set (ABO).
     *
     * POST /ads/campaigns
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     status?: 'active'|'paused',
     *     budget?: array{
     *         amount: int|float,
     *         type?: 'daily'|'lifetime'
     *     }|null,
     *     facebook_ads?: array{
     *         objective: 'awareness'|'traffic'|'engagement'|'leads'|'app_promotion'|'sales',
     *         special_ad_categories?: list<string>,
     *         spend_cap?: int|float|null
     *     },
     *     google_adwords?: array{
     *         type: 'demand_gen'|'performance_max',
     *         bidding?: array{
     *             strategy?: 'maximize_conversions'|'maximize_conversion_value',
     *             target_cpa?: int|float,
     *             target_roas?: int|float
     *         }
     *     },
     *     tiktok_ads?: array{
     *         objective: 'traffic'|'reach'|'video_views'
     *     },
     *     chatgpt_ads?: array{
     *         objective: 'traffic'|'reach',
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         countries?: list<string>,
     *         location_ids?: list<string>,
     *         platforms?: list<'ios_app'|'android_app'|'web'|'desktop_web'|'ios_web'|'android_web'>
     *     },
     *     pinterest_ads?: array{
     *         objective: 'traffic'|'reach'|'video_views',
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         adsets_count?: int|null,
     *         facebook_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             bid_strategy?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             objective?: string|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             location_ids?: list<string>,
     *             platforms?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             spend_cap?: int|float|null,
     *             native_status?: string|null,
     *             schedule_start?: string|null,
     *             schedule_end?: string|null,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             objective?: string|null,
     *             campaign_budget_optimization?: bool,
     *             spend_cap?: int|float|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             secondary_status?: string|null
     *         }
     *     }
     * } CreateAdsCampaignResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createAdsCampaign(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/campaigns', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * A campaign
     *
     * From the Connect database by default; with `source=external`, live. With `source=connect`, an
     * object Connect does not store responds 404.
     *
     * GET /ads/campaigns/{id}
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         adsets_count?: int|null,
     *         facebook_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             bid_strategy?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             objective?: string|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             location_ids?: list<string>,
     *             platforms?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             spend_cap?: int|float|null,
     *             native_status?: string|null,
     *             schedule_start?: string|null,
     *             schedule_end?: string|null,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             objective?: string|null,
     *             campaign_budget_optimization?: bool,
     *             spend_cap?: int|float|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             secondary_status?: string|null
     *         }
     *     }
     * } GetAdsCampaignResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getAdsCampaign(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/campaigns/{id}', 'query' => ['customer_integration', 'source', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Updates a campaign
     *
     * Works for any campaign in the account. One created outside Connect enters the database on this
     * write (`origin: imported`). Budget on an ABO campaign responds `409 budget_level_mismatch`.
     *
     * PATCH /ads/campaigns/{id}
     *
     * @param array{
     *     customer_integration: string,
     *     name?: string,
     *     status?: 'active'|'paused',
     *     budget?: array{
     *         amount: int|float,
     *         type?: 'daily'|'lifetime'
     *     }|null,
     *     facebook_ads?: array{
     *         spend_cap?: int|float|null
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         adsets_count?: int|null,
     *         facebook_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             bid_strategy?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             objective?: string|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             location_ids?: list<string>,
     *             platforms?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             spend_cap?: int|float|null,
     *             native_status?: string|null,
     *             schedule_start?: string|null,
     *             schedule_end?: string|null,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             objective?: string|null,
     *             campaign_budget_optimization?: bool,
     *             spend_cap?: int|float|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             secondary_status?: string|null
     *         }
     *     }
     * } UpdateAdsCampaignResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateAdsCampaign(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PATCH', 'path' => '/ads/campaigns/{id}', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'optional', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Deletes a campaign
     *
     * Takes its ad sets and ads with it, in the integration and in the Connect database.
     *
     * DELETE /ads/campaigns/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         deleted?: bool
     *     }
     * } AdsDeleted.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteAdsCampaign(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/ads/campaigns/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => 'optional', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Duplicates a campaign
     *
     * Copies the campaign **without** its ad sets and ads: the copy keeps the objective, budget level
     * (CBO/ABO) and special categories, and gets the requested name. It is created paused; `status:
     * active` activates it once it exists.
     *
     * POST /ads/campaigns/{id}/duplicate
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     status?: 'paused'|'active',
     *     budget?: array{
     *         amount: int|float,
     *         type?: 'daily'|'lifetime'
     *     }|null
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         adsets_count?: int|null,
     *         facebook_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             bid_strategy?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             objective?: string|null,
     *             spend_cap?: int|float|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             objective?: string|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             location_ids?: list<string>,
     *             platforms?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             spend_cap?: int|float|null,
     *             native_status?: string|null,
     *             schedule_start?: string|null,
     *             schedule_end?: string|null,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             objective?: string|null,
     *             campaign_budget_optimization?: bool,
     *             spend_cap?: int|float|null,
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             secondary_status?: string|null
     *         }
     *     }
     * } DuplicateCampaignResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function duplicateCampaign(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/campaigns/{id}/duplicate', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Duplicates an ad set
     *
     * Copies the ad set **without** its ads, into the `campaign_id` campaign (or into its own
     * campaign, without it). Audience, placements, optimization and promoted object come from the
     * source; name, budget and schedule can change. It is created paused; `status: active` activates
     * it once it exists.
     *
     * POST /ads/adsets/{id}/duplicate
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     status?: 'paused'|'active',
     *     campaign_id?: string,
     *     budget?: array{
     *         amount: int|float,
     *         type?: 'daily'|'lifetime'
     *     }|null,
     *     schedule?: array{
     *         start?: string|null,
     *         end?: string|null
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }
     * } DuplicateAdsetResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function duplicateAdset(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/adsets/{id}/duplicate', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Lists ad sets
     *
     * Reads from the Connect database by default (`source=connect`): what Connect created or has
     * already written in this account, like `GET /posts`. With `source=external`, reads the account
     * live.
     *
     * GET /ads/adsets
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     status?: 'active'|'paused',
     *     campaign_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }>,
     *     links: array{
     *         first?: string|null,
     *         last?: string|null,
     *         prev?: string|null,
     *         next?: string|null
     *     },
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page?: int,
     *         links?: list<array{
     *             url?: string|null,
     *             label?: string,
     *             active?: bool
     *         }>,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total?: int
     *     }
     * } ListAdsAdsetsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsAdsets(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/adsets', 'query' => ['customer_integration', 'source', 'effective_status', 'status', 'campaign_id', 'include_deleted', 'page', 'per_page', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listAdsAdsets()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     status?: 'active'|'paused',
     *     campaign_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id?: string,
     *     uuid?: string|null,
     *     customer_uuid?: string|null,
     *     customer_integration_uuid?: string|null,
     *     origin?: 'created'|'imported'|null,
     *     synced_at?: string|null,
     *     deleted_at?: string|null,
     *     campaign_id?: string|null,
     *     name?: string|null,
     *     status?: 'active'|'paused'|null,
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *     issues?: list<array{
     *         code: string|null,
     *         message: string|null
     *     }>|null,
     *     budget?: array{
     *         amount?: int|float,
     *         type?: 'daily'|'lifetime',
     *         level?: 'campaign'|'adset',
     *         currency?: string|null
     *     }|null,
     *     schedule?: array{
     *         start?: string|null,
     *         end?: string|null
     *     }|null,
     *     targeting?: array{
     *         countries?: list<string>,
     *         age_min?: int|null,
     *         age_max?: int|null,
     *         genders?: list<string>
     *     }|null,
     *     facebook_ads?: array{
     *         optimization_goal?: string|null,
     *         billing_event?: string|null,
     *         bid_strategy?: string|null,
     *         bid_amount?: int|float|null,
     *         daily_min_spend_target?: int|float|null,
     *         daily_spend_cap?: int|float|null,
     *         lifetime_min_spend_target?: int|float|null,
     *         lifetime_spend_cap?: int|float|null,
     *         placements?: array<string, mixed>|null,
     *         targeting?: array{
     *             interests?: list<mixed>,
     *             custom_audiences?: list<mixed>,
     *             excluded_custom_audiences?: list<mixed>,
     *             advantage_audience?: bool|null,
     *             raw?: array<string, mixed>
     *         }|null
     *     },
     *     created_at?: string|null,
     *     updated_at?: string|null,
     *     google_adwords?: array{
     *         type?: 'demand_gen'|'performance_max'|null
     *     },
     *     tiktok_ads?: array{
     *         optimization_goal?: string|null,
     *         bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *         bid_amount?: int|float|null,
     *         frequency?: array{
     *             impressions?: int,
     *             days?: int
     *         }|null,
     *         audience_ids?: list<string>,
     *         excluded_audience_ids?: list<string>,
     *         placements?: list<string>,
     *         location_ids?: list<string>,
     *         secondary_status?: string|null
     *     },
     *     chatgpt_ads?: array{
     *         bid_strategy?: string|null,
     *         bid_amount?: int|float|null,
     *         billing_event?: string|null,
     *         context_hints?: list<string>
     *     },
     *     linkedin_ads?: array{
     *         organization_id?: string|null,
     *         objective?: string|null,
     *         campaign_type?: string|null,
     *         ad_format?: string|null,
     *         native_status?: string|null,
     *         cost_type?: string|null,
     *         optimization_goal?: string|null,
     *         bid_amount?: int|float|null,
     *         location_ids?: list<string>,
     *         excluded_location_ids?: list<string>,
     *         locale?: array{
     *             country?: string|null,
     *             language?: string|null
     *         }|null,
     *         political_intent?: string|null,
     *         audience_expansion?: bool,
     *         audience_network?: bool,
     *         serving_statuses?: list<string>
     *     },
     *     pinterest_ads?: array{
     *         bid_strategy?: 'automatic'|'max_bid'|null,
     *         bid_amount?: int|float|null,
     *         placement_group?: 'all'|'search'|'browse'|'other'|null,
     *         regions?: list<string>,
     *         locales?: list<string>,
     *         interest_ids?: list<string>,
     *         audience_ids?: list<string>,
     *         excluded_audience_ids?: list<string>,
     *         secondary_status?: string|null
     *     }
     * }> AdsAdset items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsAdsetsAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listAdsAdsets([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Creates an ad set
     *
     * In an existing campaign. Created **paused** without `status`. Budget on an ad set of a CBO
     * campaign responds `409 budget_level_mismatch`.
     *
     * POST /ads/adsets
     *
     * @param array{
     *     customer_integration: string,
     *     campaign_id: string,
     *     name: string,
     *     status?: 'active'|'paused',
     *     budget?: array{
     *         amount: int|float,
     *         type?: 'daily'|'lifetime'
     *     }|null,
     *     schedule?: array{
     *         start?: string|null,
     *         end?: string|null
     *     },
     *     targeting?: array{
     *         countries?: list<string>,
     *         age_min?: int|null,
     *         age_max?: int|null,
     *         genders?: list<'all'|'male'|'female'>
     *     },
     *     facebook_ads?: array{
     *         optimization_goal: string,
     *         billing_event: string,
     *         bid_strategy?: 'lowest_cost'|'bid_cap'|'cost_cap',
     *         bid_amount?: int|float,
     *         daily_min_spend_target?: int|float|null,
     *         daily_spend_cap?: int|float|null,
     *         lifetime_min_spend_target?: int|float|null,
     *         lifetime_spend_cap?: int|float|null,
     *         placements?: array{
     *             publisher_platforms?: list<string>,
     *             facebook_positions?: list<string>,
     *             instagram_positions?: list<string>
     *         },
     *         targeting?: array{
     *             interests?: list<mixed>,
     *             custom_audiences?: list<mixed>,
     *             excluded_custom_audiences?: list<mixed>,
     *             advantage_audience?: bool|null,
     *             raw?: array<string, mixed>
     *         },
     *         promoted_object?: array<string, mixed>,
     *         destination_type?: string,
     *         attribution_spec?: list<mixed>
     *     },
     *     tiktok_ads?: array{
     *         location_ids?: list<string>,
     *         audience_ids?: list<string>,
     *         excluded_audience_ids?: list<string>,
     *         optimization_goal?: 'click'|'landing_page_view'|'reach'|'engaged_view'|'engaged_view_15s',
     *         bid_strategy?: 'lowest_cost'|'cost_cap',
     *         bid_amount?: int|float,
     *         frequency?: array{
     *             impressions: int,
     *             days: int
     *         }
     *     },
     *     chatgpt_ads?: array{
     *         bid_strategy?: 'fixed_bid'|'maximize_clicks',
     *         bid_amount?: int|float,
     *         context_hints?: list<string>
     *     },
     *     linkedin_ads?: array{
     *         objective?: 'traffic'|'reach'|'engagement'|'video_views',
     *         ad_format?: 'image'|'video',
     *         organization_id: string,
     *         location_ids: list<string>,
     *         excluded_location_ids?: list<string>,
     *         locale: array{
     *             country: string,
     *             language: string
     *         },
     *         interface_locales?: list<string>,
     *         cost_type?: 'cpc'|'cpm'|'cpv',
     *         optimization_goal?: 'manual'|'max_clicks'|'max_impressions'|'max_video_views',
     *         bid_amount?: int|float,
     *         political_intent: 'not_political'|'political'|'not_declared',
     *         audience_expansion?: bool,
     *         audience_network?: bool
     *     },
     *     pinterest_ads?: array{
     *         regions?: list<string>,
     *         locales?: list<string>,
     *         interest_ids?: list<string>,
     *         audience_ids?: list<string>,
     *         excluded_audience_ids?: list<string>,
     *         bid_strategy?: 'automatic'|'max_bid',
     *         bid_amount?: int|float,
     *         placement_group?: 'all'|'search'|'browse'|'other'
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }
     * } CreateAdsAdsetResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createAdsAdset(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/adsets', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * An ad set
     *
     * From the Connect database by default; with `source=external`, live. With `source=connect`, an
     * object Connect does not store responds 404.
     *
     * GET /ads/adsets/{id}
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }
     * } GetAdsAdsetResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getAdsAdset(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/adsets/{id}', 'query' => ['customer_integration', 'source', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Updates an ad set
     *
     * Works for any ad set in the account. Budget on an ad set of a CBO campaign responds `409
     * budget_level_mismatch`.
     *
     * PATCH /ads/adsets/{id}
     *
     * @param array{
     *     customer_integration: string,
     *     chatgpt_ads?: array{
     *         bid_strategy?: 'fixed_bid'|'maximize_clicks',
     *         bid_amount?: int|float
     *     },
     *     name?: string,
     *     status?: 'active'|'paused',
     *     budget?: array{
     *         amount: int|float,
     *         type?: 'daily'|'lifetime'
     *     }|null,
     *     schedule?: array{
     *         start?: string|null,
     *         end?: string|null
     *     },
     *     targeting?: array{
     *         countries?: list<string>,
     *         age_min?: int|null,
     *         age_max?: int|null,
     *         genders?: list<'all'|'male'|'female'>
     *     },
     *     facebook_ads?: array{
     *         optimization_goal?: string,
     *         billing_event?: string,
     *         bid_strategy?: 'lowest_cost'|'bid_cap'|'cost_cap',
     *         bid_amount?: int|float,
     *         daily_min_spend_target?: int|float|null,
     *         daily_spend_cap?: int|float|null,
     *         lifetime_min_spend_target?: int|float|null,
     *         lifetime_spend_cap?: int|float|null,
     *         placements?: array{
     *             publisher_platforms?: list<string>,
     *             facebook_positions?: list<string>,
     *             instagram_positions?: list<string>
     *         },
     *         targeting?: array{
     *             interests?: list<mixed>,
     *             custom_audiences?: list<mixed>,
     *             excluded_custom_audiences?: list<mixed>,
     *             advantage_audience?: bool|null,
     *             raw?: array<string, mixed>
     *         }
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }
     * } UpdateAdsAdsetResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateAdsAdset(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PATCH', 'path' => '/ads/adsets/{id}', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'optional', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Deletes an ad set
     *
     * Takes its ads with it.
     *
     * DELETE /ads/adsets/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         deleted?: bool
     *     }
     * } AdsDeleted.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteAdsAdset(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/ads/adsets/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => 'optional', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Lists ads
     *
     * Reads from the Connect database by default (`source=connect`): what Connect created or has
     * already written in this account, like `GET /posts`. With `source=external`, reads the account
     * live.
     *
     * GET /ads
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     status?: 'active'|'paused',
     *     campaign_id?: string,
     *     adset_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }>,
     *     links: array{
     *         first?: string|null,
     *         last?: string|null,
     *         prev?: string|null,
     *         next?: string|null
     *     },
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page?: int,
     *         links?: list<array{
     *             url?: string|null,
     *             label?: string,
     *             active?: bool
     *         }>,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total?: int
     *     }
     * } ListAdsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAds(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads', 'query' => ['customer_integration', 'source', 'effective_status', 'status', 'campaign_id', 'adset_id', 'include_deleted', 'page', 'per_page', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listAds()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info',
     *     status?: 'active'|'paused',
     *     campaign_id?: string,
     *     adset_id?: string,
     *     include_deleted?: bool,
     *     page?: int,
     *     per_page?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id?: string,
     *     uuid?: string|null,
     *     customer_uuid?: string|null,
     *     customer_integration_uuid?: string|null,
     *     origin?: 'created'|'imported'|null,
     *     synced_at?: string|null,
     *     deleted_at?: string|null,
     *     campaign_id?: string|null,
     *     adset_id?: string|null,
     *     name?: string|null,
     *     status?: 'active'|'paused'|null,
     *     effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *     issues?: list<array{
     *         code: string|null,
     *         message: string|null
     *     }>|null,
     *     format?: 'image'|'video'|'post'|null,
     *     headline?: string|null,
     *     body?: string|null,
     *     description?: string|null,
     *     link_url?: string|null,
     *     call_to_action?: string|null,
     *     thumbnail_url?: string|null,
     *     facebook_ads?: array{
     *         creative_id?: string|null,
     *         page_id?: string|null,
     *         instagram_account_id?: string|null,
     *         post_id?: string|null
     *     },
     *     created_at?: string|null,
     *     updated_at?: string|null,
     *     google_adwords?: array{
     *         approval_status?: string|null
     *     },
     *     tiktok_ads?: array{
     *         identity_id?: string|null,
     *         identity_type?: string|null,
     *         video_id?: string|null,
     *         cover_image_id?: string|null,
     *         secondary_status?: string|null
     *     },
     *     chatgpt_ads?: array{
     *         file_id?: string|null,
     *         review_status?: 'in_review'|'rejected'|'approved'|null
     *     },
     *     linkedin_ads?: array{
     *         native_status?: string|null,
     *         review_status?: string|null,
     *         is_serving?: bool,
     *         serving_hold_reasons?: list<string>,
     *         image_urn?: string|null,
     *         video_urn?: string|null
     *     },
     *     pinterest_ads?: array{
     *         pin_id?: string|null,
     *         secondary_status?: string|null
     *     }
     * }> AdsAd items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listAds([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Creates an ad and the tree above it
     *
     * A single shape: each level uses an existing one (`{"id": …}`) or describes what will be created.
     *
     * POST /ads
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     status?: 'active'|'paused',
     *     campaign?: array{
     *         id: string
     *     }|array{
     *         name?: string,
     *         budget?: array{
     *             amount: int|float,
     *             type?: 'daily'|'lifetime'
     *         }|null,
     *         facebook_ads?: array{
     *             objective: 'awareness'|'traffic'|'engagement'|'leads'|'app_promotion'|'sales',
     *             special_ad_categories?: list<string>,
     *             spend_cap?: int|float|null
     *         },
     *         google_adwords?: array{
     *             type: 'demand_gen'|'performance_max',
     *             bidding?: array{
     *                 strategy?: 'maximize_conversions'|'maximize_conversion_value',
     *                 target_cpa?: int|float,
     *                 target_roas?: int|float
     *             }
     *         },
     *         tiktok_ads?: array{
     *             objective: 'traffic'|'reach'|'video_views'
     *         },
     *         chatgpt_ads?: array{
     *             objective: 'traffic'|'reach',
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             countries?: list<string>,
     *             location_ids?: list<string>,
     *             platforms?: list<'ios_app'|'android_app'|'web'|'desktop_web'|'ios_web'|'android_web'>
     *         },
     *         pinterest_ads?: array{
     *             objective: 'traffic'|'reach'|'video_views',
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             }
     *         }
     *     },
     *     adset: array{
     *         id: string
     *     }|array{
     *         name?: string,
     *         budget?: array{
     *             amount: int|float,
     *             type?: 'daily'|'lifetime'
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<'all'|'male'|'female'>
     *         },
     *         facebook_ads?: array{
     *             optimization_goal: string,
     *             billing_event: string,
     *             bid_strategy?: 'lowest_cost'|'bid_cap'|'cost_cap',
     *             bid_amount?: int|float,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array{
     *                 publisher_platforms?: list<string>,
     *                 facebook_positions?: list<string>,
     *                 instagram_positions?: list<string>
     *             },
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             },
     *             promoted_object?: array<string, mixed>,
     *             destination_type?: string,
     *             attribution_spec?: list<mixed>
     *         },
     *         tiktok_ads?: array{
     *             location_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             optimization_goal?: 'click'|'landing_page_view'|'reach'|'engaged_view'|'engaged_view_15s',
     *             bid_strategy?: 'lowest_cost'|'cost_cap',
     *             bid_amount?: int|float,
     *             frequency?: array{
     *                 impressions: int,
     *                 days: int
     *             }
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: 'fixed_bid'|'maximize_clicks',
     *             bid_amount?: int|float,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             objective?: 'traffic'|'reach'|'engagement'|'video_views',
     *             ad_format?: 'image'|'video',
     *             organization_id: string,
     *             location_ids: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale: array{
     *                 country: string,
     *                 language: string
     *             },
     *             interface_locales?: list<string>,
     *             cost_type?: 'cpc'|'cpm'|'cpv',
     *             optimization_goal?: 'manual'|'max_clicks'|'max_impressions'|'max_video_views',
     *             bid_amount?: int|float,
     *             political_intent: 'not_political'|'political'|'not_declared',
     *             audience_expansion?: bool,
     *             audience_network?: bool
     *         },
     *         pinterest_ads?: array{
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             bid_strategy?: 'automatic'|'max_bid',
     *             bid_amount?: int|float,
     *             placement_group?: 'all'|'search'|'browse'|'other'
     *         }
     *     },
     *     ad: array{
     *         format: 'image'|'video',
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         bodies?: list<string>,
     *         titles?: list<string>,
     *         descriptions?: list<string>,
     *         link_url: string,
     *         call_to_action?: string,
     *         media: list<array{
     *             type: 'image'|'video',
     *             url?: string,
     *             hash?: string,
     *             id?: string,
     *             thumbnail_url?: string,
     *             placements?: list<'feed'|'story'>
     *         }>,
     *         facebook_ads: array{
     *             page_id: string,
     *             instagram_account_id?: string,
     *             url_tags?: string,
     *             tracking_specs?: list<mixed>
     *         }
     *     }|array{
     *         format: 'image'|'video',
     *         titles: list<string>,
     *         descriptions: list<string>,
     *         link_url: string,
     *         google_adwords?: array{
     *             long_headlines?: list<string>,
     *             business_name?: string,
     *             images?: list<array{
     *                 field: 'marketing'|'square'|'portrait'|'logo'|'landscape_logo',
     *                 asset_id: string
     *             }>,
     *             video_asset_ids?: list<string>,
     *             logo_asset_ids?: list<string>
     *         }
     *     }|array{
     *         format: 'video',
     *         body: string,
     *         link_url: string,
     *         call_to_action: 'learn_more'|'shop_now'|'sign_up'|'subscribe'|'download'|'book_now'|'contact_us'|'get_quote'|'apply_now'|'order_now'|'call_now'|'watch_more'|'send_message',
     *         tiktok_ads: array{
     *             identity_id: string,
     *             identity_type: 'tt_user'|'bc_auth_tt'|'customized_user',
     *             video_id: string,
     *             cover_image_id: string
     *         }
     *     }|array{
     *         format: 'image',
     *         headline: string,
     *         body: string,
     *         link_url: string,
     *         chatgpt_ads: array{
     *             file_id: string
     *         }
     *     }|array{
     *         format: 'image'|'video',
     *         body: string,
     *         link_url?: string,
     *         call_to_action?: 'learn_more'|'sign_up'|'download'|'register'|'request_demo'|'apply'|'subscribe'|'shop_now'|'buy_now'|'see_more'|'join'|'attend'|'get_quote',
     *         linkedin_ads: array{
     *             image_urn?: string,
     *             video_urn?: string,
     *             alt_text?: string
     *         }
     *     }|array{
     *         format: 'image'|'video',
     *         link_url: string,
     *         call_to_action?: 'learn_more'|'shop_now'|'sign_up'|'subscribe'|'download'|'book_now'|'contact_us'|'get_quote'|'apply_now'|'order_now'|'buy_now'|'get_offer'|'visit_site'|'request_demo'|'register_now'|'watch_now'|'read_more',
     *         pinterest_ads: array{
     *             pin_id?: string,
     *             video_id?: string,
     *             cover_image_url?: string,
     *             cover_frame_time?: int,
     *             title?: string,
     *             description?: string
     *         }
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }|array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         budget?: array{
     *             amount?: int|float,
     *             type?: 'daily'|'lifetime',
     *             level?: 'campaign'|'adset',
     *             currency?: string|null
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         }|null,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<string>
     *         }|null,
     *         facebook_ads?: array{
     *             optimization_goal?: string|null,
     *             billing_event?: string|null,
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array<string, mixed>|null,
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             }|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             type?: 'demand_gen'|'performance_max'|null
     *         },
     *         tiktok_ads?: array{
     *             optimization_goal?: string|null,
     *             bid_strategy?: 'lowest_cost'|'cost_cap'|null,
     *             bid_amount?: int|float|null,
     *             frequency?: array{
     *                 impressions?: int,
     *                 days?: int
     *             }|null,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             placements?: list<string>,
     *             location_ids?: list<string>,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: string|null,
     *             bid_amount?: int|float|null,
     *             billing_event?: string|null,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             organization_id?: string|null,
     *             objective?: string|null,
     *             campaign_type?: string|null,
     *             ad_format?: string|null,
     *             native_status?: string|null,
     *             cost_type?: string|null,
     *             optimization_goal?: string|null,
     *             bid_amount?: int|float|null,
     *             location_ids?: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale?: array{
     *                 country?: string|null,
     *                 language?: string|null
     *             }|null,
     *             political_intent?: string|null,
     *             audience_expansion?: bool,
     *             audience_network?: bool,
     *             serving_statuses?: list<string>
     *         },
     *         pinterest_ads?: array{
     *             bid_strategy?: 'automatic'|'max_bid'|null,
     *             bid_amount?: int|float|null,
     *             placement_group?: 'all'|'search'|'browse'|'other'|null,
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             secondary_status?: string|null
     *         }
     *     }
     * } CreateAdsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createAds(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Boosts a post
     *
     * The same tree as `POST /ads`, with an ad that promotes an existing post. The creative comes from
     * the post.
     *
     * POST /ads/boost
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     status?: 'active'|'paused',
     *     campaign?: array{
     *         id: string
     *     }|array{
     *         name?: string,
     *         budget?: array{
     *             amount: int|float,
     *             type?: 'daily'|'lifetime'
     *         }|null,
     *         facebook_ads?: array{
     *             objective: 'awareness'|'traffic'|'engagement'|'leads'|'app_promotion'|'sales',
     *             special_ad_categories?: list<string>,
     *             spend_cap?: int|float|null
     *         }
     *     },
     *     adset: array{
     *         id: string
     *     }|array{
     *         name?: string,
     *         budget?: array{
     *             amount: int|float,
     *             type?: 'daily'|'lifetime'
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<'all'|'male'|'female'>
     *         },
     *         facebook_ads?: array{
     *             optimization_goal: string,
     *             billing_event: string,
     *             bid_strategy?: 'lowest_cost'|'bid_cap'|'cost_cap',
     *             bid_amount?: int|float,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array{
     *                 publisher_platforms?: list<string>,
     *                 facebook_positions?: list<string>,
     *                 instagram_positions?: list<string>
     *             },
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             },
     *             promoted_object?: array<string, mixed>,
     *             destination_type?: string,
     *             attribution_spec?: list<mixed>
     *         }
     *     },
     *     ad: array{
     *         post_id: string,
     *         link_url?: string,
     *         call_to_action?: string,
     *         facebook_ads: array{
     *             instagram_account_id: string,
     *             page_id?: string,
     *             url_tags?: string,
     *             tracking_specs?: list<mixed>
     *         }
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }
     * } BoostAdsPostResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function boostAdsPost(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/boost', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Validates the tree without creating anything
     *
     * The same body as `POST /ads`. The integration validates each level; those that depend on a
     * parent that doesn't exist yet come back `skipped`. Does not record an operation and does not
     * need an `Idempotency-Key`.
     *
     * POST /ads/validate
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     status?: 'active'|'paused',
     *     campaign?: array{
     *         id: string
     *     }|array{
     *         name?: string,
     *         budget?: array{
     *             amount: int|float,
     *             type?: 'daily'|'lifetime'
     *         }|null,
     *         facebook_ads?: array{
     *             objective: 'awareness'|'traffic'|'engagement'|'leads'|'app_promotion'|'sales',
     *             special_ad_categories?: list<string>,
     *             spend_cap?: int|float|null
     *         },
     *         google_adwords?: array{
     *             type: 'demand_gen'|'performance_max',
     *             bidding?: array{
     *                 strategy?: 'maximize_conversions'|'maximize_conversion_value',
     *                 target_cpa?: int|float,
     *                 target_roas?: int|float
     *             }
     *         },
     *         tiktok_ads?: array{
     *             objective: 'traffic'|'reach'|'video_views'
     *         },
     *         chatgpt_ads?: array{
     *             objective: 'traffic'|'reach',
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             },
     *             countries?: list<string>,
     *             location_ids?: list<string>,
     *             platforms?: list<'ios_app'|'android_app'|'web'|'desktop_web'|'ios_web'|'android_web'>
     *         },
     *         pinterest_ads?: array{
     *             objective: 'traffic'|'reach'|'video_views',
     *             schedule?: array{
     *                 start?: string|null,
     *                 end?: string|null
     *             }
     *         }
     *     },
     *     adset: array{
     *         id: string
     *     }|array{
     *         name?: string,
     *         budget?: array{
     *             amount: int|float,
     *             type?: 'daily'|'lifetime'
     *         }|null,
     *         schedule?: array{
     *             start?: string|null,
     *             end?: string|null
     *         },
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int|null,
     *             age_max?: int|null,
     *             genders?: list<'all'|'male'|'female'>
     *         },
     *         facebook_ads?: array{
     *             optimization_goal: string,
     *             billing_event: string,
     *             bid_strategy?: 'lowest_cost'|'bid_cap'|'cost_cap',
     *             bid_amount?: int|float,
     *             daily_min_spend_target?: int|float|null,
     *             daily_spend_cap?: int|float|null,
     *             lifetime_min_spend_target?: int|float|null,
     *             lifetime_spend_cap?: int|float|null,
     *             placements?: array{
     *                 publisher_platforms?: list<string>,
     *                 facebook_positions?: list<string>,
     *                 instagram_positions?: list<string>
     *             },
     *             targeting?: array{
     *                 interests?: list<mixed>,
     *                 custom_audiences?: list<mixed>,
     *                 excluded_custom_audiences?: list<mixed>,
     *                 advantage_audience?: bool|null,
     *                 raw?: array<string, mixed>
     *             },
     *             promoted_object?: array<string, mixed>,
     *             destination_type?: string,
     *             attribution_spec?: list<mixed>
     *         },
     *         tiktok_ads?: array{
     *             location_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             optimization_goal?: 'click'|'landing_page_view'|'reach'|'engaged_view'|'engaged_view_15s',
     *             bid_strategy?: 'lowest_cost'|'cost_cap',
     *             bid_amount?: int|float,
     *             frequency?: array{
     *                 impressions: int,
     *                 days: int
     *             }
     *         },
     *         chatgpt_ads?: array{
     *             bid_strategy?: 'fixed_bid'|'maximize_clicks',
     *             bid_amount?: int|float,
     *             context_hints?: list<string>
     *         },
     *         linkedin_ads?: array{
     *             objective?: 'traffic'|'reach'|'engagement'|'video_views',
     *             ad_format?: 'image'|'video',
     *             organization_id: string,
     *             location_ids: list<string>,
     *             excluded_location_ids?: list<string>,
     *             locale: array{
     *                 country: string,
     *                 language: string
     *             },
     *             interface_locales?: list<string>,
     *             cost_type?: 'cpc'|'cpm'|'cpv',
     *             optimization_goal?: 'manual'|'max_clicks'|'max_impressions'|'max_video_views',
     *             bid_amount?: int|float,
     *             political_intent: 'not_political'|'political'|'not_declared',
     *             audience_expansion?: bool,
     *             audience_network?: bool
     *         },
     *         pinterest_ads?: array{
     *             regions?: list<string>,
     *             locales?: list<string>,
     *             interest_ids?: list<string>,
     *             audience_ids?: list<string>,
     *             excluded_audience_ids?: list<string>,
     *             bid_strategy?: 'automatic'|'max_bid',
     *             bid_amount?: int|float,
     *             placement_group?: 'all'|'search'|'browse'|'other'
     *         }
     *     },
     *     ad: array{
     *         format: 'image'|'video',
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         bodies?: list<string>,
     *         titles?: list<string>,
     *         descriptions?: list<string>,
     *         link_url: string,
     *         call_to_action?: string,
     *         media: list<array{
     *             type: 'image'|'video',
     *             url?: string,
     *             hash?: string,
     *             id?: string,
     *             thumbnail_url?: string,
     *             placements?: list<'feed'|'story'>
     *         }>,
     *         facebook_ads: array{
     *             page_id: string,
     *             instagram_account_id?: string,
     *             url_tags?: string,
     *             tracking_specs?: list<mixed>
     *         }
     *     }|array{
     *         format: 'image'|'video',
     *         titles: list<string>,
     *         descriptions: list<string>,
     *         link_url: string,
     *         google_adwords?: array{
     *             long_headlines?: list<string>,
     *             business_name?: string,
     *             images?: list<array{
     *                 field: 'marketing'|'square'|'portrait'|'logo'|'landscape_logo',
     *                 asset_id: string
     *             }>,
     *             video_asset_ids?: list<string>,
     *             logo_asset_ids?: list<string>
     *         }
     *     }|array{
     *         format: 'video',
     *         body: string,
     *         link_url: string,
     *         call_to_action: 'learn_more'|'shop_now'|'sign_up'|'subscribe'|'download'|'book_now'|'contact_us'|'get_quote'|'apply_now'|'order_now'|'call_now'|'watch_more'|'send_message',
     *         tiktok_ads: array{
     *             identity_id: string,
     *             identity_type: 'tt_user'|'bc_auth_tt'|'customized_user',
     *             video_id: string,
     *             cover_image_id: string
     *         }
     *     }|array{
     *         format: 'image',
     *         headline: string,
     *         body: string,
     *         link_url: string,
     *         chatgpt_ads: array{
     *             file_id: string
     *         }
     *     }|array{
     *         format: 'image'|'video',
     *         body: string,
     *         link_url?: string,
     *         call_to_action?: 'learn_more'|'sign_up'|'download'|'register'|'request_demo'|'apply'|'subscribe'|'shop_now'|'buy_now'|'see_more'|'join'|'attend'|'get_quote',
     *         linkedin_ads: array{
     *             image_urn?: string,
     *             video_urn?: string,
     *             alt_text?: string
     *         }
     *     }|array{
     *         format: 'image'|'video',
     *         link_url: string,
     *         call_to_action?: 'learn_more'|'shop_now'|'sign_up'|'subscribe'|'download'|'book_now'|'contact_us'|'get_quote'|'apply_now'|'order_now'|'buy_now'|'get_offer'|'visit_site'|'request_demo'|'register_now'|'watch_now'|'read_more',
     *         pinterest_ads: array{
     *             pin_id?: string,
     *             video_id?: string,
     *             cover_image_url?: string,
     *             cover_frame_time?: int,
     *             title?: string,
     *             description?: string
     *         }
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         results?: list<array{
     *             level?: 'campaign'|'adset'|'ad',
     *             status?: 'validated'|'skipped'
     *         }>,
     *         integration_dry_run?: bool
     *     }
     * } AdsValidation.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function validateAds(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/validate', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * An ad
     *
     * From the Connect database by default; with `source=external`, live. With `source=connect`, an
     * object Connect does not store responds 404.
     *
     * GET /ads/{id}
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'connect'|'external',
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }
     * } GetAdResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getAd(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/{id}', 'query' => ['customer_integration', 'source', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Updates an ad
     *
     * Name, status, and texts. A boosted ad cannot swap its creative
     * (`boosted_creative_not_replaceable`), nor can an ad with text variations or a feed and story
     * version (`asset_feed_creative_not_replaceable`).
     *
     * PATCH /ads/{id}
     *
     * @param array{
     *     customer_integration: string,
     *     name?: string,
     *     status?: 'active'|'paused',
     *     headline?: string|null,
     *     body?: string,
     *     description?: string|null,
     *     link_url?: string,
     *     call_to_action?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }
     * } UpdateAdResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateAd(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PATCH', 'path' => '/ads/{id}', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'optional', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Deletes an ad
     *
     * The ad set and campaign remain.
     *
     * DELETE /ads/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         deleted?: bool
     *     }
     * } AdsDeleted.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteAd(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/ads/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => 'optional', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Duplicates an ad
     *
     * The copy is always created paused, in the same ad set.
     *
     * POST /ads/{id}/duplicate
     *
     * @param array{customer_integration: string, name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         uuid?: string|null,
     *         customer_uuid?: string|null,
     *         customer_integration_uuid?: string|null,
     *         origin?: 'created'|'imported'|null,
     *         synced_at?: string|null,
     *         deleted_at?: string|null,
     *         campaign_id?: string|null,
     *         adset_id?: string|null,
     *         name?: string|null,
     *         status?: 'active'|'paused'|null,
     *         effective_status?: 'active'|'paused'|'deleted'|'archived'|'in_process'|'with_issues'|'campaign_paused'|'adset_paused'|'disapproved'|'pending_review'|'preapproved'|'pending_billing_info'|null,
     *         issues?: list<array{
     *             code: string|null,
     *             message: string|null
     *         }>|null,
     *         format?: 'image'|'video'|'post'|null,
     *         headline?: string|null,
     *         body?: string|null,
     *         description?: string|null,
     *         link_url?: string|null,
     *         call_to_action?: string|null,
     *         thumbnail_url?: string|null,
     *         facebook_ads?: array{
     *             creative_id?: string|null,
     *             page_id?: string|null,
     *             instagram_account_id?: string|null,
     *             post_id?: string|null
     *         },
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         google_adwords?: array{
     *             approval_status?: string|null
     *         },
     *         tiktok_ads?: array{
     *             identity_id?: string|null,
     *             identity_type?: string|null,
     *             video_id?: string|null,
     *             cover_image_id?: string|null,
     *             secondary_status?: string|null
     *         },
     *         chatgpt_ads?: array{
     *             file_id?: string|null,
     *             review_status?: 'in_review'|'rejected'|'approved'|null
     *         },
     *         linkedin_ads?: array{
     *             native_status?: string|null,
     *             review_status?: string|null,
     *             is_serving?: bool,
     *             serving_hold_reasons?: list<string>,
     *             image_urn?: string|null,
     *             video_urn?: string|null
     *         },
     *         pinterest_ads?: array{
     *             pin_id?: string|null,
     *             secondary_status?: string|null
     *         }
     *     }
     * } DuplicateAdResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function duplicateAd(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/{id}/duplicate', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * The pages the connection manages
     *
     * Each page includes the Instagram account linked to it, which is what an ad needs to publish
     * through both.
     *
     * GET /ads/facebook_ads/pages
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         name?: string|null,
     *         picture_url?: string|null,
     *         can_post?: bool,
     *         instagram_account_id?: string|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsPagesResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsPages(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/pages', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The ad account's Instagram accounts
     *
     * The accounts this ad account can use to publish.
     *
     * GET /ads/facebook_ads/instagram-accounts
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         username?: string|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsInstagramAccountsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsInstagramAccounts(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/instagram-accounts', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The organic content that can be boosted
     *
     * Without `source`, lists **Instagram media**, the only kind `creative.source_post_id` accepts.
     * With `source=facebook`, lists the page's posts, which work for discovery but not for boosting.
     *
     * GET /ads/facebook_ads/posts
     *
     * @param array{
     *     customer_integration: string,
     *     source?: 'instagram'|'facebook',
     *     instagram_account_id?: string,
     *     page_id?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         source?: 'instagram'|'facebook',
     *         type?: string|null,
     *         caption?: string|null,
     *         permalink?: string|null,
     *         thumbnail_url?: string|null,
     *         published_at?: string|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsPostsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsPosts(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/posts', 'query' => ['customer_integration', 'source', 'instagram_account_id', 'page_id', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The ad account's image or video library
     *
     * The images or videos already in the ad account, newest first, as `media[]` names them (`hash` or
     * `id`). Deleted images are left out.
     *
     * GET /ads/facebook_ads/library
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         type: 'image'|'video',
     *         hash?: string,
     *         id?: string,
     *         name?: string,
     *         url?: string,
     *         thumbnail_url?: string,
     *         width?: int,
     *         height?: int,
     *         length?: int|float,
     *         created_time?: string,
     *         asset_id?: string,
     *         image_id?: string,
     *         image_urn?: string,
     *         video_urn?: string,
     *         video_id?: string,
     *         pin_id?: string,
     *         is_ad_only?: bool
     *     }>,
     *     paging: array{
     *         after?: string|null
     *     },
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsCreativeLibraryResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsCreativeLibrary(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/library', 'query' => ['customer_integration', 'type', 'after', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listAdsCreativeLibrary()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     type: 'image'|'video',
     *     hash?: string,
     *     id?: string,
     *     name?: string,
     *     url?: string,
     *     thumbnail_url?: string,
     *     width?: int,
     *     height?: int,
     *     length?: int|float,
     *     created_time?: string,
     *     asset_id?: string,
     *     image_id?: string,
     *     image_urn?: string,
     *     video_urn?: string,
     *     video_id?: string,
     *     pin_id?: string,
     *     is_ad_only?: bool
     * }> CreativeLibraryItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsCreativeLibraryAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'data', 'next' => ['paging', 'after']],
            fn (array $page): mixed => $this->listAdsCreativeLibrary([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The ad account's pixels
     *
     * A pixel's `id` goes in `adset.facebook_ads.promoted_object.pixel_id` of an ad set optimized for
     * conversion.
     *
     * GET /ads/facebook_ads/pixels
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         name?: string|null,
     *         last_fired_at?: string|null,
     *         created_at?: string|null,
     *         is_unavailable?: bool
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsPixelsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsPixels(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/pixels', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The events a pixel has recorded
     *
     * Count over the last **90 days**, the window the integration uses so rare events don't disappear.
     *
     * GET /ads/facebook_ads/pixels/{id}/events
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         event_name?: string|null,
     *         count?: int|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsPixelEventsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsPixelEvents(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/pixels/{id}/events', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Delivers a file to the ad account
     *
     * Delivers an image or a video to the account by URL (for example, the one from `POST /media`) and
     * returns what ads use to reference it: the image's `hash` or the video's `id`. Deliver once per
     * account and reuse it in as many ads as you want: that's how a creative with a feed version and a
     * story version references each file. The image is ready immediately; the video starts as
     * `processing` and can be used when `GET /ads/facebook_ads/videos/{id}` says `ready`. Connect
     * stores nothing: store the `hash` or the `id` yourself.
     *
     * POST /ads/facebook_ads/media
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     url: string,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         type: 'image'|'video',
     *         status: 'ready'|'processing',
     *         hash?: string,
     *         id?: string
     *     }
     * } DeliverAdsMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deliverAdsMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/facebook_ads/media', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The processing of a delivered video
     *
     * Only answers for videos this account received via `POST /ads/facebook_ads/media`; any other `id`
     * is `404`. Give the ad a video's `id` only when `status` is `ready`. `thumbnail_url` is a frame
     * chosen by the network, used as the ad's thumbnail.
     *
     * GET /ads/facebook_ads/videos/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id: string,
     *         status: 'processing'|'ready'|'failed',
     *         thumbnail_url: string|null
     *     }
     * } ShowAdsVideoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showAdsVideo(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/videos/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Delivers a file to the Google Ads account
     *
     * Delivers an image or a video to the Google Ads account and returns its `asset_id`, which ads
     * name it by. An image is ready at once. A YouTube address (`youtu.be`, `youtube.com/watch`,
     * `/shorts`) is imported as it is and is ready at once; any other video file is uploaded to
     * YouTube through Google Ads, unlisted, and is usable once `GET /ads/google_adwords/videos/{id}`
     * says `ready` and answers its `asset_id`. The upload to YouTube happens inside this request and
     * has to finish within 60 seconds; for a large file, put it on YouTube and send its address.
     *
     * POST /ads/google_adwords/media
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     url: string,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         type: 'image'|'video',
     *         status: 'ready'|'processing',
     *         id?: string,
     *         asset_id?: string,
     *         video_id?: string
     *     }
     * } DeliverGoogleAdsMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deliverGoogleAdsMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/google_adwords/media', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The processing of a video uploaded to Google Ads
     *
     * Only answers for videos this account received via `POST /ads/google_adwords/media`; any other
     * `id` is `404`. Once `ready`, name the video in ads by `asset_id`.
     *
     * GET /ads/google_adwords/videos/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id: string,
     *         status: 'processing'|'ready'|'failed',
     *         thumbnail_url: string|null,
     *         asset_id?: string|null,
     *         video_id?: string|null
     *     }
     * } ShowGoogleAdsVideoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showGoogleAdsVideo(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/google_adwords/videos/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * The account's custom conversions
     *
     * A conversion's `id` goes in `adset.facebook_ads.promoted_object.custom_conversion_id`.
     *
     * GET /ads/facebook_ads/custom-conversions
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         name?: string|null,
     *         event_type?: string|null,
     *         pixel_id?: string|null,
     *         is_unavailable?: bool
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsCustomConversionsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsCustomConversions(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/facebook_ads/custom-conversions', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Creates a custom conversion
     *
     * Defines a custom conversion by the rule that triggers it. The created conversion appears in the
     * next listing without `refresh`.
     *
     * POST /ads/facebook_ads/custom-conversions
     *
     * @param array{
     *     customer_integration: string,
     *     name: string,
     *     pixel_id: string,
     *     rule: mixed,
     *     event_type?: 'add_payment_info'|'add_to_cart'|'add_to_wishlist'|'complete_registration'|'contact'|'content_view'|'customize_product'|'donate'|'find_location'|'initiated_checkout'|'lead'|'other'|'purchase'|'schedule'|'search'|'start_trial'|'submit_application'|'subscribe'
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string,
     *         name?: string|null,
     *         event_type?: string|null,
     *         pixel_id?: string|null,
     *         is_unavailable?: bool
     *     }
     * } CreateAdsCustomConversionResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createAdsCustomConversion(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/facebook_ads/custom-conversions', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The account's custom audiences
     *
     * Read-only. Creating audiences and uploading user lists are not part of this version.
     *
     * GET /ads/audiences
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         name?: string|null,
     *         subtype?: string|null,
     *         approximate_size?: array{
     *             lower?: int|null,
     *             upper?: int|null
     *         }
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListAdsAudiencesResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listAdsAudiences(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/audiences', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Searches interests, places, and behaviors
     *
     * Resolves a term into the ids targeting expects. **This is what takes `targeting.interests` out
     * of "the merchant has to already know the id".**
     *
     * GET /ads/targeting/search
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'interest'|'geo'|'behavior'|'language',
     *     q?: string,
     *     country_code?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         name?: string|null,
     *         type?: 'interest'|'geo'|'behavior'|'language',
     *         subtype?: string|null,
     *         path?: list<string>,
     *         description?: string|null,
     *         country_code?: string|null,
     *         audience_size?: array{
     *             lower?: int|null,
     *             upper?: int|null
     *         }|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } SearchAdsTargetingResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function searchAdsTargeting(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/targeting/search', 'query' => ['customer_integration', 'type', 'q', 'country_code', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The Google Ads account's image or YouTube video library
     *
     * The images or YouTube videos already in the Google Ads account, newest first, with the
     * `asset_id` ads name them by (`ad.google_adwords.images[].asset_id`, `video_asset_ids`).
     *
     * GET /ads/google_adwords/library
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         type: 'image'|'video',
     *         hash?: string,
     *         id?: string,
     *         name?: string,
     *         url?: string,
     *         thumbnail_url?: string,
     *         width?: int,
     *         height?: int,
     *         length?: int|float,
     *         created_time?: string,
     *         asset_id?: string,
     *         image_id?: string,
     *         image_urn?: string,
     *         video_urn?: string,
     *         video_id?: string,
     *         pin_id?: string,
     *         is_ad_only?: bool
     *     }>,
     *     paging: array{
     *         after?: string|null
     *     },
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListGoogleAdsCreativeLibraryResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listGoogleAdsCreativeLibrary(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/google_adwords/library', 'query' => ['customer_integration', 'type', 'after', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listGoogleAdsCreativeLibrary()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     type: 'image'|'video',
     *     hash?: string,
     *     id?: string,
     *     name?: string,
     *     url?: string,
     *     thumbnail_url?: string,
     *     width?: int,
     *     height?: int,
     *     length?: int|float,
     *     created_time?: string,
     *     asset_id?: string,
     *     image_id?: string,
     *     image_urn?: string,
     *     video_urn?: string,
     *     video_id?: string,
     *     pin_id?: string,
     *     is_ad_only?: bool
     * }> CreativeLibraryItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listGoogleAdsCreativeLibraryAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'data', 'next' => ['paging', 'after']],
            fn (array $page): mixed => $this->listGoogleAdsCreativeLibrary([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The Google Ads account's conversion actions
     *
     * The enabled conversion actions of the account. Only on a Google Ads connection; any other
     * answers `422 ads_unsupported_operation`.
     *
     * GET /ads/google_adwords/conversion-actions
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         name?: string|null,
     *         category?: string|null,
     *         type?: string|null,
     *         primary_for_goal?: bool|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListGoogleAdsConversionActionsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listGoogleAdsConversionActions(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/google_adwords/conversion-actions', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Delivers an image or a video to the Pinterest Ads account
     *
     * Pinterest ads promote a Pin.
     *
     * POST /ads/pinterest_ads/media
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     url: string,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         type: 'image'|'video',
     *         status: 'ready'|'processing',
     *         pin_id?: string,
     *         id?: string
     *     }
     * } DeliverPinterestAdsMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deliverPinterestAdsMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/pinterest_ads/media', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The Pins of the Pinterest Ads account
     *
     * The standard image or video Pins of the account's owner (`type`), which ads promote, with the
     * `pin_id` that `ad.pinterest_ads.pin_id` names. Pins made by `POST /ads/pinterest_ads/media` are
     * here too (`is_ad_only`). A video Pin answers its cover as `thumbnail_url` and its `length` in
     * seconds, and no `url`.
     *
     * GET /ads/pinterest_ads/library
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         type: 'image'|'video',
     *         hash?: string,
     *         id?: string,
     *         name?: string,
     *         url?: string,
     *         thumbnail_url?: string,
     *         width?: int,
     *         height?: int,
     *         length?: int|float,
     *         created_time?: string,
     *         asset_id?: string,
     *         image_id?: string,
     *         image_urn?: string,
     *         video_urn?: string,
     *         video_id?: string,
     *         pin_id?: string,
     *         is_ad_only?: bool
     *     }>,
     *     paging: array{
     *         after?: string|null
     *     },
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListPinterestAdsCreativeLibraryResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPinterestAdsCreativeLibrary(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/pinterest_ads/library', 'query' => ['customer_integration', 'type', 'after', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listPinterestAdsCreativeLibrary()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     type: 'image'|'video',
     *     hash?: string,
     *     id?: string,
     *     name?: string,
     *     url?: string,
     *     thumbnail_url?: string,
     *     width?: int,
     *     height?: int,
     *     length?: int|float,
     *     created_time?: string,
     *     asset_id?: string,
     *     image_id?: string,
     *     image_urn?: string,
     *     video_urn?: string,
     *     video_id?: string,
     *     pin_id?: string,
     *     is_ad_only?: bool
     * }> CreativeLibraryItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPinterestAdsCreativeLibraryAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'data', 'next' => ['paging', 'after']],
            fn (array $page): mixed => $this->listPinterestAdsCreativeLibrary([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The processing of a video delivered to Pinterest Ads
     *
     * Only answers for videos this account received via `POST /ads/pinterest_ads/media`; any other
     * `id` is `404`. It reads Pinterest's media status: `registered` and `processing` answer
     * `processing`, `succeeded` answers `ready`, `failed` answers `failed` (upload it again). Once
     * `ready`, name it in `ad.pinterest_ads.video_id`. Pinterest answers no frame of an upload, so
     * `thumbnail_url` is `null`.
     *
     * GET /ads/pinterest_ads/videos/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id: string,
     *         status: 'processing'|'ready'|'failed',
     *         thumbnail_url: string|null
     *     }
     * } ShowPinterestAdsVideoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showPinterestAdsVideo(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/pinterest_ads/videos/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Delivers an image or a video to the LinkedIn Ads account
     *
     * Delivers an image or a video to the LinkedIn Ads account, which keeps it in its media library,
     * owned by the organization the account advertises for. The connected member needs a role on that
     * page (Administrator or Sponsored Content Poster), or it answers `422
     * organization_role_required`.
     *
     * POST /ads/linkedin_ads/media
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     url: string,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         type: 'image'|'video',
     *         status: 'ready'|'processing',
     *         image_urn?: string,
     *         video_urn?: string
     *     }
     * } DeliverLinkedInAdsMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deliverLinkedInAdsMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/linkedin_ads/media', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The processing of a video delivered to LinkedIn Ads
     *
     * Only answers for videos this account received via `POST /ads/linkedin_ads/media`; any other `id`
     * is `404`. The `id` is the `video_urn`. Once `ready`, name the video in ads by it
     * (`ad.linkedin_ads.video_urn`); `failed` means LinkedIn could not process the file.
     *
     * GET /ads/linkedin_ads/videos/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id: string,
     *         video_urn?: string,
     *         status: 'processing'|'ready'|'failed',
     *         thumbnail_url: string|null
     *     }
     * } ShowLinkedInAdsVideoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showLinkedInAdsVideo(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/linkedin_ads/videos/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * The LinkedIn Ads account's image or video library
     *
     * The images or videos registered to the LinkedIn Ads account, newest first, with the `image_urn`
     * or `video_urn` ads name them by (`ad.linkedin_ads.image_urn`, `ad.linkedin_ads.video_urn`).
     *
     * GET /ads/linkedin_ads/library
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         type: 'image'|'video',
     *         hash?: string,
     *         id?: string,
     *         name?: string,
     *         url?: string,
     *         thumbnail_url?: string,
     *         width?: int,
     *         height?: int,
     *         length?: int|float,
     *         created_time?: string,
     *         asset_id?: string,
     *         image_id?: string,
     *         image_urn?: string,
     *         video_urn?: string,
     *         video_id?: string,
     *         pin_id?: string,
     *         is_ad_only?: bool
     *     }>,
     *     paging: array{
     *         after?: string|null
     *     },
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListLinkedInAdsCreativeLibraryResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listLinkedInAdsCreativeLibrary(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/linkedin_ads/library', 'query' => ['customer_integration', 'type', 'after', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listLinkedInAdsCreativeLibrary()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     type: 'image'|'video',
     *     hash?: string,
     *     id?: string,
     *     name?: string,
     *     url?: string,
     *     thumbnail_url?: string,
     *     width?: int,
     *     height?: int,
     *     length?: int|float,
     *     created_time?: string,
     *     asset_id?: string,
     *     image_id?: string,
     *     image_urn?: string,
     *     video_urn?: string,
     *     video_id?: string,
     *     pin_id?: string,
     *     is_ad_only?: bool
     * }> CreativeLibraryItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listLinkedInAdsCreativeLibraryAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'data', 'next' => ['paging', 'after']],
            fn (array $page): mixed => $this->listLinkedInAdsCreativeLibrary([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The organizations the LinkedIn Ads connection can publish ads as
     *
     * The LinkedIn organizations (company pages) the connected member administers or posts sponsored
     * content for, for `adset.linkedin_ads.organization_id`. LinkedIn publishes an ad as a post of the
     * page, so the member needs one of these roles on it: the page the ad account advertises for is
     * left out when the member has none, and using it answers `422 organization_role_required`. Only
     * on a LinkedIn Ads connection; any other answers `422 ads_unsupported_operation`.
     *
     * GET /ads/linkedin_ads/organizations
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         urn?: string|null,
     *         name?: string|null,
     *         logo_url?: string|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListLinkedInAdsOrganizationsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listLinkedInAdsOrganizations(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/linkedin_ads/organizations', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Delivers a file to the TikTok Ads account
     *
     * Delivers an image or a video to the TikTok Ads account, which fetches it from the address. An
     * image answers its `image_id` at once, for `ad.tiktok_ads.cover_image_id`. A video answers its
     * `id`, which is the `video_id` ads name it by once `GET /ads/tiktok_ads/videos/{id}` says
     * `ready`; TikTok usually takes from 30 seconds to 5 minutes.
     *
     * POST /ads/tiktok_ads/media
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     url: string,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         type: 'image'|'video',
     *         status: 'ready'|'processing',
     *         id?: string,
     *         image_id?: string
     *     }
     * } DeliverTikTokAdsMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deliverTikTokAdsMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/tiktok_ads/media', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The processing of a video delivered to TikTok Ads
     *
     * Only answers for videos this account received via `POST /ads/tiktok_ads/media`; any other `id`
     * is `404`. Once `ready`, name the video in ads by this `id`.
     *
     * GET /ads/tiktok_ads/videos/{id}
     *
     * @param array{customer_integration: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id: string,
     *         status: 'processing'|'ready'|'failed',
     *         thumbnail_url: string|null
     *     }
     * } ShowTikTokAdsVideoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showTikTokAdsVideo(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/tiktok_ads/videos/{id}', 'query' => ['customer_integration'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * The TikTok Ads account's image or video library
     *
     * The images or videos already in the TikTok Ads account, newest first, with the `image_id` or
     * `video_id` ads name them by (`ad.tiktok_ads.cover_image_id`, `ad.tiktok_ads.video_id`).
     *
     * GET /ads/tiktok_ads/library
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         type: 'image'|'video',
     *         hash?: string,
     *         id?: string,
     *         name?: string,
     *         url?: string,
     *         thumbnail_url?: string,
     *         width?: int,
     *         height?: int,
     *         length?: int|float,
     *         created_time?: string,
     *         asset_id?: string,
     *         image_id?: string,
     *         image_urn?: string,
     *         video_urn?: string,
     *         video_id?: string,
     *         pin_id?: string,
     *         is_ad_only?: bool
     *     }>,
     *     paging: array{
     *         after?: string|null
     *     },
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListTikTokAdsCreativeLibraryResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listTikTokAdsCreativeLibrary(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/tiktok_ads/library', 'query' => ['customer_integration', 'type', 'after', 'limit', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listTikTokAdsCreativeLibrary()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     after?: string,
     *     limit?: int,
     *     refresh?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     type: 'image'|'video',
     *     hash?: string,
     *     id?: string,
     *     name?: string,
     *     url?: string,
     *     thumbnail_url?: string,
     *     width?: int,
     *     height?: int,
     *     length?: int|float,
     *     created_time?: string,
     *     asset_id?: string,
     *     image_id?: string,
     *     image_urn?: string,
     *     video_urn?: string,
     *     video_id?: string,
     *     pin_id?: string,
     *     is_ad_only?: bool
     * }> CreativeLibraryItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listTikTokAdsCreativeLibraryAll(array $params, array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'data', 'next' => ['paging', 'after']],
            fn (array $page): mixed => $this->listTikTokAdsCreativeLibrary([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The TikTok Ads account's identities
     *
     * The TikTok accounts an ad can run as, for `ad.tiktok_ads.identity_id` and `identity_type`. Only
     * on a TikTok Ads connection; any other answers `422 ads_unsupported_operation`.
     *
     * GET /ads/tiktok_ads/identities
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id?: string,
     *         type?: string|null,
     *         name?: string|null,
     *         image_url?: string|null
     *     }>,
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } ListTikTokAdsIdentitiesResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listTikTokAdsIdentities(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/tiktok_ads/identities', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Delivers an image to the ChatGPT Ads account
     *
     * Delivers an image, which ChatGPT Ads fetches from the address, and answers the `file_id` ads
     * name it by (`ad.chatgpt_ads.file_id`). ChatGPT Ads has no video: `type: video` answers `422
     * ads_unsupported_operation`.
     *
     * POST /ads/chatgpt_ads/media
     *
     * @param array{
     *     customer_integration: string,
     *     type: 'image'|'video',
     *     url: string,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         type: 'image',
     *         status: 'ready',
     *         file_id: string
     *     }
     * } AdsChatgptMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deliverChatgptAdsMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/ads/chatgpt_ads/media', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The ChatGPT Ads ad account
     *
     * The account the connection's key belongs to: its currency, time zone, status and the review of
     * its brand. **Check `review.status` before activating anything:** an account whose brand is still
     * `in_review` delivers nothing, and `POST /ads` is refused with `422 ads_account_not_ready` while
     * it is `rejected` or the account is suspended.
     *
     * GET /ads/chatgpt_ads/account
     *
     * @param array{customer_integration: string, refresh?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         id?: string|null,
     *         name?: string|null,
     *         currency?: string|null,
     *         timezone?: string|null,
     *         status?: string|null,
     *         review?: array{
     *             status?: 'in_review'|'rejected'|'approved'|null,
     *             reason?: string|null
     *         }|null
     *     },
     *     meta: array{
     *         cached: bool,
     *         cached_at: string|null
     *     }
     * } GetChatgptAdsAccountResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getChatgptAdsAccount(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/ads/chatgpt_ads/account', 'query' => ['customer_integration', 'refresh'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }
}
