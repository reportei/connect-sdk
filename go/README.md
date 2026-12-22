# Reportei Connect for Go

Official Go client for the [Reportei Connect API](https://developers.reportei.com/connect): customers, integration sessions, metrics, ads, posts, media, toolkits and webhooks, with a struct for every request and response.

No account or API key yet? Start with the [implementation guide](https://app.connect.reportei.com/provision.md), written for coding agents: it creates the account, gets the key and ends with a real metric.

```bash
go get github.com/reportei/connect-sdk/go
```

Go 1.23 or newer. No dependencies outside the standard library.

## First call

```go
client, err := connect.NewClient() // reads REPORTEI_CONNECT_API_KEY
if err != nil {
	log.Fatal(err)
}

created, err := client.Customers.CreateCustomer(ctx, &connect.CreateCustomerParams{Name: "Padaria Central"})
if err != nil {
	log.Fatal(err)
}
scoped := client.WithCustomerToken(created.Customer.APIToken)

session, err := scoped.CustomerIntegrations.CreateIntegrationSession(ctx, &connect.CreateIntegrationSessionParams{
	RedirectURL: connect.Ptr("https://your-app.com/connected"),
})
fmt.Println(session.IntegrationSession.SessionLink)
```

`APIToken` comes back only when the customer is created: store it. Operations scoped to one customer need it, through `client.WithCustomerToken(token)` or `connect.WithCustomerToken(token)` as a call option; without it the SDK refuses the call before sending it.

## Methods

One field per tag of the API reference, one method per operation, named after its `operationId`: `client.Customers.ListCustomers`, `client.Ads.CreateAds`, `client.Webhooks.ListWebhookEndpoints`. Every method takes a `context.Context`, the path parameters, a pointer to its params struct (query and body fields together) and call options. Optional fields are pointers: `connect.Ptr(value)` fills them. A body field the API also accepts as `null` is a `*connect.Nullable[T]`: leave it nil to omit it, `connect.Value(v)` sends a value and `connect.Null[T]()` sends `null`, which clears it (an ad's `headline`, a webhook endpoint's `description`).

Paginated lists also have an `...All` method that walks every page as an iterator:

```go
for customer, err := range client.Customers.ListCustomersAll(ctx, &connect.ListCustomersParams{PerPage: connect.Ptr(100)}) {
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(customer.Name)
}
```

## Errors

A refusal of the API returns a `*connect.APIError` with `StatusCode`, `ErrorCode` (stable: branch on it), `Message`, `Errors` (per field, on a 422) and, on a 429, `RetryAfter`, `Window` and `Limit`. Connect answers 403, not 404, for a resource that doesn't exist or belongs to another merchant. A request that never got an answer returns a `*connect.ConnectionError` (`Timeout` tells a timeout apart).

```go
var apiErr *connect.APIError
if errors.As(err, &apiErr) && apiErr.ErrorCode == "validation_error" {
	fmt.Println(apiErr.Errors)
}
```

## Retries, timeouts and idempotency

GET and DELETE calls, and writes that carry an `Idempotency-Key`, are retried up to 2 times on a network failure, 429, 502, 503 or 504, honouring `Retry-After` (a wait over 60 seconds isn't retried). Operations that accept an `Idempotency-Key` get a random one when you don't pass `connect.WithIdempotencyKey`, and keep it across retries. Each attempt times out after 60 seconds; the context bounds the whole call.

```go
var res connect.Response
created, err := client.Posts.CreatePost(ctx, params, connect.WithIdempotencyKey("campaign-42"), connect.WithResponseInto(&res))
res.IdempotentReplay // true when Connect returned the stored result of the same key
```

## Webhooks

```go
event, err := connect.VerifyWebhook(payload, r.Header.Get("Connect-Signature"), os.Getenv("CONNECT_WEBHOOK_SECRET"))
```

Pass the body exactly as received. `VerifyWebhook` checks every `v1` signature (two during a secret rotation) in constant time and refuses a timestamp more than 5 minutes off, returning a `*connect.WebhookVerificationError`.

## Client options

| Option | Default | |
|---|---|---|
| `WithAPIKey` | `REPORTEI_CONNECT_API_KEY` | The merchant's API key. |
| `WithCustomerToken` | | Sent as `x-customer-token`. |
| `WithBaseURL` | `https://connect.reportei.com/api` | Also read from `REPORTEI_CONNECT_BASE_URL`. |
| `WithTimeout` | `60 * time.Second` | Per attempt. |
| `WithMaxRetries` | `2` | |
| `WithLocale` | | `Accept-Language`, such as `pt-BR`. |
| `WithHeader` | | Added to every call. |
| `WithHTTPClient` | `http.DefaultClient` | |

Every option also works per call, as the last arguments of a method.

The LLM gateway (`/llm`) speaks the OpenAI format: use an OpenAI client with the base URL `https://connect.reportei.com/api/llm`.

The resources and types are generated from the API's [OpenAPI document](https://connect.reportei.com/openapi.json), so they follow the [API reference](https://developers.reportei.com/connect) one to one.
