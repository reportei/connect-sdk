<?php

declare(strict_types=1);

namespace Reportei\Connect;

/**
 * The decoded body of a call with its HTTP details, as `withResponse()` returns it.
 */
final class ApiResponse
{
    /**
     * @param mixed $data The decoded JSON body, or null for no content.
     * @param array<string, string> $headers Response headers, keyed by lowercase name.
     * @param bool $idempotentReplay True when Connect answered with the stored result of an earlier call with the same `Idempotency-Key`.
     */
    public function __construct(
        public readonly mixed $data,
        public readonly int $status,
        public readonly array $headers,
        public readonly bool $idempotentReplay,
    ) {
    }

    /**
     * One response header, by case-insensitive name.
     */
    public function header(string $name): ?string
    {
        return $this->headers[strtolower($name)] ?? null;
    }
}
