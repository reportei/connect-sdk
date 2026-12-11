<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * 409: a conflict with the current state, such as an `external_reference` already published.
 */
class ConflictException extends ApiException
{
}
