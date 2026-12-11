<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/**
 * Apps reached through toolkits: one spec per app, a generic engine, and actions executed on
 * demand with the end customer's credential. Covers the long tail of apps that aren't metrics
 * platforms: no collection, no webhooks and without the depth of a native integration. A toolkit
 * with `oauth2` mode has no Reportei app: it only connects through the merchant's OAuth app,
 * registered beforehand at `POST /merchants/credentials/{toolkit_slug}` (the
 * `/merchants/credentials` route, with the toolkit slug in place of the `integration_slug`);
 * without that registration, an OAuth-only toolkit refuses the ses…
 */
final class Toolkits extends ApiResource
{
    /**
     * The toolkit catalog
     *
     * The apps Connect reaches via toolkit: each is described by a spec and executed by a generic
     * engine, without the depth of a `GET /integrations` platform. The apps are the same for every
     * merchant and do not depend on the customer; `ready` and `merchant_credential_registered` say
     * what your account can connect right now.
     *
     * GET /toolkits
     *
     * @param array{
     *     category?: 'ai_ml'|'analytics'|'communication'|'crm'|'design'|'developer_tools'|'ecommerce'|'education'|'email_marketing'|'file_storage'|'finance'|'hr'|'marketing'|'media'|'productivity'|'project_management'|'scheduling'|'security'|'social_media'|'support',
     *     search?: string,
     *     ready?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListToolkitsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listToolkits(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/toolkits', 'query' => ['category', 'search', 'ready'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * A toolkit
     *
     * The same item as in `GET /toolkits`: the connection modes, the fields each one asks of the
     * customer, and the host variables (`base_url_params`) the customer fills in when connecting, such
     * as a Jira Cloud `site`. With an `oauth2` mode, it is where to read the `setup` of your OAuth app
     * and the `callback_url` to register in it.
     *
     * GET /toolkits/{toolkit_slug}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetToolkitResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getToolkit(string|int $toolkitSlug, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/toolkits/{toolkit_slug}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['toolkit_slug' => $toolkitSlug],
            [],
            $options,
        );
    }

    /**
     * A toolkit's tools
     *
     * What you can execute in this toolkit, ordered by the toolkit's `groups` and, inside a group, the
     * way the spec lists them. Each tool's `input` is the JSON Schema of the `arguments` the execution
     * receives and `output` the JSON Schema of what the app answers: they are what you hand to an
     * agent so it can pick the tool, fill in the call and read the result. `access` says what the tool
     * does to the account, whatever its `method`; `recommended` marks the ones to start with and
     * `deprecated` the ones the app is retiring.
     *
     * GET /toolkits/{toolkit_slug}/tools
     *
     * @param array{
     *     access?: string,
     *     group?: string,
     *     recommended?: bool,
     *     deprecated?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListToolkitToolsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listToolkitTools(string|int $toolkitSlug, array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/toolkits/{toolkit_slug}/tools', 'query' => ['access', 'group', 'recommended', 'deprecated'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['toolkit_slug' => $toolkitSlug],
            $params,
            $options,
        );
    }

    /**
     * A tool
     *
     * A tool by its global `slug`, with the toolkit and the group it belongs to, the JSON Schema of
     * its `arguments` and of what the app answers, and the essentials of that answer. The texts come
     * in the language of `Accept-Language`.
     *
     * GET /tools/{tool_slug}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetToolResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getTool(string|int $toolSlug, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/tools/{tool_slug}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['tool_slug' => $toolSlug],
            [],
            $options,
        );
    }

    /**
     * The customer's toolkit connections
     *
     * Each connection is an account of an app the customer linked through a toolkit, via the session
     * or `POST /customer-toolkits`. The `uuid` is what a tool execution receives in
     * `customer_toolkit`. No secret leaves here.
     *
     * GET /customer-toolkits
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListCustomerToolkitsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listCustomerToolkits(array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customer-toolkits', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            [],
            $options,
        );
    }

    /**
     * Connects with a key, no UI
     *
     * For the merchant that already has the customer's key: the same connection the session makes,
     * without the form. Connect sends the credential to the app once, to identify the account, and
     * only then stores it.
     *
     * POST /customer-toolkits
     *
     * @param array{
     *     toolkit_slug: string,
     *     key?: string,
     *     username?: string,
     *     password?: string,
     *     base_url_params?: array<string, string>,
     *     source_name?: string|null,
     *     allowed_tools?: array<string, mixed>
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> CreateCustomerToolkitResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createCustomerToolkit(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customer-toolkits', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * A toolkit connection
     *
     * The connection by `uuid`. A connection of another customer, from the same merchant or not,
     * responds 404.
     *
     * GET /customer-toolkits/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetCustomerToolkitResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getCustomerToolkit(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customer-toolkits/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Changes what a toolkit connection allows
     *
     * Replaces the connection's `allowed_tools`, without reconnecting. What is sent takes the place of
     * what was there, nothing is merged, and the credential, the account and the `status` stay as they
     * are: it works on an `expired` connection too.
     *
     * PATCH /customer-toolkits/{uuid}
     *
     * @param array{allowed_tools: array<string, mixed>} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> UpdateCustomerToolkitResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateCustomerToolkit(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PATCH', 'path' => '/customer-toolkits/{uuid}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Removes a toolkit connection
     *
     * Deletes the connection and the credential stored with it. The app is not notified: the key or
     * consent remain valid there, and the customer revokes them in the app itself if they want.
     *
     * DELETE /customer-toolkits/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> SuccessMessage.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteCustomerToolkit(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/customer-toolkits/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Executes a tool
     *
     * Calls the app on the customer's account, once, without retry and without idempotency: Connect is
     * a proxy, and a repeated `POST` is one more `POST` in the app. `arguments` is passed as-is; the
     * tool's `input` in `GET /tools/{tool_slug}` is the contract the agent fills in, and what the app
     * accepts is up to the app.
     *
     * POST /tools/{tool_slug}/execute
     *
     * @param array{
     *     customer_toolkit: string,
     *     arguments?: array<string, mixed>,
     *     view?: 'summary'
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return mixed ExecuteToolResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function executeTool(string|int $toolSlug, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/tools/{tool_slug}/execute', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['tool_slug' => $toolSlug],
            $params,
            $options,
        );
    }

    /**
     * An execution
     *
     * The record of one of the customer's executions: what was asked of the app, what it responded and
     * how long it took. Without the headers sent. Another customer's execution responds 404.
     *
     * GET /tools/executions/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetToolkitExecutionResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getToolkitExecution(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/tools/executions/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Lists tool executions across all your customers
     *
     * The merchant overview: the `POST /tools/{tool_slug}/execute` audit rows of all customers, most
     * recent first, with just the Bearer. `customer` and `customer_toolkit` are filters, never
     * credentials: one that isn't yours responds 403. It's the same row as `GET
     * /tools/executions/{uuid}`, with `customer_uuid` saying whose it is. One row by its `uuid`: `GET
     * /merchants/tools/executions/{uuid}`.
     *
     * GET /merchants/tools/executions
     *
     * @param array{
     *     customer?: string,
     *     customer_toolkit?: string,
     *     toolkit_slug?: string,
     *     tool_slug?: string,
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListMerchantToolExecutionsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantToolExecutions(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/tools/executions', 'query' => ['customer', 'customer_toolkit', 'toolkit_slug', 'tool_slug', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantToolExecutions()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     customer_toolkit?: string,
     *     toolkit_slug?: string,
     *     tool_slug?: string,
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array<string, mixed>> ToolkitExecution items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantToolExecutionsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantToolExecutions([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * A tool execution of any of your customers
     *
     * One row of `GET /merchants/tools/executions`, by its `uuid`, with just the Bearer: the same
     * record as `GET /tools/executions/{uuid}`, without the customer token. An execution of another
     * merchant, or of a customer you removed, responds 404.
     *
     * GET /merchants/tools/executions/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetMerchantToolExecutionResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getMerchantToolExecution(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/tools/executions/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }
}
