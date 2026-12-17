<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\WebhookHelpers;

/**
 * Signed notifications sent to your endpoints when a post finishes publishing, a connection
 * changes status or is removed, and an integration session advances. Manage the endpoints here;
 * the events and their bodies are under `webhooks`.
 */
final class Webhooks extends WebhookHelpers
{
    /**
     * Lists your webhook endpoints
     *
     * The addresses your account has registered, with the health status of each. An endpoint belongs
     * to the account, not the customer: it receives events from all your customers. Also included: the
     * events your account can subscribe to and the endpoint limit.
     *
     * GET /webhooks/endpoints
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id: string,
     *         url: string,
     *         description?: string|null,
     *         events: list<string>,
     *         active: bool,
     *         disabled_at?: string|null,
     *         disabled_reason?: 'failures'|'gone'|'manual'|null,
     *         consecutive_failures: int,
     *         first_failure_at?: string|null,
     *         last_failure_at?: string|null,
     *         last_success_at?: string|null,
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         secret?: string
     *     }>,
     *     available_events: list<string>,
     *     limit: int
     * } ListWebhookEndpointsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listWebhookEndpoints(array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/webhooks/endpoints', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            [],
            $options,
        );
    }

    /**
     * Registers a webhook endpoint
     *
     * Starts delivering the chosen events to the given address. The response includes the `secret`
     * that signs deliveries, and this is the only time it appears: store it. If you lose it, generate
     * another with `rotate-secret`. Each account has up to 5 endpoints; beyond that, creation is
     * refused with 422 and `error_code: validation_error`.
     *
     * POST /webhooks/endpoints
     *
     * @param array{
     *     url: string,
     *     events: list<'post.published'|'post.partially_published'|'post.failed'|'customer_integration.status_updated'|'customer_integration.deleted'|'integration_session.oauth_started'|'integration_session.oauth_saved'|'integration_session.completed'|'metrics.completed'|'metrics.failed'>,
     *     description?: string|null
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_endpoint: array{
     *         id: string,
     *         url: string,
     *         description?: string|null,
     *         events: list<string>,
     *         active: bool,
     *         disabled_at?: string|null,
     *         disabled_reason?: 'failures'|'gone'|'manual'|null,
     *         consecutive_failures: int,
     *         first_failure_at?: string|null,
     *         last_failure_at?: string|null,
     *         last_success_at?: string|null,
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         secret?: string
     *     }
     * } CreateWebhookEndpointResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createWebhookEndpoint(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/webhooks/endpoints', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Shows a webhook endpoint
     *
     * The endpoint and its health status. This is where you see whether it was disabled due to
     * failures (`disabled_reason: failures`) or for responding 410 (`gone`). The `secret` never comes
     * back in this response.
     *
     * GET /webhooks/endpoints/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_endpoint: array{
     *         id: string,
     *         url: string,
     *         description?: string|null,
     *         events: list<string>,
     *         active: bool,
     *         disabled_at?: string|null,
     *         disabled_reason?: 'failures'|'gone'|'manual'|null,
     *         consecutive_failures: int,
     *         first_failure_at?: string|null,
     *         last_failure_at?: string|null,
     *         last_success_at?: string|null,
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         secret?: string
     *     }
     * } GetWebhookEndpointResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getWebhookEndpoint(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/webhooks/endpoints/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Changes a webhook endpoint
     *
     * Changes the address, events, or description, or turns the endpoint on and off. `active: false`
     * stops deliveries (`disabled_reason: manual`). `active: true` reactivates and resets the failure
     * count, but does not resend what was lost while it was off.
     *
     * PUT /webhooks/endpoints/{uuid}
     *
     * @param array{
     *     url?: string,
     *     events?: list<'post.published'|'post.partially_published'|'post.failed'|'customer_integration.status_updated'|'customer_integration.deleted'|'integration_session.oauth_started'|'integration_session.oauth_saved'|'integration_session.completed'|'metrics.completed'|'metrics.failed'>,
     *     description?: string|null,
     *     active?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_endpoint: array{
     *         id: string,
     *         url: string,
     *         description?: string|null,
     *         events: list<string>,
     *         active: bool,
     *         disabled_at?: string|null,
     *         disabled_reason?: 'failures'|'gone'|'manual'|null,
     *         consecutive_failures: int,
     *         first_failure_at?: string|null,
     *         last_failure_at?: string|null,
     *         last_success_at?: string|null,
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         secret?: string
     *     }
     * } UpdateWebhookEndpointResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateWebhookEndpoint(string|int $uuid, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PUT', 'path' => '/webhooks/endpoints/{uuid}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            $params,
            $options,
        );
    }

    /**
     * Removes a webhook endpoint
     *
     * Stops delivering to this address immediately, including scheduled attempts.
     *
     * DELETE /webhooks/endpoints/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     success: bool
     * } DeleteWebhookEndpointResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteWebhookEndpoint(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/webhooks/endpoints/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Generates a new secret
     *
     * Replaces the endpoint's `secret`. The previous one stays valid for 24 hours: during that period
     * each delivery carries two `v1` signatures in the header, one per secret, so you can switch
     * without losing events. The response is the only one that includes the new secret.
     *
     * POST /webhooks/endpoints/{uuid}/rotate-secret
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_endpoint: array{
     *         id: string,
     *         url: string,
     *         description?: string|null,
     *         events: list<string>,
     *         active: bool,
     *         disabled_at?: string|null,
     *         disabled_reason?: 'failures'|'gone'|'manual'|null,
     *         consecutive_failures: int,
     *         first_failure_at?: string|null,
     *         last_failure_at?: string|null,
     *         last_success_at?: string|null,
     *         created_at?: string|null,
     *         updated_at?: string|null,
     *         secret?: string
     *     }
     * } RotateWebhookEndpointSecretResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function rotateWebhookEndpointSecret(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/webhooks/endpoints/{uuid}/rotate-secret', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Sends a test event
     *
     * Sends now, and waits for the response, the most recent event in your account of the first type
     * the endpoint subscribes to, with a new `id` and marked `livemode: false`. With no event of that
     * type in the last 30 days, `data.object` is null. Does not enter the retry cycle. If your address
     * responds 2xx, the endpoint's failure streak is reset; if the test fails, it doesn't count. The
     * response shows what your address returned. Limit of 10 tests per minute.
     *
     * POST /webhooks/endpoints/{uuid}/test
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_delivery: array{
     *         id: string,
     *         event_id?: string|null,
     *         event_type?: string|null,
     *         attempt: int,
     *         status: 'pending'|'succeeded'|'failed'|'exhausted',
     *         response_status?: int|null,
     *         response_excerpt?: string|null,
     *         error?: string|null,
     *         duration_ms?: int|null,
     *         next_attempt_at?: string|null,
     *         created_at?: string|null
     *     }
     * } TestWebhookEndpointResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function testWebhookEndpoint(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/webhooks/endpoints/{uuid}/test', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Lists the latest deliveries
     *
     * The 20 most recent attempts for this endpoint, newest to oldest. Each retry is its own row, with
     * increasing `attempt`. History is kept for 30 days.
     *
     * GET /webhooks/endpoints/{uuid}/deliveries
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         id: string,
     *         event_id?: string|null,
     *         event_type?: string|null,
     *         attempt: int,
     *         status: 'pending'|'succeeded'|'failed'|'exhausted',
     *         response_status?: int|null,
     *         response_excerpt?: string|null,
     *         error?: string|null,
     *         duration_ms?: int|null,
     *         next_attempt_at?: string|null,
     *         created_at?: string|null
     *     }>
     * } ListWebhookDeliveriesResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listWebhookDeliveries(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/webhooks/endpoints/{uuid}/deliveries', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Resends a delivery that exhausted its attempts
     *
     * Restarts the full attempt cycle for an event. Only the event's most recent attempt can be
     * resent, and only if it is exhausted (`status: exhausted`): any other is refused with 422,
     * including when the event already has a cycle in progress. Sending happens in the background:
     * track it through the deliveries list.
     *
     * POST /webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_delivery: array{
     *         id: string,
     *         event_id?: string|null,
     *         event_type?: string|null,
     *         attempt: int,
     *         status: 'pending'|'succeeded'|'failed'|'exhausted',
     *         response_status?: int|null,
     *         response_excerpt?: string|null,
     *         error?: string|null,
     *         duration_ms?: int|null,
     *         next_attempt_at?: string|null,
     *         created_at?: string|null
     *     }
     * } RedeliverWebhookDeliveryResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function redeliverWebhookDelivery(string|int $uuid, string|int $delivery, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/webhooks/endpoints/{uuid}/deliveries/{delivery}/redeliver', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['uuid' => $uuid, 'delivery' => $delivery],
            [],
            $options,
        );
    }

    /**
     * Lists your webhooks
     *
     * The addresses your account has registered to receive events. A webhook belongs to the account,
     * not the customer: a single address receives events from all your customers.
     *
     * GET /webhook-subscriptions
     *
     * @param array{per_page?: int} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data?: list<array{
     *         id: int,
     *         url: string,
     *         events: list<string>,
     *         is_active: bool,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }>,
     *     meta?: array{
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
     * } ListWebhookSubscriptionsResponse.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listWebhookSubscriptions(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/webhook-subscriptions', 'query' => ['per_page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Registers a webhook
     *
     * Starts delivering the chosen events to the given address. Deliveries are signed: verify the
     * signature before trusting the body.
     *
     * POST /webhook-subscriptions
     *
     * @param array{
     *     url: string,
     *     events: list<'customer_integration.status_updated'|'customer_integration.deleted'|'oauth_started'|'oauth_saved'|'session_completed'>,
     *     is_active?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_subscription?: array{
     *         id: int,
     *         url: string,
     *         events: list<string>,
     *         is_active: bool,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }
     * } CreateWebhookSubscriptionResponse.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createWebhookSubscription(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/webhook-subscriptions', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Shows a webhook
     *
     * A registration in your account.
     *
     * GET /webhook-subscriptions/{id}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_subscription?: array{
     *         id: int,
     *         url: string,
     *         events: list<string>,
     *         is_active: bool,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }
     * } GetWebhookSubscriptionResponse.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getWebhookSubscription(string|int $id, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/webhook-subscriptions/{id}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['id' => $id],
            [],
            $options,
        );
    }

    /**
     * Updates a webhook
     *
     * Send only what changes. `PATCH` does the same.
     *
     * PUT /webhook-subscriptions/{id}
     *
     * @param array{
     *     url?: string,
     *     events?: list<'customer_integration.status_updated'|'customer_integration.deleted'|'oauth_started'|'oauth_saved'|'session_completed'>,
     *     is_active?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_subscription?: array{
     *         id: int,
     *         url: string,
     *         events: list<string>,
     *         is_active: bool,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }
     * } UpdateWebhookSubscriptionResponse.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function updateWebhookSubscription(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PUT', 'path' => '/webhook-subscriptions/{id}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Updates a webhook
     *
     * Identical to `PUT` on this same route.
     *
     * PATCH /webhook-subscriptions/{id}
     *
     * @param array{
     *     url?: string,
     *     events?: list<'customer_integration.status_updated'|'customer_integration.deleted'|'oauth_started'|'oauth_saved'|'session_completed'>,
     *     is_active?: bool
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     webhook_subscription?: array{
     *         id: int,
     *         url: string,
     *         events: list<string>,
     *         is_active: bool,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }
     * } PatchWebhookSubscriptionResponse.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function patchWebhookSubscription(string|int $id, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PATCH', 'path' => '/webhook-subscriptions/{id}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['id' => $id],
            $params,
            $options,
        );
    }

    /**
     * Removes a webhook
     *
     * Stops delivering to this address. Events already delivered are not affected.
     *
     * DELETE /webhook-subscriptions/{id}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     success: bool,
     *     message: string
     * } SuccessMessage.
     *
     * @deprecated
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteWebhookSubscription(string|int $id, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/webhook-subscriptions/{id}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['id' => $id],
            [],
            $options,
        );
    }
}
