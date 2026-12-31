<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/** A customer's connections to the platforms */
final class CustomerIntegrations extends ApiResource
{
    /**
     * Opens the screen where the customer authorizes their accounts
     *
     * Returns `session_link`. Send the customer to that URL: that's where they log in to the platform
     * and choose the accounts, without you implementing OAuth.
     *
     * POST /customer-integrations/session
     *
     * @param array{
     *     redirect_url?: string,
     *     locale?: 'pt_BR'|'en'|'es'|'fr',
     *     expires_in_minutes?: int,
     *     close_on_finish?: bool,
     *     enable_multi_account_selection?: bool,
     *     limit_reached_url?: string,
     *     limits?: list<array{
     *         name: 'integration_count'|'same_type_integration'|'same_integration_across_customers'|'available_integrations',
     *         value: int|list<string>
     *     }>,
     *     toolkit_slug?: string,
     *     allowed_tools?: array{
     *         access?: list<'read'|'create'|'update'|'send'|'delete'>,
     *         tools?: list<string>,
     *         recommended?: bool
     *     },
     *     source_slug?: string,
     *     skip_session_screen?: bool,
     *     source_ids?: list<array{
     *         customer_uuid: string,
     *         source_id: string
     *     }>
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     integration_session: array{
     *         session_uuid: string,
     *         session_link: string,
     *         expires_at: string,
     *         merchant: string,
     *         merchant_uuid: string,
     *         customer: string,
     *         customer_uuid: string,
     *         redirect_url?: string|null,
     *         close_on_finish: bool,
     *         locale?: string|null,
     *         limits?: list<array{
     *             name: 'integration_count'|'same_type_integration'|'same_integration_across_customers'|'available_integrations',
     *             value: int|list<string>
     *         }>|null,
     *         limit_reached_url?: string|null,
     *         enable_multi_account_selection: bool,
     *         toolkit_slug?: string,
     *         allowed_tools?: array{
     *             access?: list<'read'|'create'|'update'|'send'|'delete'>,
     *             tools?: list<string>,
     *             recommended?: bool
     *         },
     *         skip_session_screen: bool,
     *         source_slug?: string,
     *         source_ids?: list<array<string, mixed>>
     *     }
     * } CreateIntegrationSessionResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createIntegrationSession(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customer-integrations/session', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Lists the accounts the customer just authorized
     *
     * For a session created with `skip_session_screen: true`, after the customer returns to your
     * `redirect_url`. Lists every account the customer's login reaches on that platform, and only the
     * ones of the authorization this session started. Show them in your own picker and send the chosen
     * ones to `POST` on this same path.
     *
     * GET /customer-integrations/session/{uuid}/accounts
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     integration: array{
     *         name: string,
     *         slug: string
     *     },
     *     accounts: list<array{
     *         source_id: string,
     *         source_name: string|null,
     *         subtitle: string|null,
     *         currency: string|null
     *     }>
     * } IntegrationSessionAccounts.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listIntegrationSessionAccounts(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customer-integrations/session/{uuid}/accounts', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Connects the accounts chosen from the authorization
     *
     * Connects the accounts of `source_ids` to the `x-customer-token`'s customer and ends the session.
     * Each id must be one that `GET` on this same path listed: an account outside the authorization is
     * refused.
     *
     * POST /customer-integrations/session/{uuid}/accounts
     *
     * @param array{source_ids: list<string>} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         uuid: string,
     *         source_id: string,
     *         source_name: string,
     *         status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error',
     *         created_at: string,
     *         updated_at: string,
     *         currency?: string,
     *         email?: string|null,
     *         profile_picture_url?: string|null,
     *         integration: array{
     *             name: string,
     *             slug: string
     *         }
     *     }>
     * } ConnectIntegrationSessionAccountsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function connectIntegrationSessionAccounts(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customer-integrations/session/{uuid}/accounts', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Lists the customer's connections
     *
     * The connections of the `x-customer-token`'s customer, and the only way to discover each one's
     * `uuid`, which is what the metrics endpoints ask for. Call this endpoint after the customer
     * returns from the authorization session.
     *
     * GET /customer-integrations
     *
     * @param array{
     *     page?: int,
     *     per_page?: int,
     *     sortBy?: string,
     *     descending?: bool,
     *     source_name?: string,
     *     status?: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error'
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         uuid: string,
     *         source_id: string,
     *         source_name: string,
     *         status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error',
     *         created_at: string,
     *         updated_at: string,
     *         currency?: string,
     *         email?: string|null,
     *         profile_picture_url?: string|null,
     *         integration: array{
     *             name: string,
     *             slug: string
     *         }
     *     }>,
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page: int,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total: int,
     *         sortBy?: string|null,
     *         descending?: bool|string
     *     }
     * } ListCustomerIntegrationsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listCustomerIntegrations(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customer-integrations', 'query' => ['page', 'per_page', 'sortBy', 'descending', 'source_name', 'status'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listCustomerIntegrations()}, fetching the next page as you iterate.
     *
     * @param array{
     *     page?: int,
     *     per_page?: int,
     *     sortBy?: string,
     *     descending?: bool,
     *     source_name?: string,
     *     status?: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error'
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     uuid: string,
     *     source_id: string,
     *     source_name: string,
     *     status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error',
     *     created_at: string,
     *     updated_at: string,
     *     currency?: string,
     *     email?: string|null,
     *     profile_picture_url?: string|null,
     *     integration: array{
     *         name: string,
     *         slug: string
     *     }
     * }> CustomerIntegration items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listCustomerIntegrationsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listCustomerIntegrations([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * A customer connection
     *
     * The connection must belong to the `x-customer-token`'s customer.
     *
     * GET /customer-integrations/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     customer_integration: array{
     *         uuid: string,
     *         source_id: string,
     *         source_name: string,
     *         status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error',
     *         created_at: string,
     *         updated_at: string,
     *         currency?: string,
     *         email?: string|null,
     *         profile_picture_url?: string|null,
     *         integration: array{
     *             name: string,
     *             slug: string
     *         }
     *     }
     * } GetCustomerIntegrationResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getCustomerIntegration(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/customer-integrations/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Removes a customer connection
     *
     * **This endpoint authenticates differently from all the others.** It doesn't use `Authorization:
     * Bearer` or `x-customer-token`: authorization is the integration session, passed in `session_id`
     * in the query string. It's the endpoint the authorization screen itself calls, and the connection
     * must belong to that session's customer.
     *
     * DELETE /customer-integrations/{uuid}
     *
     * @param array{session_id: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     success: bool,
     *     message: string
     * } SuccessMessage.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteCustomerIntegration(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/customer-integrations/{uuid}', 'query' => ['session_id'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => false, 'customerToken' => false],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Removes a customer connection from your server
     *
     * Removes the connection for good, with the merchant key and the customer token, without an
     * integration session. The connection must belong to the `x-customer-token`'s customer. Revoking
     * or removing a connection doesn't take it off billing automatically: the period it was used is
     * charged, and the lower price applies from the next renewal.
     *
     * DELETE /customers/integrations/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     success: bool,
     *     message: string
     * } SuccessMessage.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function removeCustomerIntegration(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/customers/integrations/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Changes a connection's status
     *
     * Marks the connection as active, expired, or revoked. Use it to reflect in Connect something you
     * already know, for example, that your customer revoked access on the network side, or to pause a
     * connection you don't want to use for now.
     *
     * POST /customer-integrations/{uuid}/update-status
     *
     * @param array{
     *     status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error'
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     success: bool,
     *     old_status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error',
     *     new_status: 'active'|'expired'|'revoked'|'synchronizing'|'synchronization_error',
     *     message: string
     * } UpdateCustomerIntegrationStatusResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateCustomerIntegrationStatus(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customer-integrations/{uuid}/update-status', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Creates a shared integration session
     *
     * Variant of `POST /customer-integrations/session` for when **the same source account** will be
     * linked to several of your customers at once. Instead of one session per customer, you list the
     * customer + source id pairs and get a single link.
     *
     * POST /customer-integrations/session-shared
     *
     * @param array{
     *     redirect_url: string,
     *     source_slug: string,
     *     source_ids: list<array{
     *         customer_uuid: string,
     *         source_id: string
     *     }>
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     integration_session?: array{
     *         session_uuid: string,
     *         session_link: string,
     *         expires_at: string,
     *         merchant: string,
     *         merchant_uuid: string,
     *         customer: string,
     *         customer_uuid: string,
     *         redirect_url?: string|null,
     *         close_on_finish: bool,
     *         locale?: string|null,
     *         limits?: list<array{
     *             name: 'integration_count'|'same_type_integration'|'same_integration_across_customers'|'available_integrations',
     *             value: int|list<string>
     *         }>|null,
     *         limit_reached_url?: string|null,
     *         enable_multi_account_selection: bool,
     *         toolkit_slug?: string,
     *         allowed_tools?: array{
     *             access?: list<'read'|'create'|'update'|'send'|'delete'>,
     *             tools?: list<string>,
     *             recommended?: bool
     *         },
     *         skip_session_screen: bool,
     *         source_slug?: string,
     *         source_ids?: list<array<string, mixed>>
     *     }
     * } CreateSharedIntegrationSessionResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createSharedIntegrationSession(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/customer-integrations/session-shared', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }
}
