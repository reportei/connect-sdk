<?php

declare(strict_types=1);

namespace Reportei\Connect\Exceptions;

/**
 * 403. Connect also answers 403, not 404, for a resource that doesn't exist or belongs to
 * another merchant, so `errorCode` is what tells the cases apart.
 */
class PermissionDeniedException extends ApiException
{
}
