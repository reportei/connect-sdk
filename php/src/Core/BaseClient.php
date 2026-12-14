<?php

declare(strict_types=1);

namespace Reportei\Connect\Core;

use GuzzleHttp\Client as GuzzleClient;
use GuzzleHttp\ClientInterface;
use GuzzleHttp\Exception\BadResponseException;
use GuzzleHttp\Exception\GuzzleException;
use GuzzleHttp\Psr7\Request;
use Psr\Http\Message\ResponseInterface;
use Reportei\Connect\ApiResponse;
use Reportei\Connect\Connect;
use Reportei\Connect\Exceptions\ApiException;
use Reportei\Connect\Exceptions\ConnectException;
use Reportei\Connect\Exceptions\ConnectionException;
use Reportei\Connect\Exceptions\TimeoutException;

/**
 * Configuration, request building and retries shared by every resource.
 *
 * @phpstan-type OperationSpec array{
 *     method: string,
 *     path: string,
 *     query: list<string>,
 *     body: 'json'|'multipart'|'binary'|null,
 *     files: list<string>,
 *     idempotency: 'required'|'optional'|null,
 *     auth: bool,
 *     customerToken: bool
 * }
 * @phpstan-type RequestOptions array{
 *     idempotencyKey?: string,
 *     customerToken?: string,
 *     locale?: string,
 *     timeout?: float,
 *     maxRetries?: int,
 *     headers?: array<string, string>
 * }
 */
abstract class BaseClient
{
    public const DEFAULT_BASE_URL = 'https://connect.reportei.com/api';

    private const RETRY_STATUSES = [429, 502, 503, 504];
    private const MAX_RETRY_AFTER_SECONDS = 60;
    private const OPTION_KEYS = ['idempotencyKey', 'customerToken', 'locale', 'timeout', 'maxRetries', 'headers'];

    private string $apiKey;
    private ?string $customerToken;
    private string $baseUrl;
    private float $timeout;
    private int $maxRetries;
    private ?string $locale;
    /** @var array<string, string> */
    private array $defaultHeaders;
    private ClientInterface $http;

    /**
     * @param string|null $apiKey The merchant's API key. Defaults to the `REPORTEI_CONNECT_API_KEY` environment variable.
     * @param string|null $customerToken Sent as `x-customer-token` on the operations scoped to one customer.
     * @param string|null $baseUrl Defaults to `REPORTEI_CONNECT_BASE_URL`, then `https://connect.reportei.com/api`.
     * @param float $timeout Seconds before giving up on each attempt.
     * @param int $maxRetries Retries on a network failure, 429, 502, 503 or 504.
     * @param string|null $locale `Accept-Language` on every call, such as `pt-BR`.
     * @param array<string, string> $defaultHeaders Headers added to every call.
     * @param ClientInterface|null $httpClient A Guzzle client, for proxies or tests.
     *
     * @throws ConnectException When no API key is given or found in the environment.
     */
    public function __construct(
        #[\SensitiveParameter] ?string $apiKey = null,
        #[\SensitiveParameter] ?string $customerToken = null,
        ?string $baseUrl = null,
        float $timeout = 60.0,
        int $maxRetries = 2,
        ?string $locale = null,
        array $defaultHeaders = [],
        ?ClientInterface $httpClient = null,
    ) {
        $apiKey ??= self::env('REPORTEI_CONNECT_API_KEY');
        if ($apiKey === null || $apiKey === '') {
            throw new ConnectException(
                'Missing API key: pass apiKey: or set the REPORTEI_CONNECT_API_KEY environment variable.',
            );
        }

        $this->apiKey = $apiKey;
        $this->customerToken = $customerToken;
        $this->baseUrl = rtrim($baseUrl ?? self::env('REPORTEI_CONNECT_BASE_URL') ?? self::DEFAULT_BASE_URL, '/');
        $this->timeout = $timeout;
        $this->maxRetries = $maxRetries;
        $this->locale = $locale;
        $this->defaultHeaders = $defaultHeaders;
        $this->http = $httpClient ?? new GuzzleClient();

        $this->bootResources();
    }

    /**
     * A copy of this client that sends `x-customer-token` on the operations scoped to one customer.
     */
    public function withCustomerToken(#[\SensitiveParameter] string $customerToken): static
    {
        return $this->withOptions(customerToken: $customerToken);
    }

    /**
     * A copy of this client with some options replaced. Arguments left out keep their value.
     *
     * @param array<string, string>|null $defaultHeaders
     */
    public function withOptions(
        #[\SensitiveParameter] ?string $apiKey = null,
        #[\SensitiveParameter] ?string $customerToken = null,
        ?string $baseUrl = null,
        ?float $timeout = null,
        ?int $maxRetries = null,
        ?string $locale = null,
        ?array $defaultHeaders = null,
        ?ClientInterface $httpClient = null,
    ): static {
        return new static(
            apiKey: $apiKey ?? $this->apiKey,
            customerToken: $customerToken ?? $this->customerToken,
            baseUrl: $baseUrl ?? $this->baseUrl,
            timeout: $timeout ?? $this->timeout,
            maxRetries: $maxRetries ?? $this->maxRetries,
            locale: $locale ?? $this->locale,
            defaultHeaders: $defaultHeaders ?? $this->defaultHeaders,
            httpClient: $httpClient ?? $this->http,
        );
    }

    /**
     * Keeps the API key and the customer token out of `var_dump()` and `print_r()`.
     *
     * @return array<string, mixed>
     */
    public function __debugInfo(): array
    {
        return [
            'apiKey' => '[redacted]',
            'customerToken' => $this->customerToken === null ? null : '[redacted]',
            'baseUrl' => $this->baseUrl,
            'timeout' => $this->timeout,
            'maxRetries' => $this->maxRetries,
            'locale' => $this->locale,
            'defaultHeaders' => array_keys($this->defaultHeaders),
        ];
    }

    /**
     * Creates the resource properties. Implemented by the generated code.
     */
    abstract protected function bootResources(): void;

    /**
     * Sends one operation, retrying when it is safe to.
     *
     * @internal Called by the generated resources.
     *
     * @param OperationSpec $spec
     * @param array<string, string|int> $pathParams
     * @param array<string, mixed> $params Query and body fields together.
     * @param RequestOptions $options
     * @param mixed $data The body of a binary operation.
     *
     * @throws ConnectException
     */
    public function request(array $spec, array $pathParams = [], array $params = [], array $options = [], mixed $data = null): ApiResponse
    {
        $unknown = array_diff(array_keys($options), self::OPTION_KEYS);
        if ($unknown !== []) {
            throw new ConnectException(sprintf(
                'Unknown request option(s): %s. Expected: %s.',
                implode(', ', $unknown),
                implode(', ', self::OPTION_KEYS),
            ));
        }

        $method = $spec['method'];
        $customerToken = $options['customerToken'] ?? $this->customerToken;
        if ($spec['customerToken'] && ($customerToken === null || $customerToken === '')) {
            throw new ConnectException(sprintf(
                '%s %s needs the customer\'s token: use $client->withCustomerToken($token) or pass [\'customerToken\' => $token] in the options.',
                $method,
                $spec['path'],
            ));
        }

        $query = [];
        $bodyFields = [];
        foreach ($params as $key => $value) {
            if (in_array($key, $spec['query'], true)) {
                self::appendQuery($query, (string) $key, $value);
            } else {
                $bodyFields[$key] = $value;
            }
        }
        $url = $this->baseUrl . self::buildPath($spec['path'], $pathParams);
        if ($query !== []) {
            $url .= '?' . implode('&', $query);
        }

        $headers = [];
        self::setHeader($headers, 'Accept', 'application/json');
        self::setHeader($headers, 'User-Agent', 'reportei-connect-php/' . Connect::VERSION);
        foreach ($this->defaultHeaders as $name => $value) {
            self::setHeader($headers, $name, $value);
        }
        if ($spec['auth']) {
            self::setHeader($headers, 'Authorization', 'Bearer ' . $this->apiKey);
        }
        if ($spec['customerToken']) {
            self::setHeader($headers, 'x-customer-token', (string) $customerToken);
        }
        $locale = $options['locale'] ?? $this->locale;
        if ($locale !== null && $locale !== '') {
            self::setHeader($headers, 'Accept-Language', $locale);
        }
        $idempotencyKey = $options['idempotencyKey'] ?? ($spec['idempotency'] !== null ? self::uuid4() : null);
        if ($idempotencyKey !== null) {
            self::setHeader($headers, 'Idempotency-Key', $idempotencyKey);
        }

        $body = null;
        if ($spec['body'] === 'binary') {
            if ($data === null) {
                throw new ConnectException("{$method} {$spec['path']} needs the file contents");
            }
            self::setHeader($headers, 'Content-Type', 'application/octet-stream');
            $body = Uploads::stream($data);
        } elseif ($spec['body'] === 'multipart') {
            $body = Uploads::multipart($bodyFields, $spec['files']);
            self::setHeader($headers, 'Content-Type', 'multipart/form-data; boundary=' . $body->getBoundary());
        } elseif ($spec['body'] === 'json' && ($bodyFields !== [] || $method !== 'GET')) {
            self::setHeader($headers, 'Content-Type', 'application/json');
            $body = self::encodeJson($bodyFields);
        }

        foreach ($options['headers'] ?? [] as $name => $value) {
            self::setHeader($headers, $name, $value);
        }

        // A key on a route that ignores it would not stop the write from running twice.
        $retriable = $method === 'GET' || $method === 'DELETE' || ($spec['idempotency'] !== null && $idempotencyKey !== null);
        $maxRetries = $retriable ? (int) ($options['maxRetries'] ?? $this->maxRetries) : 0;
        $timeout = (float) ($options['timeout'] ?? $this->timeout);
        $request = new Request($method, $url, array_column($headers, 1, 0), $body);

        for ($attempt = 0; ; $attempt++) {
            if ($request->getBody()->isSeekable()) {
                $request->getBody()->rewind();
            }

            try {
                $response = $this->http->send($request, ['timeout' => $timeout, 'http_errors' => false, 'allow_redirects' => false]);
            } catch (BadResponseException $e) {
                $response = $e->getResponse();
            } catch (GuzzleException $e) {
                if ($attempt < $maxRetries) {
                    $this->sleep(self::backoff($attempt));
                    continue;
                }
                if (self::isTimeout($e)) {
                    throw new TimeoutException("Request timed out after {$timeout} s", 0, $e);
                }
                throw new ConnectionException("Could not reach {$this->origin()}: {$e->getMessage()}", 0, $e);
            }

            $status = $response->getStatusCode();
            $responseHeaders = self::headersOf($response);

            if ($status >= 200 && $status < 300) {
                $text = $status === 204 ? '' : (string) $response->getBody();

                return new ApiResponse(
                    data: $text === '' ? null : self::decodeJson($text),
                    status: $status,
                    headers: $responseHeaders,
                    idempotentReplay: ($responseHeaders['idempotent-replay'] ?? null) === 'true',
                );
            }

            $wait = self::retryDelay($responseHeaders['retry-after'] ?? null, $attempt);
            if ($attempt < $maxRetries && in_array($status, self::RETRY_STATUSES, true) && $wait !== null) {
                $this->sleep($wait);
                continue;
            }

            $text = (string) $response->getBody();
            throw ApiException::from($status, $text === '' ? null : self::decodeJson($text), $responseHeaders);
        }
    }

    /**
     * Waits between attempts. Overridable, so tests don't sleep.
     */
    protected function sleep(float $seconds): void
    {
        if ($seconds > 0) {
            usleep((int) round($seconds * 1_000_000));
        }
    }

    private function origin(): string
    {
        $parts = parse_url($this->baseUrl);
        if (!is_array($parts) || !isset($parts['host'])) {
            return $this->baseUrl;
        }

        return ($parts['scheme'] ?? 'https') . '://' . $parts['host'] . (isset($parts['port']) ? ':' . $parts['port'] : '');
    }

    /**
     * @param array<string, string|int> $values
     */
    private static function buildPath(string $template, array $values): string
    {
        return (string) preg_replace_callback('/\{([^}]+)\}/', static function (array $match) use ($values): string {
            $value = $values[$match[1]] ?? null;
            if ($value === null || $value === '') {
                throw new ConnectException("Missing path parameter {$match[1]}");
            }

            return rawurlencode((string) $value);
        }, $template);
    }

    /**
     * Lists become `key[]=a&key[]=b`; booleans "1"/"0", since Laravel's boolean rule refuses
     * "true"/"false"; objects are sent as JSON.
     *
     * @param list<string> $pairs
     */
    private static function appendQuery(array &$pairs, string $key, mixed $value): void
    {
        if ($value === null) {
            return;
        }
        if (is_array($value) && array_is_list($value)) {
            foreach ($value as $item) {
                if ($item !== null) {
                    $pairs[] = rawurlencode($key . '[]') . '=' . rawurlencode(self::queryValue($item));
                }
            }

            return;
        }
        $pairs[] = rawurlencode($key) . '=' . rawurlencode(self::queryValue($value));
    }

    private static function queryValue(mixed $value): string
    {
        return match (true) {
            is_bool($value) => $value ? '1' : '0',
            is_array($value), is_object($value) && !$value instanceof \Stringable => self::encodeJson($value),
            default => (string) $value,
        };
    }

    /**
     * @param array<string, array{0: string, 1: string}> $headers
     */
    private static function setHeader(array &$headers, string $name, string $value): void
    {
        $headers[strtolower($name)] = [$name, $value];
    }

    /**
     * @return array<string, string>
     */
    private static function headersOf(ResponseInterface $response): array
    {
        $headers = [];
        foreach ($response->getHeaders() as $name => $values) {
            $headers[strtolower((string) $name)] = implode(', ', $values);
        }

        return $headers;
    }

    private static function encodeJson(mixed $value): string
    {
        if ($value === []) {
            return '{}';
        }

        try {
            return json_encode($value, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_PRESERVE_ZERO_FRACTION | JSON_THROW_ON_ERROR);
        } catch (\JsonException $e) {
            throw new ConnectException("Could not encode the request as JSON: {$e->getMessage()}", 0, $e);
        }
    }

    private static function decodeJson(string $text): mixed
    {
        try {
            return json_decode($text, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException) {
            return $text;
        }
    }

    /**
     * Null when `Retry-After` asks for more than a minute: better to fail than to hang.
     */
    private static function retryDelay(?string $header, int $attempt): ?float
    {
        if ($header !== null && trim($header) !== '') {
            if (is_numeric($header)) {
                $seconds = (float) $header;

                return $seconds > self::MAX_RETRY_AFTER_SECONDS ? null : max(0.0, $seconds);
            }
            $date = strtotime($header);
            if ($date !== false) {
                $seconds = (float) ($date - time());

                return $seconds > self::MAX_RETRY_AFTER_SECONDS ? null : max(0.0, $seconds);
            }
        }

        return self::backoff($attempt);
    }

    private static function backoff(int $attempt): float
    {
        $base = min(0.5 * 2 ** $attempt, 8.0);

        return $base * (0.75 + mt_rand() / mt_getrandmax() * 0.25);
    }

    private static function isTimeout(GuzzleException $e): bool
    {
        $context = method_exists($e, 'getHandlerContext') ? $e->getHandlerContext() : [];
        // 28 is CURLE_OPERATION_TIMEDOUT.
        return ($context['errno'] ?? null) === 28 || stripos($e->getMessage(), 'timed out') !== false;
    }

    private static function uuid4(): string
    {
        $bytes = random_bytes(16);
        $bytes[6] = chr(ord($bytes[6]) & 0x0f | 0x40);
        $bytes[8] = chr(ord($bytes[8]) & 0x3f | 0x80);

        return vsprintf('%s%s-%s-%s-%s-%s%s%s', str_split(bin2hex($bytes), 4));
    }

    private static function env(string $name): ?string
    {
        $value = getenv($name);
        if (!is_string($value) || $value === '') {
            $value = $_ENV[$name] ?? $_SERVER[$name] ?? null;
        }

        return is_string($value) && $value !== '' ? $value : null;
    }
}
