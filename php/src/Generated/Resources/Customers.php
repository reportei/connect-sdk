<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/** The merchant's customers */
final class Customers extends ApiResource
{
    /**
     * Lists the merchant's customers
     *
     * Always restricted to the authenticated account's customers.
     *
     * GET /customers
     *
     * @param array{
     *     page?: int,
     *     per_page?: int,
     *     sortBy?: string,
     *     descending?: bool,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListCustomersResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listCustomers(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customers', 'query' => ['page', 'per_page', 'sortBy', 'descending', 'name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listCustomers()}, fetching the next page as you iterate.
     *
     * @param array{
     *     page?: int,
     *     per_page?: int,
     *     sortBy?: string,
     *     descending?: bool,
     *     name?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array<string, mixed>> Customer items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listCustomersAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listCustomers([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Creates a customer
     *
     * **The response carries `api_token`, and this is the only time it appears.** It is the value of
     * that customer's `x-customer-token` header. No other endpoint returns it, and there is no way to
     * recover it. Persist it alongside the customer record, in the same transaction in which you
     * create it.
     *
     * POST /customers
     *
     * @param array{name: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> CreateCustomerResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createCustomer(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customers', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * The token's customer, with their connections
     *
     * Identifies the customer by the `x-customer-token`, so it takes no uuid. It's the way to discover
     * what the customer connected and the `uuid` of each connection, which is what the metrics
     * endpoints ask for.
     *
     * GET /customers/settings
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetCustomerSettingsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getCustomerSettings(array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customers/settings', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            [],
            $options,
        );
    }

    /**
     * A customer
     *
     * The data of one of your customers, by `uuid`. Doesn't include connections. For that, use `GET
     * /customer-integrations` with the customer's token, or `GET /customers/integrations` to see all
     * of them at once.
     *
     * GET /customers/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetCustomerResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getCustomer(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customers/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Renames a customer
     *
     * `name` is required on `PATCH` too: there is no partial update.
     *
     * PUT /customers/{uuid}
     *
     * @param array{name: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> UpdateCustomerResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateCustomer(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PUT', 'path' => '/customers/{uuid}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Renames a customer
     *
     * Identical to `PUT` on this same route: the application registers both verbs on the same handler.
     *
     * PATCH /customers/{uuid}
     *
     * @param array{name: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> PatchCustomerResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function patchCustomer(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PATCH', 'path' => '/customers/{uuid}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Removes a customer and their connections
     *
     * Irreversible, and cascades to the connections. That customer's token stops working.
     *
     * DELETE /customers/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> SuccessMessage.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteCustomer(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/customers/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Marks the customer as paying, or unmarks them
     *
     * **Legacy:** only for merchants still billed per paying customer. For every other merchant the
     * customer is created as paying.
     *
     * POST /customers/{uuid}/update-payment-status
     *
     * @param array{is_paying: bool} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> SuccessMessage.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateCustomerPaymentStatus(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customers/{uuid}/update-payment-status', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Lists your customers with each one's connections
     *
     * The same list as `GET /customers`, with connections embedded: each customer's `integrations` and
     * the `toolkits` it connected, with what each toolkit connection allows. Avoids one call per
     * customer when you just want an overview.
     *
     * GET /customers/integrations
     *
     * @param array{name?: string, integrations?: 'expired'|'none'} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListCustomersWithIntegrationsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listCustomersWithIntegrations(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customers/integrations', 'query' => ['name', 'integrations'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }
}
