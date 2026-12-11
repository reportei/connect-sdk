<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * The `Connect-Signature` header didn't match the payload, or its timestamp is out of tolerance.
 */
class WebhookVerificationException extends ConnectException
{
}
