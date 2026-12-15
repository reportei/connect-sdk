export interface RequestOptions {
  /**
   * Sent as `Idempotency-Key`. Operations that accept one get a random key when you don't
   * pass it, reused on every retry of the same call. Pass your own to make a call safe to
   * repeat across processes, such as after a crash.
   */
  idempotencyKey?: string;
  /** The customer's `x-customer-token` for this call, instead of the client's. */
  customerToken?: string;
  /** `Accept-Language` for this call, such as `pt-BR`. */
  locale?: string;
  /** Milliseconds before giving up on each attempt. */
  timeout?: number;
  /** Retries on a network failure, 429, 502, 503 or 504. */
  maxRetries?: number;
  /** Extra headers for this call. */
  headers?: Record<string, string>;
  signal?: AbortSignal;
}
