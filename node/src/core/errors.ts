/** Base class of every error this SDK throws. */
export class ConnectError extends Error {
  override readonly name: string = "ConnectError";
}

/** The API answered with a status outside 2xx. */
export class APIError extends ConnectError {
  override readonly name: string = "APIError";
  /** HTTP status of the response. */
  readonly status: number;
  /** Stable identifier of the refusal. Branch on it, never on the message. */
  readonly errorCode: string | null;
  /** Per-field messages of a validation error (`errors` in the body). */
  readonly errors: Record<string, string[]> | null;
  /** The parsed body, or the raw text when it isn't JSON. */
  readonly body: unknown;
  readonly headers: Headers;

  constructor(status: number, body: unknown, headers: Headers, message?: string) {
    const parsed = readError(body);
    super(message ?? parsed.message ?? `Request failed with status ${status}`);
    this.status = status;
    this.errorCode = parsed.code;
    this.errors = parsed.errors;
    this.body = body;
    this.headers = headers;
  }

  static from(status: number, body: unknown, headers: Headers): APIError {
    if (status === 401) return new AuthenticationError(status, body, headers);
    if (status === 403) return new PermissionDeniedError(status, body, headers);
    if (status === 404) return new NotFoundError(status, body, headers);
    if (status === 409) return new ConflictError(status, body, headers);
    if (status === 422) return new ValidationError(status, body, headers);
    if (status === 429) return new RateLimitError(status, body, headers);
    if (status >= 500) return new InternalServerError(status, body, headers);
    return new APIError(status, body, headers);
  }
}

/** 401: the API key is missing or invalid, or the operation needs `x-customer-token`. */
export class AuthenticationError extends APIError {
  override readonly name = "AuthenticationError";
}

/**
 * 403. Connect also answers 403, not 404, for a resource that doesn't exist or belongs to
 * another merchant, so `errorCode` is what tells the cases apart.
 */
export class PermissionDeniedError extends APIError {
  override readonly name = "PermissionDeniedError";
}

/** 404. */
export class NotFoundError extends APIError {
  override readonly name = "NotFoundError";
}

/** 409: a conflict with the current state, such as an `external_reference` already published. */
export class ConflictError extends APIError {
  override readonly name = "ConflictError";
}

/** 422: the request was refused by validation. `errors` holds the per-field messages, when given. */
export class ValidationError extends APIError {
  override readonly name = "ValidationError";
}

/** 429: a request limit was reached. */
export class RateLimitError extends APIError {
  override readonly name = "RateLimitError";
  /** Seconds to wait before trying again. */
  readonly retryAfter: number | null;
  /** The window that ran out, such as `minute`. */
  readonly window: string | null;
  /** The limit of that window. */
  readonly limit: number | null;

  constructor(status: number, body: unknown, headers: Headers) {
    super(status, body, headers);
    const b = (body && typeof body === "object" ? body : {}) as Record<string, unknown>;
    const header = Number(headers.get("retry-after"));
    this.retryAfter = typeof b.retry_after === "number" ? b.retry_after : Number.isFinite(header) && headers.has("retry-after") ? header : null;
    this.window = typeof b.window === "string" ? b.window : null;
    this.limit = typeof b.limit === "number" ? b.limit : null;
  }
}

/** 5xx. */
export class InternalServerError extends APIError {
  override readonly name = "InternalServerError";
}

/** The request never got an answer: DNS, connection or TLS failure. */
export class APIConnectionError extends ConnectError {
  override readonly name: string = "APIConnectionError";

  constructor(message: string, options?: { cause?: unknown }) {
    super(message, options);
  }
}

/** The request took longer than the `timeout` option. */
export class APITimeoutError extends APIConnectionError {
  override readonly name = "APITimeoutError";
}

/** The `Connect-Signature` header didn't match the payload, or its timestamp is out of tolerance. */
export class WebhookVerificationError extends ConnectError {
  override readonly name = "WebhookVerificationError";
}

function readError(body: unknown): { message: string | null; code: string | null; errors: Record<string, string[]> | null } {
  if (!body || typeof body !== "object") {
    return { message: typeof body === "string" && body ? body.slice(0, 500) : null, code: null, errors: null };
  }
  const b = body as Record<string, any>;
  // The LLM routes answer in the OpenAI format: {"error": {"message", "code"}}.
  const nested = b.error && typeof b.error === "object" ? b.error : null;
  return {
    message: typeof b.message === "string" ? b.message : typeof nested?.message === "string" ? nested.message : null,
    code: typeof b.error_code === "string" ? b.error_code : typeof nested?.code === "string" ? nested.code : null,
    errors: b.errors && typeof b.errors === "object" ? b.errors : null,
  };
}
