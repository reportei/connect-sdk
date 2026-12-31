<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/** Reading a connection's metrics */
final class Metrics extends ApiResource
{
    /**
     * The metrics a platform offers
     *
     * A platform's catalog: every available `reference_key`, with its default `component`, `metrics`,
     * and `dimensions`. **Each item in `data` is already a valid MetricRequestItem**: copy it into
     * `metrics[]` of `/metrics/get-data` and the query works. A platform can have hundreds of items:
     * start with `recommended=true`, which returns only the main ones, in the order of Reportei's
     * default report for that platform. To request a different value or breakdown, swap
     * `metrics`/`dimensions` for keys from `meta.setup`.
     *
     * GET /metrics/{integration_slug}
     *
     * @param array{language?: 'en'|'pt_br'|'es'|'fr'|'it'|'de', recommended?: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id: string,
     *         reference_key: string,
     *         component: string,
     *         metrics: list<string>,
     *         dimensions: list<string|array{
     *             field: string
     *         }>,
     *         recommended: bool,
     *         references: array{
     *             title?: string|null,
     *             description?: string|null,
     *             tags?: array<string, mixed>
     *         }
     *     }>,
     *     meta: array{
     *         integration_slug: string,
     *         language: string,
     *         setup: array{
     *             metrics: array<string, array{
     *                 label?: string
     *             }>,
     *             dimensions: array<string, array{
     *                 label?: string
     *             }>
     *         }
     *     }
     * } ListMetricDefinitionsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMetricDefinitions(string|int $integrationSlug, array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/metrics/{integration_slug}', 'query' => ['language', 'recommended'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['integration_slug' => $integrationSlug],
            $params,
            $options,
        );
    }

    /**
     * Reads metrics from a connection
     *
     * Synchronous. For long periods or many metrics, prefer the async version: here the request stays
     * open while collection happens.
     *
     * POST /metrics/get-data
     *
     * @param array{
     *     customer_integration: string,
     *     start: string,
     *     end: string,
     *     comparison_start?: string,
     *     comparison_end?: string,
     *     client_timezone?: string,
     *     metrics: list<array{
     *         id: string,
     *         reference_key: string,
     *         component: string,
     *         metrics: list<string>,
     *         dimensions?: list<string>,
     *         entity_id?: string,
     *         entity_type?: string
     *     }>
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: array<string, mixed>
     * } GetMetricsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getMetrics(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/metrics/get-data', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Requests metrics and receives them by webhook
     *
     * Responds immediately with a `request_id` and delivers the metrics later, as a webhook event.
     * This is the recommended path for long periods.
     *
     * POST /metrics/get-data-async
     *
     * @param array{
     *     customer_integration: string,
     *     start: string,
     *     end: string,
     *     comparison_start?: string,
     *     comparison_end?: string,
     *     client_timezone?: string,
     *     metrics: list<array{
     *         id: string,
     *         reference_key: string,
     *         component: string,
     *         metrics: list<string>,
     *         dimensions?: list<string>,
     *         entity_id?: string,
     *         entity_type?: string
     *     }>,
     *     metrics_webhook_url?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     success: bool,
     *     message: string,
     *     request_id: string
     * } GetMetricsAsyncResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getMetricsAsync(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/metrics/get-data-async', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }
}
