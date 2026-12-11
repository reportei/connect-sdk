<?php

declare(strict_types=1);

namespace Reportei\Connect\Core;

use Reportei\Connect\Exceptions\WebhookVerificationException;
use Reportei\Connect\Webhook;

/**
 * Mixed into `$client->webhooks`, beside the endpoint operations.
 */
abstract class WebhookHelpers extends ApiResource
{
    /**
     * Checks the `Connect-Signature` header of a delivery and returns the decoded event.
     * See {@see Webhook::verify()}.
     *
     * @return array<string, mixed>
     *
     * @throws WebhookVerificationException
     */
    public function verify(
        string $payload,
        ?string $signatureHeader,
        #[\SensitiveParameter] string $secret,
        int $tolerance = Webhook::DEFAULT_TOLERANCE,
        ?int $now = null,
    ): array {
        return Webhook::verify($payload, $signatureHeader, $secret, $tolerance, $now);
    }
}
