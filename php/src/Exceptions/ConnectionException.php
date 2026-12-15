<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * The request never got an answer: DNS, connection or TLS failure.
 */
class ConnectionException extends ConnectException
{
}
