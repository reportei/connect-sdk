<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * 422: the request was refused by validation. `errors` holds the per-field messages, when given.
 */
class ValidationException extends ApiException
{
}
