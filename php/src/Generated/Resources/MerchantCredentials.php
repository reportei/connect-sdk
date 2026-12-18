<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/**
 * Your own OAuth app, registered per integration, issuing your customers' new connections. Also
 * your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and
 * `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the
 * integrations). Applies to the Meta integrations (`facebook_ads`, `facebook` and
 * `instagram_business` with Facebook Login and the Meta app's App ID and App Secret; `instagram`
 * with Instagram Login and the Instagram app's), to the other native integrations whose login is
 * OAuth with a client id and secret (LinkedIn, Google, Ti…
 */
final class MerchantCredentials extends ApiResource
{
    /**
     * Shows the credential of an integration or toolkit
     *
     * The app registered for this integration or toolkit, without the `client_secret`. Includes the
     * `callback_url` to register as a redirect URI in your app (for Meta, in "Valid OAuth Redirect
     * URIs"; for `instagram`, in the Instagram app's "Business login settings") and how many active
     * connections it has issued.
     *
     * GET /merchants/credentials/{integration_slug}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     credential?: array{
     *         integration: string,
     *         client_id: string,
     *         redirect_url?: string|null,
     *         scopes?: list<string>|null,
     *         callback_url: string,
     *         active_connections: int,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }|array{
     *         integration: 'openai'|'anthropic'|'meta',
     *         api_key_hint: string,
     *         created_at: string,
     *         updated_at: string
     *     }
     * } GetMerchantCredentialResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getMerchantCredential(string|int $integrationSlug, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/credentials/{integration_slug}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['integration_slug' => $integrationSlug],
            [],
            $options,
        );
    }

    /**
     * Registers your app for a native integration or an OAuth toolkit
     *
     * From here on, every new connection your customers make in this integration goes through your
     * app: the consent screen shows your brand and API usage counts against your quota. Existing
     * connections stay on the Reportei app until they are redone. Before registering, add the
     * `callback_url` returned here as a redirect URI in your app (for Meta, in "Valid OAuth Redirect
     * URIs", and don't enable "Require App Secret"; for `instagram`, in the Instagram app's "Business
     * login settings"). Your app must already be approved by the provider for the permissions the
     * integration asks for, or send your own list…
     *
     * POST /merchants/credentials/{integration_slug}
     *
     * @param array<string, mixed> $params CreateMerchantCredentialParams.
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     credential?: array{
     *         integration: string,
     *         client_id: string,
     *         redirect_url?: string|null,
     *         scopes?: list<string>|null,
     *         callback_url: string,
     *         active_connections: int,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }|array{
     *         integration: 'openai'|'anthropic'|'meta',
     *         api_key_hint: string,
     *         created_at: string,
     *         updated_at: string
     *     }
     * } CreateMerchantCredentialResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createMerchantCredential(string|int $integrationSlug, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/merchants/credentials/{integration_slug}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['integration_slug' => $integrationSlug],
            $params,
            $options,
        );
    }

    /**
     * Replaces the credential of an integration or toolkit
     *
     * Full replacement: missing `redirect_url` and `scopes` revert to the defaults. **Changing the
     * `client_id` means changing apps**, so every active connection issued by the previous app is
     * marked `expired` and must be redone by the customer; the total comes in
     * `invalidated_connections`. A new `client_secret` for the same app (resetting the secret in the
     * provider's dashboard) invalidates nothing, and neither does changing only `redirect_url` or
     * `scopes`: it applies to subsequent connections. For `openai`, `anthropic` and `meta`, replaces
     * the API key; there is no connection to invalidate.
     *
     * PUT /merchants/credentials/{integration_slug}
     *
     * @param array<string, mixed> $params ReplaceMerchantCredentialParams.
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     credential?: array{
     *         integration: string,
     *         client_id: string,
     *         redirect_url?: string|null,
     *         scopes?: list<string>|null,
     *         callback_url: string,
     *         active_connections: int,
     *         created_at?: string|null,
     *         updated_at?: string|null
     *     }|array{
     *         integration: 'openai'|'anthropic'|'meta',
     *         api_key_hint: string,
     *         created_at: string,
     *         updated_at: string
     *     },
     *     invalidated_connections?: int
     * } ReplaceMerchantCredentialResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function replaceMerchantCredential(string|int $integrationSlug, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PUT', 'path' => '/merchants/credentials/{integration_slug}', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['integration_slug' => $integrationSlug],
            $params,
            $options,
        );
    }

    /**
     * Removes the credential of an integration or toolkit
     *
     * For a native integration, new connections go back to using the Reportei app. A toolkit has no
     * Reportei app: a toolkit that only connects via OAuth stops connecting until you register another
     * app (`ready` turns `false` in `GET /toolkits/{toolkit_slug}` and a toolkit session is refused
     * with 422 `toolkit_credential_missing`), and one that also has a key mode keeps connecting by
     * key. Every active connection issued by your app is marked `expired` and must be redone by the
     * customer; the total comes in `invalidated_connections`. For `openai`, `anthropic` and `meta`,
     * removes the API key, and LLM gate…
     *
     * DELETE /merchants/credentials/{integration_slug}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     message: string,
     *     invalidated_connections?: int
     * } DeleteMerchantCredentialResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function deleteMerchantCredential(string|int $integrationSlug, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'DELETE', 'path' => '/merchants/credentials/{integration_slug}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            ['integration_slug' => $integrationSlug],
            [],
            $options,
        );
    }
}
