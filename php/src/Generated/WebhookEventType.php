<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated;

/** Every webhook event type, as the `type` of an event carries it. */
final class WebhookEventType
{
    public const POST_PUBLISHED = 'post.published';
    public const POST_PARTIALLY_PUBLISHED = 'post.partially_published';
    public const POST_FAILED = 'post.failed';
    public const CUSTOMER_INTEGRATION_STATUS_UPDATED = 'customer_integration.status_updated';
    public const CUSTOMER_INTEGRATION_DELETED = 'customer_integration.deleted';
    public const INTEGRATION_SESSION_OAUTH_STARTED = 'integration_session.oauth_started';
    public const INTEGRATION_SESSION_OAUTH_SAVED = 'integration_session.oauth_saved';
    public const INTEGRATION_SESSION_COMPLETED = 'integration_session.completed';
    public const METRICS_COMPLETED = 'metrics.completed';
    public const METRICS_FAILED = 'metrics.failed';

    /** @var list<string> */
    public const ALL = [
        self::POST_PUBLISHED,
        self::POST_PARTIALLY_PUBLISHED,
        self::POST_FAILED,
        self::CUSTOMER_INTEGRATION_STATUS_UPDATED,
        self::CUSTOMER_INTEGRATION_DELETED,
        self::INTEGRATION_SESSION_OAUTH_STARTED,
        self::INTEGRATION_SESSION_OAUTH_SAVED,
        self::INTEGRATION_SESSION_COMPLETED,
        self::METRICS_COMPLETED,
        self::METRICS_FAILED,
    ];

    private function __construct()
    {
    }
}
