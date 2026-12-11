import type { Api, Operation } from "../ir.ts";

export const HEADER = "Generated from spec/openapi.json by codegen. Do not edit.";

/** The first paragraph of a description, on one line, for doc comments. */
export function brief(text: string | undefined, max = 600): string {
  if (!text) return "";
  const first = text.split(/\n\s*\n/)[0].replace(/\s+/g, " ").trim();
  return first.length > max ? `${first.slice(0, max - 1).trimEnd()}…` : first;
}

export function operationDoc(op: Operation): string[] {
  const lines = [op.summary.replace(/\s+/g, " ").trim()];
  const extra = brief(op.description);
  if (extra && extra !== lines[0]) lines.push("", extra);
  lines.push("", `${op.method} ${op.path}`);
  if (op.deprecated) lines.push("", "@deprecated");
  return lines;
}

export function allOperations(api: Api): Operation[] {
  return api.resources.flatMap((r) => r.operations);
}

/** Resources that get hand-written helpers mixed in, keyed by tag. */
export const RESOURCE_BASES: Record<string, string> = { Webhooks: "WebhookHelpers" };
