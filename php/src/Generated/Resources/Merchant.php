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
     * @return array<string, mixed> GetMerchantSettingsResponse.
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
     * @return array<string, mixed> GetMerchantStatsResponse.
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
     * @return array<string, mixed> ListIntegrationsResponse.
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
