<?php

declare(strict_types=1);

namespace Reportei\Connect\Core;

/**
 * Walks every page of a list. Page lists stop when `links.next` is empty (Ads) or
 * `meta.current_page` reaches `meta.last_page`; cursor lists stop when the cursor is empty.
 *
 * @internal
 */
final class Pagination
{
    /**
     * @param array{style: 'page'}|array{style: 'cursor', param: string, items: string, next: list<string>} $pagination
     * @param callable(array<string, mixed>): mixed $fetchPage Fetches one page, given the page or cursor parameter.
     * @param array<string, mixed> $params
     *
     * @return \Generator<int, mixed>
     */
    public static function paginate(array $pagination, callable $fetchPage, array $params): \Generator
    {
        if ($pagination['style'] === 'page') {
            $page = is_int($params['page'] ?? null) ? $params['page'] : 1;
            while (true) {
                $body = $fetchPage(['page' => $page]);
                foreach (self::listAt($body, 'data') as $item) {
                    yield $item;
                }
                if (!self::hasNextPage($body)) {
                    return;
                }
                $page++;
            }
        }

        $param = $pagination['param'];
        $cursor = $params[$param] ?? null;
        while (true) {
            $body = $fetchPage($cursor !== null && $cursor !== '' ? [$param => $cursor] : []);
            $items = self::listAt($body, $pagination['items']);
            foreach ($items as $item) {
                yield $item;
            }
            $next = $body;
            foreach ($pagination['next'] as $key) {
                $next = is_array($next) ? ($next[$key] ?? null) : null;
            }
            if ($next === null || $next === '' || $items === [] || $next === $cursor) {
                return;
            }
            $cursor = $next;
        }
    }

    /**
     * @return array<mixed>
     */
    private static function listAt(mixed $body, string $key): array
    {
        return is_array($body) && is_array($body[$key] ?? null) ? $body[$key] : [];
    }

    private static function hasNextPage(mixed $body): bool
    {
        if (!is_array($body) || self::listAt($body, 'data') === []) {
            return false;
        }
        if (is_array($body['links'] ?? null) && array_key_exists('next', $body['links'])) {
            return !empty($body['links']['next']);
        }
        $meta = $body['meta'] ?? null;
        if (is_array($meta) && is_int($meta['current_page'] ?? null) && is_int($meta['last_page'] ?? null)) {
            return $meta['current_page'] < $meta['last_page'];
        }

        return false;
    }
}
