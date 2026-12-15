<?php

require 'vendor/autoload.php';

use Reportei\Connect\Connect;
use Reportei\Connect\Exceptions\ApiException;
use Reportei\Connect\Exceptions\RateLimitException;
use Reportei\Connect\Exceptions\ValidationException;

$client = new Connect(maxRetries: 3, timeout: 30.0);

try {
    $client->customers->createCustomer(['name' => '']);
} catch (ValidationException $e) {
    var_dump($e->errorCode, $e->errors); // "validation_error", ['name' => [...]]
} catch (RateLimitException $e) {
    echo "retry in {$e->retryAfter}s", PHP_EOL;
} catch (ApiException $e) {
    echo $e->status, ' ', $e->errorCode, ' ', $e->getMessage(), PHP_EOL;
}
