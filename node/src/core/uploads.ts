/** File contents: a `Blob`/`File`, a `Buffer` or `Uint8Array`, or an `ArrayBuffer`. */
export type Uploadable = Blob | Uint8Array | ArrayBuffer;

export function toBlob(value: Uploadable): Blob {
  if (value instanceof Blob) return value;
  const bytes = value instanceof ArrayBuffer ? new Uint8Array(value) : value;
  return new Blob([bytes as BlobPart]);
}

export function isUploadable(value: unknown): value is Uploadable {
  return value instanceof Blob || value instanceof Uint8Array || value instanceof ArrayBuffer;
}

/** The file name a multipart field sends, when the value carries one (`File`, or `fileFromPath`). */
export function uploadName(value: Uploadable): string | undefined {
  const name = (value as { name?: unknown }).name;
  return typeof name === "string" && name !== "" ? name : undefined;
}

/**
 * A file read from disk, with its name, ready for a multipart field.
 * Node 18 has no global `File`, so there it is a `Blob` that carries `name`.
 */
export async function fileFromPath(path: string): Promise<Blob & { readonly name: string }> {
  const { readFile } = await import("node:fs/promises");
  const { basename } = await import("node:path");
  const bytes = (await readFile(path)) as BlobPart;
  const name = basename(path);
  if (typeof globalThis.File === "function") return new File([bytes], name);
  return Object.assign(new Blob([bytes]), { name });
}
