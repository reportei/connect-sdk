<?php

require 'vendor/autoload.php';

use Reportei\Connect\Exceptions\WebhookVerificationException;
use Reportei\Connect\Generated\WebhookEventType;
use Reportei\Connect\Webhook;

try {
    $event = Webhook::verify(
        file_get_contents('php://input'),
        $_SERVER['HTTP_CONNECT_SIGNATURE'] ?? null,
        getenv('CONNECT_WEBHOOK_SECRET'),
    );
} catch (WebhookVerificationException) {
    http_response_code(400);
    exit;
}

if ($event['type'] === WebhookEventType::POST_PUBLISHED) {
    error_log('published ' . $event['data']['object']['uuid']);
}
http_response_code(204);
