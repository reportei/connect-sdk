# Contributing

Each SDK has a **hand-written core** (auth, retries, idempotency, typed errors, pagination, webhook verification) and **generated resources and types**, written by [`codegen/`](./codegen) from [`spec/openapi.json`](./spec/openapi.json), a copy of the spec the Connect API serves.

| Folder | Package | Generated code |
|---|---|---|
| [`node/`](./node) | `@reportei/connect` (npm) | `node/src/generated/` |
| [`python/`](./python) | `reportei-connect` (PyPI) | `python/src/reportei_connect/_generated/` |
| [`php/`](./php) | `reportei-connect/connect-php` (Packagist) | `php/src/Generated/`, plus the root `composer.json` |
| [`go/`](./go) | `github.com/reportei/connect-sdk/go` | `go/zz_generated_*.go` |

Never edit generated files by hand: CI runs `check`, which generates in memory and fails when the committed code differs.

## The spec

The Connect API is the source of truth. `spec/openapi.json` follows it:

```bash
cd codegen
node --no-warnings src/index.ts pull       # copy https://connect.reportei.com/openapi.json
node --no-warnings src/index.ts generate   # rewrite the generated code (or: generate node go)
node --no-warnings src/index.ts check      # what CI runs
```

`pull` also takes a URL or a local path, to generate against a spec that isn't in production yet. The **Sync the spec** workflow runs `pull` and `generate` every weekday morning and opens a pull request when something changed. Read its diff before merging: renaming a tag or an `operationId` renames a resource or a method and breaks users' code, so it calls for a major version.

Naming is the same in the four languages: **one resource per tag** (`Customer Integrations` → `customerIntegrations` / `customer_integrations` / `CustomerIntegrations`) and **one method per `operationId`**. Generating Go runs `gofmt`, so it needs Go installed. The codegen needs Node 22.18 or newer and has no dependencies.

## Tests

All of them use a fake HTTP layer; none calls the API. The four SDKs read the same fixtures in [`fixtures/`](./fixtures):

- `webhook-signatures.json`: signatures made by the Connect API's own signer. Don't edit them by hand.
- `responses.json`: one body per pagination style and per error.

```bash
cd node && npm ci && npm run typecheck && npm test
cd python && pip install -e ".[dev]" && pytest && mypy
cd php && composer install && vendor/bin/phpunit
cd go && go vet ./... && go test ./...
```

Each language's `examples/` are the snippets the public documentation shows; CI compiles or checks all of them, so change the page when you change an example.

## Releasing

The **Publish** workflow runs by hand from `main`, one language at a time, with the version already bumped in the package by a merged pull request:

| SDK | Where the version lives | What publishing does |
|---|---|---|
| Node | `node/package.json` and `node/src/version.ts` | publishes to npm, tags `node/vX.Y.Z` |
| Python | `python/pyproject.toml` and `python/src/reportei_connect/_version.py` | publishes to PyPI, tags `python/vX.Y.Z` |
| PHP | `Connect::VERSION` in `php/src/Connect.php` | tags `vX.Y.Z`, the only form Packagist reads |
| Go | `Version` in `go/connect.go` | tags `go/vX.Y.Z`, Go's form for a module in a subfolder |

Before the first release:

- the repository is public: Packagist and the Go proxy can't read a private one;
- the `reportei` organization on npm. npm publishes through trusted publishing, with no token, but it's set up on a package that already exists: publish the first version of `@reportei/connect` by hand (`npm ci` and `npm publish --access public` in `node/`, with 2FA; `prepublishOnly` builds `dist`), then add a trusted publisher in the package settings for `reportei/connect-sdk`, `publish.yml` and the `npm` environment;
- the `reportei-connect` project on PyPI with trusted publishing for this repository, the `publish.yml` workflow and the `pypi` environment;
- the `npm`, `pypi` and `release` environments in the repository settings, each with required reviewers and limited to `main`, so a release needs someone's approval. `release` guards the tag, which is the whole release for PHP and Go, so Node and Python ask for two approvals;
- `reportei-connect/connect-php` registered on Packagist from this repository, with the GitHub hook so new tags show up;
- for the spec sync: "Allow GitHub Actions to create and approve pull requests" in the repository settings, and a `SPEC_SYNC_TOKEN` secret if its pull requests should start CI on their own.
