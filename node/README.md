# Reportei Connect for Node.js

Official TypeScript client for the [Reportei Connect API](https://developers.reportei.com/connect): customers, integration sessions, metrics, ads, posts, media, toolkits and webhooks, with types for every request and response.

No account or API key yet? Start with the [implementation guide](https://app.connect.reportei.com/provision.md), written for coding agents: it creates the account, gets the key and ends with a real metric.

```bash
npm install @reportei/connect
```

Node 18 or newer. No runtime dependencies.

## First call

```ts
import { Connect } from "@reportei/connect";

const client = new Connect(); // reads REPORTEI_CONNECT_API_KEY

const { customer } = await client.customers.createCustomer({ name: "Padaria Central" });
const scoped = client.withCustomerToken(customer.api_token);

const { integration_session } = await scoped.customerIntegrations.createIntegrationSession({
  redirect_url: "https://your-app.com/connected",
});
console.log(integration_session.session_link);
```

`api_token` comes back only when the customer is created: store it. Operations scoped to one customer need it, through `client.withCustomerToken(token)` or `{ customerToken }` in the call options; without it the SDK refuses the call before sending it.

## Methods

One property per tag of the API reference, one method per operation, named after its `operationId`: `client.customers.listCustomers()`, `client.ads.createAds()`, `client.webhooks.listWebhookEndpoints()`. Path parameters come first, then one object with the query and body fields, then the call options.

Paginated lists also have an `...All` method that walks every page:

```ts
for await (const customer of client.customers.listCustomersAll({ per_page: 100 })) {
  console.log(customer.name);
}
```

## Errors

Every refusal of the API throws an `APIError` subclass with `status`, `errorCode` (stable: branch on it) and `message`: `AuthenticationError` (401), `PermissionDeniedError` (403, also for a resource that doesn't exist), `NotFoundError`, `ConflictError` (409), `ValidationError` (422, with `errors` per field), `RateLimitError` (429, with `retryAfter`, `window` and `limit`) and `InternalServerError` (5xx). A request that never got an answer throws `APIConnectionError` or `APITimeoutError`.

## Retries, timeouts and idempotency

GET and DELETE calls, and writes that carry an `Idempotency-Key`, are retried up to 2 times on a network failure, 429, 502, 503 or 504, honouring `Retry-After` (a wait over 60 seconds isn't retried). Operations that accept an `Idempotency-Key` get a random one when you don't pass `{ idempotencyKey }`, and keep it across retries. Each attempt times out after 60 seconds.

```ts
const client = new Connect({ maxRetries: 3, timeout: 30_000, locale: "pt-BR" });
const { data, response } = await client.posts.createPost(params, { idempotencyKey: "campaign-42" }).withResponse();
response.idempotentReplay; // true when Connect returned the stored result of the same key
```

## Webhooks

```ts
import { verifyWebhook } from "@reportei/connect";

const event = verifyWebhook(rawBody, req.headers["connect-signature"], process.env.CONNECT_WEBHOOK_SECRET!);
```

Pass the body exactly as received. `verifyWebhook` checks every `v1` signature (two during a secret rotation) in constant time and refuses a timestamp more than 5 minutes off, throwing `WebhookVerificationError`.

## Client options

| Option | Default | |
|---|---|---|
| `apiKey` | `REPORTEI_CONNECT_API_KEY` | The merchant's API key. |
| `customerToken` | | Sent as `x-customer-token`. |
| `baseUrl` | `https://connect.reportei.com/api` | Also read from `REPORTEI_CONNECT_BASE_URL`. |
| `timeout` | `60000` | Milliseconds per attempt. |
| `maxRetries` | `2` | |
| `locale` | | `Accept-Language`, such as `pt-BR`. |
| `defaultHeaders` | | Added to every call. |
| `fetch` | `globalThis.fetch` | |

The LLM gateway (`/llm`) speaks the OpenAI format: use the OpenAI SDK with `baseURL: "https://connect.reportei.com/api/llm"`.

The resources and types are generated from the API's [OpenAPI document](https://connect.reportei.com/openapi.json), so they follow the [API reference](https://developers.reportei.com/connect) one to one.
