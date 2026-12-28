# Reportei Connect SDKs

Official clients for the [Reportei Connect API](https://developers.reportei.com/connect) in four languages. Every SDK shares the same behaviour (API key and customer token auth, retries that honour `Retry-After`, automatic `Idempotency-Key`, typed errors, pagination iterators and webhook signature verification), and its methods and types are generated from the API's OpenAPI spec, so they follow the [API reference](https://developers.reportei.com/connect) one to one: one resource per tag, one method per `operationId`.

No account or API key yet? Start with the [implementation guide](https://app.connect.reportei.com/provision.md), written for coding agents: it creates the account, gets the key and ends with a real metric.

| Language | Package | Install | Docs |
|---|---|---|---|
| [Node.js / TypeScript](./node) | [`@reportei/connect`](https://www.npmjs.com/package/@reportei/connect) | `npm install @reportei/connect` | [Node SDK](https://developers.reportei.com/connect/sdks/node) |
| [Python](./python) | [`reportei-connect`](https://pypi.org/project/reportei-connect/) | `pip install reportei-connect` | [Python SDK](https://developers.reportei.com/connect/sdks/python) |
| [PHP](./php) | [`reportei-connect/connect-php`](https://packagist.org/packages/reportei-connect/connect-php) | `composer require reportei-connect/connect-php` | [PHP SDK](https://developers.reportei.com/connect/sdks/php) |
| [Go](./go) | [`github.com/reportei/connect-sdk/go`](https://pkg.go.dev/github.com/reportei/connect-sdk/go) | `go get github.com/reportei/connect-sdk/go` | [Go SDK](https://developers.reportei.com/connect/sdks/go) |

Each folder has its own README with a first call, and runnable snippets in `examples/`.

## Contributing

How the code is generated, tested and released is in [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

[MIT](./LICENSE)
