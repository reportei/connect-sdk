<?php

declare(strict_types=1);

namespace Reportei\Connect;

use Reportei\Connect\Exceptions\WebhookVerificationException;

/**
 * Verification of the webhook deliveries Connect sends to your endpoints.
 */
final class Webhook
{
    public const DEFAULT_TOLERANCE = 300;

    /**
     * Checks the `Connect-Signature` header of a delivery and returns the decoded event.
     *
     * `$payload` must be the raw body as received: decoding and re-encoding the JSON changes
     * the bytes and the signature no longer matches. Every `v1` signature is checked (there
     * are two during a secret rotation), in constant time.
     *
     * @param int $tolerance Seconds a signature stays valid around its `t`.
     * @param int|null $now Unix time to check against, for tests. Defaults to now.
     *
     * @return array<string, mixed>
     *
     * @throws WebhookVerificationException When no `v1` matches the secret or `t` is outside the tolerance.
     */
    public static function verify(
        string $payload,
        ?string $signatureHeader,
        #[\SensitiveParameter] string $secret,
        int $tolerance = self::DEFAULT_TOLERANCE,
        ?int $now = null,
    ): array {
        if ($signatureHeader === null || $signatureHeader === '') {
            throw new WebhookVerificationException('Missing Connect-Signature header');
        }
        if ($secret === '') {
            throw new WebhookVerificationException('Missing webhook secret');
        }

        $timestamp = null;
        $signatures = [];
        foreach (explode(',', $signatureHeader) as $part) {
            $pair = explode('=', trim($part), 2);
            $value = $pair[1] ?? '';
            if ($pair[0] === 't') {
                $timestamp = $value;
            }
            if ($pair[0] === 'v1' && $value !== '') {
                $signatures[] = $value;
            }
        }
        if ($timestamp === null || preg_match('/^\d+$/', $timestamp) !== 1) {
            throw new WebhookVerificationException('Connect-Signature has no valid timestamp');
        }
        if ($signatures === []) {
            throw new WebhookVerificationException('Connect-Signature has no v1 signature');
        }

        $timestamp = (int) $timestamp;
        if (abs(($now ?? time()) - $timestamp) > $tolerance) {
            throw new WebhookVerificationException('Connect-Signature timestamp is outside the tolerance');
        }

        $expected = hash_hmac('sha256', "{$timestamp}.{$payload}", $secret);
        $matches = false;
        foreach ($signatures as $signature) {
            $matches = hash_equals($expected, $signature) || $matches;
        }
        if (!$matches) {
            throw new WebhookVerificationException('No signature in Connect-Signature matches the payload');
        }

        try {
            $event = json_decode($payload, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $e) {
            throw new WebhookVerificationException('The payload is not valid JSON', 0, $e);
        }
        if (!is_array($event)) {
            throw new WebhookVerificationException('The payload is not a JSON object');
        }

        return $event;
    }
}
