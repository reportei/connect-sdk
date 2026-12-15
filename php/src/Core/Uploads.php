<?php

declare(strict_types=1);

namespace Reportei\Connect\Core;

use GuzzleHttp\Psr7\MultipartStream;
use GuzzleHttp\Psr7\Utils;
use Psr\Http\Message\StreamInterface;
use Reportei\Connect\Exceptions\ConnectException;

/**
 * Turns the file values the SDK accepts into request bodies.
 *
 * A file is a string of bytes, a resource from `fopen()`, a PSR-7 stream, an `\SplFileInfo`,
 * or `['contents' => <any of those>, 'filename' => 'photo.jpg']`.
 *
 * @internal
 */
final class Uploads
{
    public static function stream(mixed $value): StreamInterface
    {
        if ($value instanceof \SplFileInfo) {
            return Utils::streamFor(Utils::tryFopen($value->getPathname(), 'r'));
        }
        if (is_string($value) || is_resource($value) || $value instanceof StreamInterface) {
            return Utils::streamFor($value);
        }

        throw new ConnectException(
            'Unsupported file contents: pass a string, a resource, a PSR-7 stream or an \SplFileInfo.',
        );
    }

    /**
     * @param array<string, mixed> $fields
     * @param list<string> $files Fields the API reads as files.
     */
    public static function multipart(array $fields, array $files): MultipartStream
    {
        $elements = [];
        foreach ($fields as $name => $value) {
            $name = (string) $name;
            if ($value === null) {
                continue;
            }
            if (in_array($name, $files, true) || self::isFile($value)) {
                $elements[] = self::filePart($name, $value);
            } else {
                $elements[] = ['name' => $name, 'contents' => self::text($value)];
            }
        }

        return new MultipartStream($elements);
    }

    private static function isFile(mixed $value): bool
    {
        return is_resource($value) || $value instanceof StreamInterface || $value instanceof \SplFileInfo;
    }

    /**
     * @return array{name: string, contents: StreamInterface, filename: string, headers?: array<string, string>}
     */
    private static function filePart(string $name, mixed $value): array
    {
        $filename = null;
        $headers = [];
        if (is_array($value) && array_key_exists('contents', $value)) {
            $filename = isset($value['filename']) ? (string) $value['filename'] : null;
            $headers = is_array($value['headers'] ?? null) ? $value['headers'] : [];
            $value = $value['contents'];
        }
        if ($value instanceof \SplFileInfo) {
            $filename ??= $value->getFilename();
        }
        $stream = self::stream($value);

        // Without a filename the server reads the part as a text field, not a file.
        if ($filename === null) {
            $uri = $stream->getMetadata('uri');
            $filename = is_string($uri) && !str_starts_with($uri, 'php://') && !str_starts_with($uri, 'data:')
                ? basename($uri)
                : $name;
        }

        $part = ['name' => $name, 'contents' => $stream, 'filename' => $filename];
        if ($headers !== []) {
            $part['headers'] = $headers;
        }

        return $part;
    }

    private static function text(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? '1' : '0';
        }
        if (is_array($value) || (is_object($value) && !$value instanceof \Stringable)) {
            return json_encode($value, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
        }

        return (string) $value;
    }
}
