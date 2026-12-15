<?php

declare(strict_types=1);

namespace Reportei\Connect\Core;

use Reportei\Connect\ApiResponse;

/**
 * Base of the generated resource classes.
 *
 * @phpstan-import-type OperationSpec from BaseClient
 * @phpstan-import-type RequestOptions from BaseClient
 */
abstract class ApiResource
{
    private bool $withResponse = false;

    public function __construct(protected readonly BaseClient $client)
    {
    }

    /**
     * A copy of this resource whose methods return an {@see ApiResponse} with the status and
     * headers, instead of the decoded body alone.
     *
     * ```php
     * $response = $client->posts->withResponse()->createPost($params);
     * $response->idempotentReplay;
     * ```
     */
    public function withResponse(): static
    {
        $copy = clone $this;
        $copy->withResponse = true;

        return $copy;
    }

    /**
     * @return array<string, mixed>
     */
    public function __debugInfo(): array
    {
        return ['withResponse' => $this->withResponse];
    }

    /**
     * @param OperationSpec $spec
     * @param array<string, string|int> $pathParams
     * @param array<string, mixed> $params
     * @param RequestOptions $options
     */
    protected function request(array $spec, array $pathParams = [], array $params = [], array $options = [], mixed $data = null): mixed
    {
        $response = $this->client->request($spec, $pathParams, $params, $options, $data);

        return $this->withResponse ? $response : $response->data;
    }

    /**
     * @param array{style: 'page'}|array{style: 'cursor', param: string, items: string, next: list<string>} $pagination
     * @param \Closure(array<string, mixed>): mixed $fetchPage
     * @param array<string, mixed> $params
     *
     * @return \Generator<int, mixed>
     */
    protected function paginate(array $pagination, \Closure $fetchPage, array $params): \Generator
    {
        return Pagination::paginate($pagination, static function (array $page) use ($fetchPage): mixed {
            $result = $fetchPage($page);

            return $result instanceof ApiResponse ? $result->data : $result;
        }, $params);
    }
}
