<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/**
 * Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest,
 * YouTube and TikTok.
 */
final class Posts extends ApiResource
{
    /**
     * Lists the posts of all your customers
     *
     * Your account overview: the posts of all your customers, most recent first, with just the API
     * key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters
     * combine.
     *
     * GET /merchants/posts
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListMerchantPostsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantPosts(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/posts', 'query' => ['customer', 'customer_integration', 'external_reference', 'status', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantPosts()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array<string, mixed>> PostsPost items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantPostsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantPosts([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Lists the customer's posts
     *
     * All of the customer's posts, most recent first. Filters are optional and combine.
     *
     * GET /posts
     *
     * @param array{
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListPostsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPosts(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts', 'query' => ['customer_integration', 'external_reference', 'status', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listPosts()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array<string, mixed>> PostsPost items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPostsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listPosts([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Publishes a post
     *
     * Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it
     * via `GET /posts/{uuid}`.
     *
     * POST /posts
     *
     * @param array{
     *     customer_integration?: string,
     *     integration_slug?: 'instagram'|'instagram_business'|'facebook'|'threads'|'linkedin'|'linkedin_personal'|'pinterest'|'youtube'|'tiktok'|'tiktok_business'|'google_my_business',
     *     source_name?: string,
     *     source_id?: string|null,
     *     external_reference: string,
     *     format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *     caption?: string|null,
     *     media?: list<array<string, mixed>>,
     *     instagram?: array<string, mixed>,
     *     facebook?: array<string, mixed>,
     *     threads?: array<string, mixed>,
     *     linkedin?: array<string, mixed>,
     *     pinterest?: array<string, mixed>,
     *     youtube?: array<string, mixed>,
     *     tiktok?: array<string, mixed>,
     *     google_my_business?: array<string, mixed>
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> CreatePostResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createPost(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/posts', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * A post and its publishing status
     *
     * `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or
     * `failed` (with `publishing.error`).
     *
     * GET /posts/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ShowPostResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showPost(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * The Pinterest account's boards
     *
     * Read live from the network, all pages.
     *
     * GET /posts/pinterest/boards
     *
     * @param array{customer_integration?: string, source_name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListPinterestBoardsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPinterestBoards(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/pinterest/boards', 'query' => ['customer_integration', 'source_name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Creates a board in the Pinterest account
     *
     * Creates it on the network and returns the board, without storing anything in Connect.
     *
     * POST /posts/pinterest/boards
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     name: string,
     *     description?: string|null,
     *     privacy?: 'PUBLIC'|'PROTECTED'|'SECRET'|null
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> CreatePinterestBoardResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createPinterestBoard(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/posts/pinterest/boards', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * A board's sections
     *
     * Read live from the network.
     *
     * GET /posts/pinterest/boards/{board_id}/sections
     *
     * @param array{customer_integration?: string, source_name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListPinterestBoardSectionsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPinterestBoardSections(string|int $boardId, array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/pinterest/boards/{board_id}/sections', 'query' => ['customer_integration', 'source_name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['board_id' => $boardId],
            $params,
            $options,
        );
    }

    /**
     * Licensed music for an Instagram Reel
     *
     * Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of
     * `POST /posts`. Only licensed music, never original sounds, which Instagram drops when
     * publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram
     * Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.
     *
     * GET /posts/instagram/audios
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     search?: string,
     *     after?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListInstagramAudiosResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listInstagramAudios(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/instagram/audios', 'query' => ['customer_integration', 'source_name', 'search', 'after'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listInstagramAudios()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     search?: string,
     *     after?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array<string, mixed>> ListInstagramAudiosResponseAudiosItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listInstagramAudiosAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'audios', 'next' => ['next_cursor']],
            fn (array $page): mixed => $this->listInstagramAudios([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The categories a YouTube video accepts
     *
     * Only assignable categories. Cached by region and language.
     *
     * GET /posts/youtube/categories
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     region_code?: string,
     *     hl?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListYouTubeCategoriesResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listYouTubeCategories(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/youtube/categories', 'query' => ['customer_integration', 'source_name', 'region_code', 'hl'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * What a TikTok account allows to post
     *
     * Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of
     * `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when
     * publishing. With `customer_integration`, the connection must be of the `integration_slug` in the
     * path.
     *
     * GET /posts/{integration_slug}/creator-info
     *
     * @param array{customer_integration?: string, source_name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> GetTikTokCreatorInfoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getTikTokCreatorInfo(string|int $integrationSlug, array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/{integration_slug}/creator-info', 'query' => ['customer_integration', 'source_name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['integration_slug' => $integrationSlug],
            $params,
            $options,
        );
    }

    /**
     * The music a TikTok Business video can use
     *
     * The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists
     * them. The `music_sound_id` of `POST /posts` is the track's
     * `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.
     *
     * GET /posts/tiktok_business/music
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     genre?: string,
     *     country_code?: string,
     *     date_range?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array<string, mixed> ListTikTokBusinessMusicResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listTikTokBusinessMusic(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/tiktok_business/music', 'query' => ['customer_integration', 'source_name', 'genre', 'country_code', 'date_range'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }
}
