<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/**
 * Files you upload once and use by URL in posts and ads. Connect stores the file and returns a URL
 * on `file.connect.reportei.com`, a domain the networks accept, including those that only pull
 * media from a verified domain. Anyone with the URL can read the file, so only pass it to whoever
 * will publish it.
 */
final class Media extends ApiResource
{
    /**
     * Lists the customer's media
     *
     * Media still valid, most recent first.
     *
     * GET /media
     *
     * @param array{
     *     status?: 'uploading'|'ready',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     }>,
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page: int,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total: int,
     *         sortBy?: string|null,
     *         descending?: bool|string
     *     }
     * } ListMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMedia(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/media', 'query' => ['status', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMedia()}, fetching the next page as you iterate.
     *
     * @param array{
     *     status?: 'uploading'|'ready',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     uuid: string,
     *     customer_uuid: string,
     *     status: 'uploading'|'ready',
     *     type: 'image'|'video'|null,
     *     mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *     name: string,
     *     size_bytes: int,
     *     url: string|null,
     *     expires_at: string|null,
     *     upload: array{
     *         part_size: int,
     *         parts: int,
     *         expires_at: string
     *     }|null,
     *     created_at: string
     * }> MediaMedia items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMediaAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMedia([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Uploads a file of up to 8 MB
     *
     * The whole file goes in a single `multipart/form-data` request, in the `file` field. Responds
     * `201` with the ready media and the `url`.
     *
     * POST /media
     *
     * @param array{
     *     file: string|resource|\SplFileInfo|\Psr\Http\Message\StreamInterface|array{contents: mixed, filename?: string}
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     media: array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     }
     * } CreateMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createMedia(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/media', 'query' => [], 'body' => 'multipart', 'files' => ['file'], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Opens an upload of a file in parts
     *
     * For files above 8 MB, up to 1 GB. Responds with the media in `uploading` and, in `upload`, the
     * size of each part and how many there are. Send each part via `PUT
     * /media/uploads/{uuid}/parts/{n}` and close with `POST /media/uploads/{uuid}/complete` before
     * `upload.expires_at`.
     *
     * POST /media/uploads
     *
     * @param array{file_name: string, size: int} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     media: array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     }
     * } OpenMediaUploadResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function openMediaUpload(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/media/uploads', 'query' => [], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * The status of an upload in parts
     *
     * `received_parts` says which parts have already arrived, so you can resume an interrupted upload
     * without sending everything again.
     *
     * GET /media/uploads/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     media: array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     },
     *     received_parts: list<int>
     * } ShowMediaUploadResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showMediaUpload(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/media/uploads/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Uploads one part of the file
     *
     * The body is the raw content of the part (`application/octet-stream`), with exactly
     * `upload.part_size` bytes, or the remainder in the last one. Part 1 goes first: the file type is
     * read from it, and an unaccepted type is refused before anything is stored. After part 1, the
     * others can go in any order and concurrently. Resending a part replaces the previous one.
     * `Content-Length` is required and must be the exact part size: it is checked before the body is
     * read. An image is at most 30 MB.
     *
     * PUT /media/uploads/{uuid}/parts/{part}
     *
     * @param string|resource|\SplFileInfo|\Psr\Http\Message\StreamInterface $data The file contents.
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return null No content.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function putMediaUploadPart(string|int $uuid, string|int $part, mixed $data, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'PUT', 'path' => '/media/uploads/{uuid}/parts/{part}', 'query' => [], 'body' => 'binary', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid, 'part' => $part],
            [],
            $options,
            $data,
        );
    }

    /**
     * Assembles the parts and makes the media ready
     *
     * Responds `201` with the `ready` media and the `url`. Doesn't require `Idempotency-Key`:
     * completing again responds `200` with the same media. Before it becomes ready, the whole file is
     * checked: an image must end where its format says, and a video must be a sequence of MP4/MOV
     * boxes from the first to the last byte. A file that fails is deleted and responds `422
     * media_content_invalid`.
     *
     * POST /media/uploads/{uuid}/complete
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     media: array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     }
     * } CompleteMediaUploadResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function completeMediaUpload(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/media/uploads/{uuid}/complete', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * A media item and its URL
     *
     * One of the customer's media items. The `url` is the same on every read, until `expires_at`.
     * Media that has already expired responds `404`.
     *
     * GET /media/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     media: array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     }
     * } ShowMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showMedia(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/media/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * Lists the media of all your customers
     *
     * Your account overview: the still-valid media of all your customers, most recent first, with just
     * the API key, no `x-customer-token`. `customer` narrows the list.
     *
     * GET /merchants/media
     *
     * @param array{
     *     customer?: string,
     *     status?: 'uploading'|'ready',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         uuid: string,
     *         customer_uuid: string,
     *         status: 'uploading'|'ready',
     *         type: 'image'|'video'|null,
     *         mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *         name: string,
     *         size_bytes: int,
     *         url: string|null,
     *         expires_at: string|null,
     *         upload: array{
     *             part_size: int,
     *             parts: int,
     *             expires_at: string
     *         }|null,
     *         created_at: string
     *     }>,
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page: int,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total: int,
     *         sortBy?: string|null,
     *         descending?: bool|string
     *     }
     * } ListMerchantMediaResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantMedia(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/media', 'query' => ['customer', 'status', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantMedia()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     status?: 'uploading'|'ready',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     uuid: string,
     *     customer_uuid: string,
     *     status: 'uploading'|'ready',
     *     type: 'image'|'video'|null,
     *     mime_type: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'|'video/mp4'|'video/quicktime'|null,
     *     name: string,
     *     size_bytes: int,
     *     url: string|null,
     *     expires_at: string|null,
     *     upload: array{
     *         part_size: int,
     *         parts: int,
     *         expires_at: string
     *     }|null,
     *     created_at: string
     * }> MediaMedia items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantMediaAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantMedia([...$params, ...$page], $options),
            $params,
        );
    }
}
