<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * 429: a request limit was reached.
 */
class RateLimitException extends ApiException
{
    /** Seconds to wait before trying again. */
    public readonly int|float|null $retryAfter;

    /** The window that ran out, such as `minute`. */
    public readonly ?string $window;

    /** The limit of that window. */
    public readonly int|float|null $limit;

    /**
     * @param array<string, string> $headers
     */
    public function __construct(int $status, mixed $body, array $headers = [], ?string $message = null, ?\Throwable $previous = null)
    {
        parent::__construct($status, $body, $headers, $message, $previous);
        $b = is_array($body) ? $body : [];
        $header = $headers['retry-after'] ?? null;

        $this->retryAfter = match (true) {
            is_int($b['retry_after'] ?? null) || is_float($b['retry_after'] ?? null) => $b['retry_after'],
            is_numeric($header) => $header + 0,
            default => null,
        };
        $this->window = is_string($b['window'] ?? null) ? $b['window'] : null;
        $this->limit = is_int($b['limit'] ?? null) || is_float($b['limit'] ?? null) ? $b['limit'] : null;
    }
}
