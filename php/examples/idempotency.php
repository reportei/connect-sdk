<?php

require 'vendor/autoload.php';

use Reportei\Connect\Connect;

$client = (new Connect())->withCustomerToken(getenv('CUSTOMER_TOKEN'));

$response = $client->posts->withResponse()->createPost(
    [
        'customer_integration' => getenv('CONNECTION_UUID'),
        'external_reference' => 'campaign-42',
        'format' => 'feed',
        'caption' => 'Novidades da semana',
        'media' => [['type' => 'image', 'url' => 'https://file.connect.reportei.com/m/photo.jpg']],
    ],
    ['idempotencyKey' => 'campaign-42-feed'],
);

echo $response->data['post']['status'], ' ', $response->idempotentReplay ? 'replay' : 'new', PHP_EOL;
