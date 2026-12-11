<?php

require 'vendor/autoload.php';

use Reportei\Connect\Connect;

$client = new Connect(); // reads REPORTEI_CONNECT_API_KEY

// The customer's token comes back only here: store it with the customer.
['customer' => $customer] = $client->customers->createCustomer(['name' => 'Padaria Central']);
$scoped = $client->withCustomerToken($customer['api_token']);

['integration_session' => $session] = $scoped->customerIntegrations->createIntegrationSession([
    'redirect_url' => 'https://your-app.com/connected',
]);
echo $session['session_link'], PHP_EOL;
