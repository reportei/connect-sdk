<?php

declare(strict_types=1);

namespace Reportei\Connect\Tests;

use Reportei\Connect\Connect;

/**
 * Records the waits between attempts instead of sleeping.
 */
final class TestConnect extends Connect
{
    /** @var list<float> */
    public array $sleeps = [];

    protected function sleep(float $seconds): void
    {
        $this->sleeps[] = $seconds;
    }
}
