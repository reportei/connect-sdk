# Reportei Connect for Python

Official Python client for the [Reportei Connect API](https://developers.reportei.com/connect): customers, integration sessions, metrics, ads, posts, media, toolkits and webhooks, with types for every request and response.

No account or API key yet? Start with the [implementation guide](https://app.connect.reportei.com/provision.md), written for coding agents: it creates the account, gets the key and ends with a real metric.

```bash
pip install reportei-connect
```

Python 3.9 or newer. Sync (`Connect`) and async (`AsyncConnect`) clients, built on `httpx`.

## First call

```python
from reportei_connect import Connect

client = Connect()  # reads REPORTEI_CONNECT_API_KEY

customer = client.customers.create_customer(name="Padaria Central")["customer"]
scoped = client.with_customer_token(customer["api_token"])

session = scoped.customer_integrations.create_integration_session(
    redirect_url="https://your-app.com/connected",
)["integration_session"]
print(session["session_link"])
```

`api_token` comes back only when the customer is created: store it. Operations scoped to one customer need it, through `client.with_customer_token(token)` or `request_options={"customer_token": token}` in the call; without it the SDK refuses the call before sending it.

The async client has the same methods, awaited:

```python
from reportei_connect import AsyncConnect

async with AsyncConnect() as client:
    page = await client.customers.list_customers(per_page=50)
```

## Methods

One attribute per tag of the API reference, one method per operation, named after its `operationId` in snake case: `client.customers.list_customers()`, `client.ads.create_ads(...)`, `client.webhooks.list_webhook_endpoints()`. Path parameters come first, positionally; the query and body fields follow as keyword arguments; the call options go in `request_options`. Responses are the parsed JSON, typed with `TypedDict`s from `reportei_connect.types`.

Paginated lists also have an `..._all` method that walks every page:

```python
for customer in client.customers.list_customers_all(per_page=100):
    print(customer["name"])
```

On `AsyncConnect`, iterate it with `async for`.

## Errors

Every refusal of the API raises an `APIError` subclass with `status_code`, `error_code` (stable: branch on it) and `message`: `AuthenticationError` (401), `PermissionDeniedError` (403, also for a resource that doesn't exist), `NotFoundError`, `ConflictError` (409), `ValidationError` (422, with `errors` per field), `RateLimitError` (429, with `retry_after`, `window` and `limit`) and `InternalServerError` (5xx). A request that never got an answer raises `APIConnectionError` or `APITimeoutError`. All of them derive from `ConnectError`.

## Retries, timeouts and idempotency

GET and DELETE calls, and writes that carry an `Idempotency-Key`, are retried up to 2 times on a network failure, 429, 502, 503 or 504, honouring `Retry-After` (a wait over 60 seconds isn't retried). Operations that accept an `Idempotency-Key` get a random one when you don't pass `idempotency_key`, and keep it across retries. Each attempt times out after 60 seconds.

```python
client = Connect(max_retries=3, timeout=30.0, locale="pt-BR")
response = client.posts.with_response.create_post(**params, request_options={"idempotency_key": "campaign-42"})
response.idempotent_replay  # True when Connect returned the stored result of the same key
```

`with_response` gives every method of a resource returning an `APIResponse`, with `data`, `status_code`, `headers` and `idempotent_replay`.

## Webhooks

```python
from reportei_connect import verify_webhook

event = verify_webhook(raw_body, headers.get("Connect-Signature"), os.environ["CONNECT_WEBHOOK_SECRET"])
```

Pass the body exactly as received, as `bytes`. `verify_webhook` checks every `v1` signature (two during a secret rotation) in constant time and refuses a timestamp more than 5 minutes off, raising `WebhookVerificationError`. It is also available as `client.webhooks.verify(...)`.

## Client options

| Option | Default | |
|---|---|---|
| `api_key` | `REPORTEI_CONNECT_API_KEY` | The merchant's API key. |
| `customer_token` | | Sent as `x-customer-token`. |
| `base_url` | `https://connect.reportei.com/api` | Also read from `REPORTEI_CONNECT_BASE_URL`. |
| `timeout` | `60.0` | Seconds per attempt. |
| `max_retries` | `2` | |
| `locale` | | `Accept-Language`, such as `pt-BR`. |
| `default_headers` | | Added to every call. |
| `http_client` | a new `httpx.Client` | An `httpx.AsyncClient` for `AsyncConnect`. |

`client.with_options(...)` returns a copy with some options replaced, sharing the HTTP connections. Close them with `client.close()` (`await client.close()` on the async client) or use the client in a `with` block.

The LLM gateway (`/llm`) speaks the OpenAI format: use the OpenAI SDK with `base_url="https://connect.reportei.com/api/llm"`.

The resources and types are generated from the API's [OpenAPI document](https://connect.reportei.com/openapi.json), so they follow the [API reference](https://developers.reportei.com/connect) one to one.
