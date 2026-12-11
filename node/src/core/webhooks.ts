import { createHmac, timingSafeEqual } from "node:crypto";
import { APIResource } from "./client.js";
import { WebhookVerificationError } from "./errors.js";
import type { WebhookEvent } from "../generated/types.js";

export interface VerifyOptions {
  /** Seconds a signature stays valid around its `t`. Defaults to 300. */
  tolerance?: number;
  /** Unix time to check against, for tests. Defaults to now. */
  now?: number;
}

/**
 * Checks the `Connect-Signature` header of a delivery and returns the parsed event.
 *
 * `payload` must be the raw body as received: parsing and re-serializing the JSON changes
 * the bytes and the signature no longer matches. Throws {@link WebhookVerificationError}
 * when no `v1` matches the secret or `t` is outside the tolerance.
 */
export function verifyWebhook(
  payload: string | Uint8Array,
  signatureHeader: string | null | undefined,
  secret: string,
  options: VerifyOptions = {},
): WebhookEvent {
  const body = typeof payload === "string" ? payload : new TextDecoder().decode(payload);
  if (!signatureHeader) throw new WebhookVerificationError("Missing Connect-Signature header");
  if (!secret) throw new WebhookVerificationError("Missing webhook secret");

  let timestamp: number | null = null;
  const signatures: string[] = [];
  for (const part of signatureHeader.split(",")) {
    const [key, value] = part.trim().split("=", 2);
    if (key === "t") timestamp = Number(value);
    if (key === "v1" && value) signatures.push(value);
  }
  if (timestamp === null || !Number.isInteger(timestamp)) {
    throw new WebhookVerificationError("Connect-Signature has no valid timestamp");
  }
  if (!signatures.length) throw new WebhookVerificationError("Connect-Signature has no v1 signature");

  const tolerance = options.tolerance ?? 300;
  const now = options.now ?? Math.floor(Date.now() / 1000);
  if (Math.abs(now - timestamp) > tolerance) {
    throw new WebhookVerificationError("Connect-Signature timestamp is outside the tolerance");
  }

  const expected = Buffer.from(createHmac("sha256", secret).update(`${timestamp}.${body}`).digest("hex"));
  const matches = signatures.some((sig) => {
    const given = Buffer.from(sig);
    return given.length === expected.length && timingSafeEqual(given, expected);
  });
  if (!matches) throw new WebhookVerificationError("No signature in Connect-Signature matches the payload");

  try {
    return JSON.parse(body) as WebhookEvent;
  } catch (cause) {
    throw new WebhookVerificationError("The payload is not valid JSON", { cause });
  }
}

/** Mixed into `client.webhooks`, beside the endpoint operations. */
export class WebhookHelpers extends APIResource {
  /** See {@link verifyWebhook}. */
  verify(
    payload: string | Uint8Array,
    signatureHeader: string | null | undefined,
    secret: string,
    options?: VerifyOptions,
  ): WebhookEvent {
    return verifyWebhook(payload, signatureHeader, secret, options);
  }
}
