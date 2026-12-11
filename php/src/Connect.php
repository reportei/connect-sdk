<?php

declare(strict_types=1);

namespace Reportei\Connect;

use Reportei\Connect\Generated\ConnectResources;

/**
 * Client of the Reportei Connect API.
 *
 * ```php
 * $client = new Connect(); // reads REPORTEI_CONNECT_API_KEY
 * $page = $client->customers->listCustomers(['per_page' => 50]);
 * ```
 *
 * Every argument is optional and best passed by name: `apiKey`, `customerToken`, `baseUrl`,
 * `timeout` (seconds per attempt, 60), `maxRetries` (2), `locale`, `defaultHeaders` and
 * `httpClient` (a `GuzzleHttp\ClientInterface`). There is one property per resource of the
 * API, such as `$client->customers` or `$client->webhooks`.
 */
class Connect extends ConnectResources
{
    public const VERSION = '0.1.0';
}
