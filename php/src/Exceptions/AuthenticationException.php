<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * 401: the API key is missing or invalid, or the operation needs `x-customer-token`.
 */
class AuthenticationException extends ApiException
{
}
