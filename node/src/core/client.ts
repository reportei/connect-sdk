import { randomUUID } from "node:crypto";
import { APIPromise, type ResponseInfo } from "./api-promise.js";
import { APIConnectionError, APIError, APITimeoutError, ConnectError } from "./errors.js";
import type { RequestOptions } from "./request-options.js";
import { isUploadable, toBlob, uploadName, type Uploadable } from "./uploads.js";
import { VERSION } from "../version.js";

export const DEFAULT_BASE_URL = "https://connect.reportei.com/api";

export interface ClientOptions {
  /** The merchant's API key. Defaults to the `REPORTEI_CONNECT_API_KEY` environment variable. */
  apiKey?: string;
  /** Sent as `x-customer-token` on the operations scoped to one customer. */
  customerToken?: string;
  /** Defaults to `https://connect.reportei.com/api`. */
  baseUrl?: string;
  /** Milliseconds before giving up on each attempt. Defaults to 60000. */
  timeout?: number;
  /** Retries on a network failure, 429, 502, 503 or 504. Defaults to 2. */
  maxRetries?: number;
  /** `Accept-Language` on every call, such as `pt-BR`. */
  locale?: string;
  /** Headers added to every call. */
  defaultHeaders?: Record<string, string>;
  /** A `fetch` implementation, for proxies or tests. Defaults to the global one. */
  fetch?: typeof fetch;
}

/** What the generated resources pass for each operation. */
export interface OperationSpec {
  method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  path: string;
  query: readonly string[];
  body: "json" | "multipart" | "binary" | null;
  idempotency: "required" | "optional" | null;
  auth: boolean;
  customerToken: boolean;
}

const RETRY_STATUSES = new Set([429, 502, 503, 504]);
const MAX_RETRY_AFTER_SECONDS = 60;

export abstract class BaseClient {
  // Private fields, so logging the client never prints the API key.
  readonly #options: Readonly<ClientOptions>;
  readonly #apiKey: string;
  readonly #baseUrl: string;

  constructor(options: ClientOptions = {}) {
    const apiKey = options.apiKey ?? readEnv("REPORTEI_CONNECT_API_KEY");
    if (!apiKey) {
      throw new ConnectError(
        "Missing API key: pass { apiKey } or set the REPORTEI_CONNECT_API_KEY environment variable.",
      );
    }
    this.#options = { ...options, apiKey };
    this.#apiKey = apiKey;
    this.#baseUrl = (options.baseUrl ?? readEnv("REPORTEI_CONNECT_BASE_URL") ?? DEFAULT_BASE_URL).replace(/\/+$/, "");
  }

  protected get _options(): Readonly<ClientOptions> {
    return this.#options;
  }

  /** @internal Called by the generated resources. */
  request<T>(
    spec: OperationSpec,
    pathParams: Record<string, string | number>,
    params: object | undefined,
    options: RequestOptions = {},
    data?: Uploadable,
  ): APIPromise<T> {
    return new APIPromise<T>(this.send<T>(spec, pathParams, (params ?? {}) as Record<string, unknown>, options, data));
  }

  private async send<T>(
    spec: OperationSpec,
    pathParams: Record<string, string | number>,
    params: Record<string, unknown>,
    options: RequestOptions,
    data?: Uploadable,
  ): Promise<{ data: T; response: ResponseInfo }> {
    const customerToken = options.customerToken ?? this._options.customerToken;
    if (spec.customerToken && !customerToken) {
      throw new ConnectError(
        `${spec.method} ${spec.path} needs the customer's token: use client.withCustomerToken(token) or pass { customerToken } in the options.`,
      );
    }

    const url = new URL(this.#baseUrl + this.buildPath(spec.path, pathParams));
    const bodyFields: Record<string, unknown> = {};
    for (const [key, value] of Object.entries(params)) {
      if (value === undefined) continue;
      if (spec.query.includes(key)) appendQuery(url, key, value);
      else bodyFields[key] = value;
    }

    const headers: Record<string, string> = {
      Accept: "application/json",
      "User-Agent": `reportei-connect-node/${VERSION}`,
      ...this._options.defaultHeaders,
    };
    if (spec.auth) headers.Authorization = `Bearer ${this.#apiKey}`;
    if (spec.customerToken) headers["x-customer-token"] = customerToken!;
    const locale = options.locale ?? this._options.locale;
    if (locale) headers["Accept-Language"] = locale;
    const idempotencyKey = options.idempotencyKey ?? (spec.idempotency ? randomUUID() : undefined);
    if (idempotencyKey) headers["Idempotency-Key"] = idempotencyKey;
    Object.assign(headers, options.headers);

    let body: BodyInit | undefined;
    if (spec.body === "binary") {
      if (data === undefined) throw new ConnectError(`${spec.method} ${spec.path} needs the file contents`);
      headers["Content-Type"] = "application/octet-stream";
      body = toBlob(data);
    } else if (spec.body === "multipart") {
      const form = new FormData();
      for (const [key, value] of Object.entries(bodyFields)) {
        if (isUploadable(value)) form.append(key, toBlob(value), uploadName(value) ?? key);
        else form.append(key, typeof value === "object" ? JSON.stringify(value) : scalar(value));
      }
      body = form;
    } else if (spec.body === "json" && (Object.keys(bodyFields).length || spec.method !== "GET")) {
      headers["Content-Type"] = "application/json";
      body = JSON.stringify(bodyFields);
    }

    // A key on a route that ignores it would not stop the write from running twice.
    const retriable = spec.method === "GET" || spec.method === "DELETE" || (!!spec.idempotency && !!idempotencyKey);
    const maxRetries = retriable ? (options.maxRetries ?? this._options.maxRetries ?? 2) : 0;
    const timeout = options.timeout ?? this._options.timeout ?? 60_000;
    const fetchImpl = this._options.fetch ?? globalThis.fetch;

    for (let attempt = 0; ; attempt++) {
      if (options.signal?.aborted) throw options.signal.reason;
      let response: Response;
      let text: string;
      try {
        ({ response, text } = await fetchAndRead(fetchImpl, url, { method: spec.method, headers, body, redirect: "manual" }, timeout, options.signal));
      } catch (error) {
        if (options.signal?.aborted) throw error;
        if (attempt < maxRetries) {
          await sleep(backoff(attempt), options.signal);
          continue;
        }
        if (error instanceof APITimeoutError) throw error;
        throw new APIConnectionError(`Could not reach ${url.origin}: ${(error as Error)?.message ?? error}`, { cause: error });
      }

      if (response.ok) {
        return {
          data: (text ? parseBody(text) : undefined) as T,
          response: {
            status: response.status,
            headers: response.headers,
            idempotentReplay: response.headers.get("idempotent-replay") === "true",
          },
        };
      }

      const wait = retryDelay(response, attempt);
      if (attempt < maxRetries && RETRY_STATUSES.has(response.status) && wait !== null) {
        await sleep(wait, options.signal);
        continue;
      }
      throw APIError.from(response.status, text ? parseBody(text) : null, response.headers);
    }
  }

  private buildPath(template: string, values: Record<string, string | number>): string {
    return template.replace(/\{([^}]+)\}/g, (_, name: string) => {
      const value = values[name];
      if (value === undefined || value === "") throw new ConnectError(`Missing path parameter ${name}`);
      return encodeURIComponent(String(value));
    });
  }
}

/** Base of the generated resource classes. */
export class APIResource {
  constructor(protected readonly _client: BaseClient) {}
}

/** Booleans go as 1/0: Laravel's boolean rule refuses "true" and "false" outside JSON. */
function scalar(value: unknown): string {
  return typeof value === "boolean" ? (value ? "1" : "0") : String(value);
}

function appendQuery(url: URL, key: string, value: unknown): void {
  if (Array.isArray(value)) {
    for (const item of value) url.searchParams.append(`${key}[]`, scalar(item));
  } else if (typeof value === "boolean") {
    // "1"/"0": Laravel's boolean rule refuses "true"/"false", and some filters read truthiness.
    url.searchParams.set(key, value ? "1" : "0");
  } else if (value !== null && typeof value === "object") {
    url.searchParams.set(key, JSON.stringify(value));
  } else if (value !== null) {
    url.searchParams.set(key, String(value));
  }
}

function parseBody(text: string): unknown {
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
}

/** The timeout and the caller's signal cover the whole exchange, body included. */
async function fetchAndRead(
  fetchImpl: typeof fetch,
  url: URL,
  init: RequestInit,
  timeout: number,
  signal?: AbortSignal,
): Promise<{ response: Response; text: string }> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(new APITimeoutError(`Request timed out after ${timeout} ms`)), timeout);
  const onAbort = () => controller.abort(signal?.reason);
  signal?.addEventListener("abort", onAbort, { once: true });
  try {
    const response = await fetchImpl(url, { ...init, signal: controller.signal });
    const text = response.status === 204 ? "" : await response.text();
    return { response, text };
  } catch (error) {
    if (controller.signal.reason instanceof APITimeoutError) throw controller.signal.reason;
    throw error;
  } finally {
    clearTimeout(timer);
    signal?.removeEventListener("abort", onAbort);
  }
}

/** Null when `Retry-After` asks for more than a minute: better to fail than to hang. */
function retryDelay(response: Response, attempt: number): number | null {
  const header = response.headers.get("retry-after");
  if (header !== null) {
    const seconds = Number(header);
    if (Number.isFinite(seconds)) return seconds > MAX_RETRY_AFTER_SECONDS ? null : seconds * 1000;
    const date = Date.parse(header);
    if (!Number.isNaN(date)) {
      const ms = date - Date.now();
      return ms > MAX_RETRY_AFTER_SECONDS * 1000 ? null : Math.max(0, ms);
    }
  }
  return backoff(attempt);
}

function backoff(attempt: number): number {
  const base = Math.min(500 * 2 ** attempt, 8000);
  return base * (0.75 + Math.random() * 0.25);
}

function sleep(ms: number, signal?: AbortSignal): Promise<void> {
  return new Promise((resolve, reject) => {
    const onAbort = () => {
      clearTimeout(timer);
      reject(signal?.reason);
    };
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", onAbort);
      resolve();
    }, ms);
    signal?.addEventListener("abort", onAbort, { once: true });
  });
}

function readEnv(name: string): string | undefined {
  return typeof process !== "undefined" ? process.env?.[name] || undefined : undefined;
}
