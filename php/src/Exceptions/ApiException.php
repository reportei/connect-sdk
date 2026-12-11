<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * The API answered with a status outside 2xx.
 */
class ApiException extends ConnectException
{
    /** HTTP status of the response. */
    public readonly int $status;

    /** Stable identifier of the refusal. Branch on it, never on the message. */
    public readonly ?string $errorCode;

    /**
     * Per-field messages of a validation error (`errors` in the body).
     *
     * @var array<string, list<string>>|null
     */
    public readonly ?array $errors;

    /** The decoded body, or the raw text when it isn't JSON. */
    public readonly mixed $body;

    /**
     * Response headers, keyed by lowercase name.
     *
     * @var array<string, string>
     */
    public readonly array $headers;

    /**
     * @param array<string, string> $headers
     */
    public function __construct(int $status, mixed $body, array $headers = [], ?string $message = null, ?\Throwable $previous = null)
    {
        [$parsedMessage, $code, $errors] = self::readError($body);
        parent::__construct($message ?? $parsedMessage ?? "Request failed with status {$status}", $status, $previous);
        $this->status = $status;
        $this->errorCode = $code;
        $this->errors = $errors;
        $this->body = $body;
        $this->headers = $headers;
    }

    /**
     * The exception class that matches the status.
     *
     * @param array<string, string> $headers
     */
    public static function from(int $status, mixed $body, array $headers = []): self
    {
        return match (true) {
            $status === 401 => new AuthenticationException($status, $body, $headers),
            $status === 403 => new PermissionDeniedException($status, $body, $headers),
            $status === 404 => new NotFoundException($status, $body, $headers),
            $status === 409 => new ConflictException($status, $body, $headers),
            $status === 422 => new ValidationException($status, $body, $headers),
            $status === 429 => new RateLimitException($status, $body, $headers),
            $status >= 500 => new InternalServerException($status, $body, $headers),
            default => new self($status, $body, $headers),
        };
    }

    /**
     * @return array{0: ?string, 1: ?string, 2: ?array<string, list<string>>}
     */
    private static function readError(mixed $body): array
    {
        if (!is_array($body)) {
            if (!is_string($body) || $body === '') {
                return [null, null, null];
            }

            return [function_exists('mb_substr') ? mb_substr($body, 0, 500) : substr($body, 0, 500), null, null];
        }
        // The LLM routes answer in the OpenAI format: {"error": {"message", "code"}}.
        $nested = isset($body['error']) && is_array($body['error']) ? $body['error'] : [];

        $message = is_string($body['message'] ?? null) ? $body['message'] : null;
        $message ??= is_string($nested['message'] ?? null) ? $nested['message'] : null;
        $code = is_string($body['error_code'] ?? null) ? $body['error_code'] : null;
        $code ??= is_string($nested['code'] ?? null) ? $nested['code'] : null;
        $errors = isset($body['errors']) && is_array($body['errors']) ? $body['errors'] : null;

        return [$message, $code, $errors];
    }
}
