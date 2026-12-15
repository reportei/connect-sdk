<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * The request took longer than the `timeout` option.
 */
class TimeoutException extends ConnectionException
{
}
