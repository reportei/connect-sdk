# Reportei Connect for PHP

Official PHP client for the [Reportei Connect API](https://developers.reportei.com/connect): customers, integration sessions, metrics, ads, posts, media, toolkits and webhooks.

No account or API key yet? Start with the [implementation guide](https://app.connect.reportei.com/provision.md), written for coding agents: it creates the account, gets the key and ends with a real metric.

```bash
composer require reportei-connect/connect-php
```

PHP 8.1 or newer, with Guzzle 7.

## First call

```php
use Reportei\Connect\Connect;

$client = new Connect(); // reads REPORTEI_CONNECT_API_KEY

['customer' => $customer] = $client->customers->createCustomer(['name' => 'Padaria Central']);
$scoped = $client->withCustomerToken($customer['api_token']);

['integration_session' => $session] = $scoped->customerIntegrations->createIntegrationSession([
    'redirect_url' => 'https://your-app.com/connected',
]);
echo $session['session_link'];
```

`api_token` comes back only when the customer is created: store it. Operations scoped to one customer need it, through `$client->withCustomerToken($token)` or `['customerToken' => $token]` in the call options; without it the SDK refuses the call before sending it.

## Methods

One property per tag of the API reference, one method per operation, named after its `operationId`: `$client->customers->listCustomers()`, `$client->ads->createAds()`, `$client->webhooks->listWebhookEndpoints()`. Path parameters come first, then one array with the query and body fields, then the call options:

```php
$client->customers->updateCustomer($uuid, ['name' => 'Padaria Central'], ['locale' => 'pt-BR']);
```

Every method returns the decoded JSON as an associative array, or `null` when the API answers with no content. The PHPDoc of each method lists the fields it takes. A JSON object that must go out empty is `new \stdClass()`, since `[]` is sent as a list.

Files go as a string of bytes, a resource from `fopen()`, an `\SplFileInfo`, or `['contents' => ..., 'filename' => 'photo.jpg']`:

```php
$client->withCustomerToken($token)->media->createMedia(['file' => new \SplFileInfo('photo.jpg')]);
```

Paginated lists also have an `...All` method that walks every page:

```php
foreach ($client->customers->listCustomersAll(['per_page' => 100]) as $customer) {
    echo $customer['name'], PHP_EOL;
}
```

## Errors

Every refusal of the API throws an `ApiException` subclass, from `Reportei\Connect\Exceptions`, with `status`, `errorCode` (stable: branch on it) and `getMessage()`: `AuthenticationException` (401), `PermissionDeniedException` (403, also for a resource that doesn't exist), `NotFoundException`, `ConflictException` (409), `ValidationException` (422, with `errors` per field), `RateLimitException` (429, with `retryAfter`, `window` and `limit`) and `InternalServerException` (5xx). A request that never got an answer throws `ConnectionException` or `TimeoutException`. All of them extend `ConnectException`.

```php
try {
    $client->customers->createCustomer(['name' => '']);
} catch (ValidationException $e) {
    var_dump($e->errorCode, $e->errors);
}
```

## Retries, timeouts and idempotency

GET and DELETE calls, and writes that carry an `Idempotency-Key`, are retried up to 2 times on a network failure, 429, 502, 503 or 504, honouring `Retry-After` (a wait over 60 seconds isn't retried). Operations that accept an `Idempotency-Key` get a random one when you don't pass `idempotencyKey`, and keep it across retries. Each attempt times out after 60 seconds.

```php
$client = new Connect(maxRetries: 3, timeout: 30.0, locale: 'pt-BR');
$response = $client->posts->withResponse()->createPost($params, ['idempotencyKey' => 'campaign-42']);
$response->data;             // the decoded body
$response->idempotentReplay; // true when Connect returned the stored result of the same key
```

`withResponse()` makes the methods of a resource return a `Reportei\Connect\ApiResponse` with `data`, `status`, `headers` and `idempotentReplay`.

## Webhooks

```php
use Reportei\Connect\Webhook;

$event = Webhook::verify(file_get_contents('php://input'), $_SERVER['HTTP_CONNECT_SIGNATURE'] ?? null, $secret);
```

Pass the body exactly as received. `Webhook::verify()` (also `$client->webhooks->verify()`) checks every `v1` signature (two during a secret rotation) in constant time and refuses a timestamp more than 5 minutes off, throwing `WebhookVerificationException`. The event types are constants of `Reportei\Connect\Generated\WebhookEventType`.

## Client options

Named arguments of `new Connect(...)`, also accepted by `$client->withOptions(...)`, which returns a new client:

| Option | Default | |
|---|---|---|
| `apiKey` | `REPORTEI_CONNECT_API_KEY` | The merchant's API key. |
| `customerToken` | | Sent as `x-customer-token`. |
| `baseUrl` | `https://connect.reportei.com/api` | Also read from `REPORTEI_CONNECT_BASE_URL`. |
| `timeout` | `60.0` | Seconds per attempt. |
| `maxRetries` | `2` | |
| `locale` | | `Accept-Language`, such as `pt-BR`. |
| `defaultHeaders` | `[]` | Added to every call. |
| `httpClient` | `new GuzzleHttp\Client()` | Any `GuzzleHttp\ClientInterface`, for proxies or tests. |

The call options, the last argument of every method, are `idempotencyKey`, `customerToken`, `locale`, `timeout`, `maxRetries` and `headers`.

The LLM gateway (`/llm`) speaks the OpenAI format: use an OpenAI client with the base URL `https://connect.reportei.com/api/llm`.

The resources and types are generated from the API's [OpenAPI document](https://connect.reportei.com/openapi.json), so they follow the [API reference](https://developers.reportei.com/connect) one to one.
