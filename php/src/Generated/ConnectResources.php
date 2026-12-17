<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated;

use Reportei\Connect\Core\BaseClient;

/** The resources of the API, one per tag of the OpenAPI document. */
abstract class ConnectResources extends BaseClient
{
    /** The account that integrates */
    public readonly Resources\Merchant $merchant;

    /**
     * Your own OAuth app, registered per integration, issuing your customers' new connections. Also
     * your OpenAI, Anthropic or Meta API key for the LLM gateway, under `openai`, `anthropic` and
     * `meta` (the key for Meta's Model API, for the Muse models, not the Meta app used by the
     * integrations). Applies to…
     */
    public readonly Resources\MerchantCredentials $merchantCredentials;

    /** The merchant's customers */
    public readonly Resources\Customers $customers;

    /** A customer's connections to the platforms */
    public readonly Resources\CustomerIntegrations $customerIntegrations;

    /** Reading a connection's metrics */
    public readonly Resources\Metrics $metrics;

    /** Ad management in your customers' ad accounts. */
    public readonly Resources\Ads $ads;

    /**
     * Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest,
     * YouTube and TikTok.
     */
    public readonly Resources\Posts $posts;

    /**
     * Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL
     * on `file.connect.reportei.com`, a domain the networks accept, including those that only pull
     * media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever
     * will publish…
     */
    public readonly Resources\Media $media;

    /**
     * Signed notifications sent to your endpoints when a post finishes publishing, a connection
     * changes status or is removed, and an integration session advances. Manage the endpoints here;
     * the events and their bodies are under `webhooks`.
     */
    public readonly Resources\Webhooks $webhooks;

    /**
     * Apps reached through toolkits: one spec per app, a generic engine, and actions executed on
     * demand with the end customer's credential. Covers the long tail of apps that aren't metrics
     * platforms: no collection, no webhooks and without the depth of a native integration. A toolkit
     * with `oauth2` mode ha…
     */
    public readonly Resources\Toolkits $toolkits;

    protected function bootResources(): void
    {
        $this->merchant = new Resources\Merchant($this);
        $this->merchantCredentials = new Resources\MerchantCredentials($this);
        $this->customers = new Resources\Customers($this);
        $this->customerIntegrations = new Resources\CustomerIntegrations($this);
        $this->metrics = new Resources\Metrics($this);
        $this->ads = new Resources\Ads($this);
        $this->posts = new Resources\Posts($this);
        $this->media = new Resources\Media($this);
        $this->webhooks = new Resources\Webhooks($this);
        $this->toolkits = new Resources\Toolkits($this);
    }
}
