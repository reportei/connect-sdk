<?php

declare(strict_types=1);

namespace Reportei\Connect\Tests;

use GuzzleHttp\Client;
use GuzzleHttp\Exception\ConnectException as GuzzleConnectException;
use GuzzleHttp\Handler\MockHandler;
use GuzzleHttp\HandlerStack;
use GuzzleHttp\Middleware;
use GuzzleHttp\Psr7\Request;
use GuzzleHttp\Psr7\Response;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Psr\Http\Message\RequestInterface;
use Reportei\Connect\ApiResponse;
use Reportei\Connect\Connect;
use Reportei\Connect\Exceptions\ApiException;
use Reportei\Connect\Exceptions\AuthenticationException;
use Reportei\Connect\Exceptions\ConflictException;
use Reportei\Connect\Exceptions\ConnectException;
use Reportei\Connect\Exceptions\ConnectionException;
use Reportei\Connect\Exceptions\InternalServerException;
use Reportei\Connect\Exceptions\PermissionDeniedException;
use Reportei\Connect\Exceptions\RateLimitException;
use Reportei\Connect\Exceptions\TimeoutException;
use Reportei\Connect\Exceptions\ValidationException;
use Reportei\Connect\Exceptions\WebhookVerificationException;
use Reportei\Connect\Generated\WebhookEventType;
use Reportei\Connect\Webhook;

final class ClientTest extends TestCase
{
    private const UUID = '/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/';

    /** @var \ArrayObject<int, array{request: RequestInterface}> */
    private \ArrayObject $sent;

    protected function setUp(): void
    {
        $this->sent = new \ArrayObject();
        foreach (['REPORTEI_CONNECT_API_KEY', 'REPORTEI_CONNECT_BASE_URL'] as $name) {
            putenv($name);
            unset($_ENV[$name], $_SERVER[$name]);
        }
    }

    // Authentication

    public function testSendsTheApiKeyAsABearerToken(): void
    {
        $c = $this->client([$this->reply(body: ['data' => [], 'meta' => []])]);
        $c->customers->listCustomers();

        $this->assertSame('Bearer sk_test', $this->request(0)->getHeaderLine('Authorization'));
        $this->assertStringStartsWith('reportei-connect-php/', $this->request(0)->getHeaderLine('User-Agent'));
        $this->assertSame('https://connect.reportei.com/api/customers', (string) $this->request(0)->getUri());
    }

    public function testReadsTheKeyFromTheEnvironment(): void
    {
        putenv('REPORTEI_CONNECT_API_KEY=sk_env');
        try {
            $this->assertInstanceOf(Connect::class, new Connect());
        } finally {
            putenv('REPORTEI_CONNECT_API_KEY');
        }

        $this->expectException(ConnectException::class);
        new Connect();
    }

    public function testReadsTheBaseUrlFromTheEnvironment(): void
    {
        putenv('REPORTEI_CONNECT_BASE_URL=http://localhost:8000/api/');
        try {
            $c = $this->client([$this->reply(body: ['data' => []])]);
            $c->customers->listCustomers();
        } finally {
            putenv('REPORTEI_CONNECT_BASE_URL');
        }

        $this->assertSame('http://localhost:8000/api/customers', (string) $this->request(0)->getUri());
    }

    public function testSendsTheCustomerTokenOnlyOnCustomerOperations(): void
    {
        $c = $this->client([$this->reply(), $this->reply(body: ['data' => [], 'meta' => []])]);
        $scoped = $c->withCustomerToken('ct_123');
        $scoped->customers->getCustomerSettings();
        $scoped->customers->listCustomers();

        $this->assertSame('ct_123', $this->request(0)->getHeaderLine('x-customer-token'));
        $this->assertFalse($this->request(1)->hasHeader('x-customer-token'));
        $this->assertInstanceOf(TestConnect::class, $scoped);
    }

    public function testRefusesACustomerOperationWithoutACustomerTokenBeforeCallingTheApi(): void
    {
        $c = $this->client([]);
        try {
            $c->customers->getCustomerSettings();
            $this->fail('Expected a ConnectException');
        } catch (ConnectException $e) {
            $this->assertStringContainsString('withCustomerToken', $e->getMessage());
        }
        $this->assertCount(0, $this->sent);
    }

    public function testTakesTheCustomerTokenPerCall(): void
    {
        $c = $this->client([$this->reply()]);
        $c->customers->getCustomerSettings(['customerToken' => 'ct_call']);

        $this->assertSame('ct_call', $this->request(0)->getHeaderLine('x-customer-token'));
    }

    public function testKeepsTheKeysOutOfDumps(): void
    {
        $c = $this->client([])->withCustomerToken('ct_secret');

        ob_start();
        var_dump($c);
        var_dump($c->customers);
        print_r($c);
        $dump = (string) ob_get_clean();

        $this->assertStringNotContainsString('sk_test', $dump);
        $this->assertStringNotContainsString('ct_secret', $dump);
        $this->assertStringContainsString('[redacted]', $dump);
    }

    // Requests

    public function testPutsPathParamsInThePathQueryParamsInTheQueryAndTheRestInTheBody(): void
    {
        $c = $this->client([$this->reply(body: ['data' => []]), $this->reply(201)]);
        $c->customers->listCustomers(['page' => 2, 'per_page' => 50, 'descending' => true, 'name' => 'Ana']);
        $c->customers->updateCustomer('c-1', ['name' => 'Novo nome']);

        $query = $this->query(0);
        $this->assertSame('2', $query['page']);
        $this->assertSame('1', $query['descending']);
        $this->assertSame('Ana', $query['name']);
        $this->assertSame('', (string) $this->request(0)->getBody());

        $this->assertSame('PUT', $this->request(1)->getMethod());
        $this->assertSame('/api/customers/c-1', $this->request(1)->getUri()->getPath());
        $this->assertSame(['name' => 'Novo nome'], json_decode((string) $this->request(1)->getBody(), true));
        $this->assertSame('application/json', $this->request(1)->getHeaderLine('Content-Type'));
    }

    public function testSendsListsAsRepeatedKeysAndSkipsNulls(): void
    {
        $c = $this->client([$this->reply(body: ['data' => []])]);
        $c->customers->listCustomersWithIntegrations(['integrations' => ['facebook', 'instagram'], 'name' => null]);

        $this->assertSame('integrations%5B%5D=facebook&integrations%5B%5D=instagram', $this->request(0)->getUri()->getQuery());
    }

    public function testSendsAcceptLanguageFromTheClientOrTheCall(): void
    {
        $c = $this->client([$this->reply(body: ['data' => []]), $this->reply(body: ['data' => []])], locale: 'pt-BR');
        $c->toolkits->listToolkits();
        $c->toolkits->listToolkits([], ['locale' => 'es']);

        $this->assertSame('pt-BR', $this->request(0)->getHeaderLine('Accept-Language'));
        $this->assertSame('es', $this->request(1)->getHeaderLine('Accept-Language'));
    }

    public function testUploadsAFileAsMultipart(): void
    {
        $c = $this->client([$this->reply(201)]);
        $c->withCustomerToken('ct')->media->createMedia(['file' => "\x01\x02\x03"]);

        $request = $this->request(0);
        $this->assertStringStartsWith('multipart/form-data; boundary=', $request->getHeaderLine('Content-Type'));
        $body = (string) $request->getBody();
        $this->assertStringContainsString('name="file"; filename="file"', $body);
        $this->assertStringContainsString("\x01\x02\x03", $body);
        $this->assertMatchesRegularExpression(self::UUID, $request->getHeaderLine('Idempotency-Key'));
    }

    public function testUploadsAFileFromDiskWithItsName(): void
    {
        $path = tempnam(sys_get_temp_dir(), 'connect');
        file_put_contents($path, 'bytes');
        try {
            $c = $this->client([$this->reply(201)]);
            $c->withCustomerToken('ct')->media->createMedia(['file' => new \SplFileInfo($path)]);
            $c2 = $this->client([$this->reply(201)]);
            $c2->withCustomerToken('ct')->media->createMedia(['file' => ['contents' => 'abc', 'filename' => 'photo.jpg']]);
        } finally {
            unlink($path);
        }

        $this->assertStringContainsString('filename="' . basename($path) . '"', (string) $this->request(0)->getBody());
        $this->assertStringContainsString('filename="photo.jpg"', (string) $this->request(1)->getBody());
    }

    public function testSendsAnUploadPartAsRawBytes(): void
    {
        $c = $this->client([$this->reply(204)]);
        $result = $c->withCustomerToken('ct')->media->putMediaUploadPart('u-1', 1, "\x09\x09");

        $this->assertNull($result);
        $this->assertSame('/api/media/uploads/u-1/parts/1', $this->request(0)->getUri()->getPath());
        $this->assertSame('application/octet-stream', $this->request(0)->getHeaderLine('Content-Type'));
        $this->assertSame("\x09\x09", (string) $this->request(0)->getBody());
    }

    public function testRefusesAnUnknownOption(): void
    {
        $c = $this->client([]);
        $this->expectException(ConnectException::class);
        $this->expectExceptionMessage('idempotency_key');
        $c->customers->listCustomers([], ['idempotency_key' => 'x']);
    }

    // Idempotency and retries

    public function testGeneratesOneIdempotencyKeyAndReusesItOnEveryRetry(): void
    {
        $c = $this->client([$this->reply(503), $this->reply(503), $this->reply(202, ['post' => []])]);
        $c->withCustomerToken('ct')->posts->createPost(['external_reference' => 'r-1'], ['maxRetries' => 2]);

        $this->assertCount(3, $this->sent);
        $keys = array_map(fn (int $i) => $this->request($i)->getHeaderLine('Idempotency-Key'), [0, 1, 2]);
        $this->assertMatchesRegularExpression(self::UUID, $keys[0]);
        $this->assertCount(1, array_unique($keys));
        $this->assertSame((string) $this->request(0)->getBody(), (string) $this->request(2)->getBody());
    }

    public function testUsesTheKeyYouPass(): void
    {
        $c = $this->client([$this->reply(202)]);
        $c->withCustomerToken('ct')->posts->createPost([], ['idempotencyKey' => 'my-key']);

        $this->assertSame('my-key', $this->request(0)->getHeaderLine('Idempotency-Key'));
    }

    public function testReportsAnIdempotentReplay(): void
    {
        $c = $this->client([$this->reply(200, ['post' => ['status' => 'queued']], ['Idempotent-Replay' => 'true'])]);
        $response = $c->withCustomerToken('ct')->posts->withResponse()->createPost([]);

        $this->assertInstanceOf(ApiResponse::class, $response);
        $this->assertTrue($response->idempotentReplay);
        $this->assertSame(200, $response->status);
        $this->assertSame('queued', $response->data['post']['status']);
        $this->assertSame('true', $response->header('Idempotent-Replay'));
    }

    public function testDoesNotRetryAWriteWithoutAnIdempotencyKey(): void
    {
        $c = $this->client([$this->reply(503), $this->reply(201)]);
        $this->expectException(InternalServerException::class);
        try {
            $c->customers->createCustomer(['name' => 'A']);
        } finally {
            $this->assertCount(1, $this->sent);
        }
    }

    public function testDoesNotRetryAWriteOnARouteThatIgnoresTheKey(): void
    {
        $c = $this->client([$this->reply(503), $this->reply(201)]);
        $this->expectException(InternalServerException::class);
        try {
            $c->customers->createCustomer(['name' => 'A'], ['idempotencyKey' => 'k-1']);
        } finally {
            $this->assertCount(1, $this->sent);
        }
    }

    public function testRetriesAGetAfterANetworkFailure(): void
    {
        $c = $this->client([$this->networkError('fetch failed'), $this->reply(body: ['data' => []])]);
        $c->customers->listCustomers();

        $this->assertCount(2, $this->sent);
        $this->assertCount(1, $c->sleeps);
        $this->assertGreaterThanOrEqual(0.375, $c->sleeps[0]);
        $this->assertLessThanOrEqual(0.5, $c->sleeps[0]);
    }

    public function testGivesUpAfterMaxRetries(): void
    {
        $c = $this->client([$this->networkError('down'), $this->networkError('down'), $this->networkError('down')]);
        try {
            $c->customers->listCustomers();
            $this->fail('Expected a ConnectionException');
        } catch (ConnectionException $e) {
            $this->assertNotInstanceOf(TimeoutException::class, $e);
            $this->assertStringContainsString('https://connect.reportei.com', $e->getMessage());
        }
        $this->assertCount(3, $this->sent);
        $this->assertCount(2, $c->sleeps);
    }

    public function testReportsATimeout(): void
    {
        $c = $this->client([$this->networkError('Operation timed out after 1000 milliseconds', 28)], maxRetries: 0);
        $this->expectException(TimeoutException::class);
        $c->customers->listCustomers();
    }

    public function testDoesNotWaitWhenRetryAfterAsksForMoreThanAMinute(): void
    {
        $fixture = $this->fixtures()['errors']['rate_limited'];
        $c = $this->client([$this->reply(429, $fixture['body'], ['Retry-After' => '120'])]);
        try {
            $c->customers->listCustomers();
            $this->fail('Expected a RateLimitException');
        } catch (RateLimitException) {
        }
        $this->assertCount(1, $this->sent);
        $this->assertSame([], $c->sleeps);
    }

    public function testHonoursAShortRetryAfter(): void
    {
        $c = $this->client([$this->reply(429, [], ['Retry-After' => '0']), $this->reply(body: ['data' => []])]);
        $c->customers->listCustomers();

        $this->assertCount(2, $this->sent);
        $this->assertSame([0.0], $c->sleeps);
    }

    // Errors

    /**
     * @return iterable<string, array{string, array<string, mixed>}>
     */
    public static function errorFixtures(): iterable
    {
        foreach (self::fixtures()['errors'] as $name => $error) {
            yield $name => [$name, $error];
        }
    }

    /**
     * @param array<string, mixed> $error
     */
    #[DataProvider('errorFixtures')]
    public function testMapsTheStatusToAnExceptionClass(string $name, array $error): void
    {
        $classes = [
            'AuthenticationError' => AuthenticationException::class,
            'PermissionDeniedError' => PermissionDeniedException::class,
            'ConflictError' => ConflictException::class,
            'ValidationError' => ValidationException::class,
            'RateLimitError' => RateLimitException::class,
            'InternalServerError' => InternalServerException::class,
        ];
        $headers = $error['headers'] ?? [];
        $headers['Retry-After'] = '120';
        $c = $this->client([$this->reply($error['status'], $error['body'], $headers)]);

        try {
            $c->customers->listCustomers();
            $this->fail('Expected an ApiException');
        } catch (ApiException $e) {
            $this->assertInstanceOf($classes[$error['class']], $e);
            $this->assertSame($error['status'], $e->status);
            $this->assertSame($error['body']['error_code'], $e->errorCode);
            $this->assertSame($error['body']['message'], $e->getMessage());
            if ($name === 'validation') {
                $this->assertSame($error['body']['errors'], $e->errors);
            }
            if ($name === 'rate_limited') {
                $this->assertInstanceOf(RateLimitException::class, $e);
                $this->assertSame(42, $e->retryAfter);
                $this->assertSame('minute', $e->window);
                $this->assertSame(60, $e->limit);
            }
        }
    }

    public function testDoesNotFollowRedirects(): void
    {
        $c = $this->client([
            $this->reply(302, null, ['Location' => 'https://elsewhere.example/steal']),
            $this->reply(),
        ])->withCustomerToken('ct_secret');

        try {
            $c->customers->listCustomers();
            $this->fail('A redirect must not succeed');
        } catch (ApiException $e) {
            $this->assertSame(302, $e->status);
        }
        $this->assertCount(1, $this->sent);
    }

    public function testReadsTheOpenAiErrorFormat(): void
    {
        $body = ['error' => ['message' => 'No key for this provider.', 'type' => 'invalid_request_error', 'code' => 'llm_credential_missing']];
        $c = $this->client([$this->reply(400, $body)]);
        try {
            $c->customers->listCustomers();
            $this->fail('Expected an ApiException');
        } catch (ApiException $e) {
            $this->assertSame(ApiException::class, $e::class);
            $this->assertSame('llm_credential_missing', $e->errorCode);
            $this->assertSame('No key for this provider.', $e->getMessage());
        }
    }

    public function testKeepsABodyThatIsNotJson(): void
    {
        $c = $this->client([new Response(502, ['Content-Type' => 'text/html'], '<html>Bad gateway</html>')], maxRetries: 0);
        try {
            $c->customers->listCustomers();
            $this->fail('Expected an ApiException');
        } catch (InternalServerException $e) {
            $this->assertSame('<html>Bad gateway</html>', $e->body);
            $this->assertSame('<html>Bad gateway</html>', $e->getMessage());
        }
    }

    // Pagination

    /**
     * @return iterable<string, array{string}>
     */
    public static function paginationStyles(): iterable
    {
        foreach (['page', 'ads_page', 'cursor_paging', 'cursor_next'] as $style) {
            yield $style => [$style];
        }
    }

    #[DataProvider('paginationStyles')]
    public function testWalksEveryPage(string $style): void
    {
        $fixture = self::fixtures()['pagination'][$style];
        $c = $this->client(array_map(fn (array $page) => $this->reply(body: $page), $fixture['pages']));
        $scoped = $c->withCustomerToken('ct');
        $items = match ($style) {
            'page' => $c->customers->listCustomersAll(['per_page' => 2]),
            'ads_page' => $scoped->ads->listAdsCampaignsAll(['customer_integration' => 'ci-1']),
            'cursor_paging' => $scoped->ads->listAdsCreativeLibraryAll(['customer_integration' => 'ci-1']),
            'cursor_next' => $scoped->posts->listInstagramAudiosAll(['customer_integration' => 'ci-1']),
        };

        $ids = [];
        foreach ($items as $item) {
            $ids[] = $item['uuid'] ?? $item['id'];
        }

        $this->assertSame($fixture['items'], $ids);
        $this->assertCount(count($fixture['pages']), $this->sent);
        foreach ($fixture['requests'] as $i => $expected) {
            $query = $this->query($i);
            if ($expected === '') {
                $this->assertArrayNotHasKey('after', $query);
                continue;
            }
            [$key, $value] = explode('=', $expected, 2);
            $this->assertSame($value, $query[$key] ?? null);
        }
    }

    public function testPaginatesThroughWithResponse(): void
    {
        $fixture = self::fixtures()['pagination']['page'];
        $c = $this->client(array_map(fn (array $page) => $this->reply(body: $page), $fixture['pages']));

        $ids = array_map(fn (array $c) => $c['uuid'], iterator_to_array($c->customers->withResponse()->listCustomersAll(), false));
        $this->assertSame($fixture['items'], $ids);
    }

    // Webhooks

    /**
     * @return iterable<string, array{array<string, mixed>}>
     */
    public static function signatureCases(): iterable
    {
        $signatures = json_decode((string) file_get_contents(__DIR__ . '/../../fixtures/webhook-signatures.json'), true);
        foreach ($signatures['cases'] as $case) {
            yield $case['name'] => [$case];
        }
    }

    /**
     * @param array<string, mixed> $case
     */
    #[DataProvider('signatureCases')]
    public function testVerifiesWebhookSignatures(array $case): void
    {
        if (!$case['valid']) {
            $this->expectException(WebhookVerificationException::class);
        }
        $event = Webhook::verify($case['payload'], $case['header'], $case['secret'], now: $case['now']);
        $this->assertStringStartsWith('evt_', $event['id']);
    }

    public function testVerifiesOnTheWebhooksResource(): void
    {
        $valid = self::signatureCases()->current()[0];
        $c = new Connect(apiKey: 'sk_test');

        $event = $c->webhooks->verify($valid['payload'], $valid['header'], $valid['secret'], now: $valid['now']);
        $this->assertSame(WebhookEventType::POST_PUBLISHED, $event['type']);
        $this->assertContains($event['type'], WebhookEventType::ALL);
    }

    // Helpers

    /**
     * @param list<Response|\Throwable> $replies
     */
    private function client(array $replies, int $maxRetries = 2, ?string $locale = null): TestConnect
    {
        $stack = HandlerStack::create(new MockHandler($replies));
        $stack->push(Middleware::history($this->sent));

        return new TestConnect(
            apiKey: 'sk_test',
            maxRetries: $maxRetries,
            locale: $locale,
            httpClient: new Client(['handler' => $stack]),
        );
    }

    /**
     * @param array<string, string> $headers
     */
    private function reply(int $status = 200, mixed $body = [], array $headers = []): Response
    {
        return new Response(
            $status,
            ['Content-Type' => 'application/json'] + $headers,
            $status === 204 ? '' : json_encode($body === [] ? new \stdClass() : $body, JSON_THROW_ON_ERROR),
        );
    }

    private function networkError(string $message, ?int $errno = null): GuzzleConnectException
    {
        return new GuzzleConnectException($message, new Request('GET', '/'), null, $errno === null ? [] : ['errno' => $errno]);
    }

    private function request(int $index): RequestInterface
    {
        return $this->sent[$index]['request'];
    }

    /**
     * @return array<string, string>
     */
    private function query(int $index): array
    {
        parse_str($this->request($index)->getUri()->getQuery(), $query);

        return $query;
    }

    /**
     * @return array<string, mixed>
     */
    private static function fixtures(): array
    {
        return json_decode((string) file_get_contents(__DIR__ . '/../../fixtures/responses.json'), true);
    }
}
