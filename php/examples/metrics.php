<?php

require 'vendor/autoload.php';

use Reportei\Connect\Connect;

$client = (new Connect())->withCustomerToken(getenv('CUSTOMER_TOKEN'));

foreach ($client->customerIntegrations->listCustomerIntegrationsAll(['status' => 'active']) as $connection) {
    // Any uuid: the result comes back under it.
    $id = vsprintf('%s%s-%s-%s-%s-%s%s%s', str_split(bin2hex(random_bytes(16)), 4));

    $result = $client->metrics->getMetrics([
        'customer_integration' => $connection['uuid'],
        'start' => '2026-11-01',
        'end' => '2026-11-30',
        'metrics' => [
            ['id' => $id, 'reference_key' => 'ig:story_replies', 'component' => 'number_v1', 'metrics' => ['replies']],
        ],
    ]);
    echo $connection['source_name'], ': ', json_encode($result['data']), PHP_EOL;
}
