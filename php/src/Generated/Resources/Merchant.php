<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/** The account that integrates */
final class Merchant extends ApiResource
{
    /**
     * The account, its limits and the enabled platforms
     *
     * The smoke test of a new integration: 200 here means the key is valid, the account is active and
     * the API is responding.
     *
     * GET /merchants/settings
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     merchant: array{
     *         uuid: string,
     *         name: string,
     *         app_url: string,
     *         redirect_url: string,
     *         logo_url: string|null,
     *         trial_ends_at: string|null,
     *         is_paying: bool,
     *         access_blocked_at: string|null,
     *         plan: 'trial'|'free'|'paid'|'internal'|'blocked',
     *         limits: array{
     *             connections: int|null,
     *             toolkits: int|null,
     *             history_days: int|null,
     *             metrics_per_request: int|null,
     *             endpoints: array<string, array{
     *                 second?: int|null,
     *                 minute?: int|null,
     *                 day?: int|null
     *             }>
     *         },
     *         usage: array{
     *             connections: int,
     *             toolkits: int
     *         },
     *         created_at: string,
     *         updated_at: string,
     *         rate_limit_per_minute?: string,
     *         rate_limit_per_second?: string,
     *         total_customers: int,
     *         available_integrations: list<array{
     *             name: string,
     *             slug: string
     *         }>
     *     },
     *     include_settings: bool
     * } GetMerchantSettingsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getMerchantSettings(array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/settings', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            [],
            $options,
        );
    }

    /**
     * Account totals
     *
     * How many customers, connections (and how many of them expired), posts, ads and tool executions
     * your account has in Connect, counted at request time. There is no period: these are all-time
     * totals.
     *
     * GET /merchants/stats
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array{
     *         customers: int,
     *         customer_integrations: int,
     *         expired_customer_integrations: int,
     *         posts: array{
     *             total: int,
     *             published: int,
     *             failed: int
     *         },
     *         ads: array{
     *             total: int,
     *             failed: int
     *         },
     *         tools: array{
     *             total: int,
     *             succeeded: int,
     *             failed: int,
     *             refused: int
     *         }
     *     }
     * } GetMerchantStatsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getMerchantStats(array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/stats', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            [],
            $options,
        );
    }

    /**
     * The Connect platform catalog
     *
     * Everything Connect can collect, enabled for this account or not. What the merchant's plan
     * enables is in `available_integrations` of `/merchants/settings`, and that subset is what they
     * can offer their customers.
     *
     * GET /integrations
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id: int,
     *         name: string,
     *         slug: string,
     *         type: int,
     *         color: string,
     *         icon: array{
     *             name: string,
     *             color: string
     *         },
     *         enabled: bool,
     *         created_at: string|null,
     *         updated_at: string|null
     *     }>
     * } ListIntegrationsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listIntegrations(array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/integrations', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            [],
            $options,
        );
    }
}
