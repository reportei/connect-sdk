import type { Api, NamedType, Operation, Resource, TypeNode } from "../ir.ts";
import { pascal, snake } from "../names.ts";
import { HEADER, RESOURCE_BASES, brief, operationDoc } from "./shared.ts";

const KEYWORDS = new Set(
  (
    "False None True and as assert async await break class continue def del elif else except finally for from " +
    "global if import in is lambda nonlocal not or pass raise return try while with yield"
  ).split(" "),
);
const IDENT = /^[A-Za-z_][A-Za-z0-9_]*$/;
/** Names the generated annotations use: a field with one of them would shadow it inside a class body. */
const SHADOWING = new Set(["str", "int", "float", "bool", "bytes", "Any", "Dict", "List", "Optional", "Union", "Literal", "NotRequired", "FileContent"]);

/** Python names of the hand-written resource bases, sync and async, for the tags in RESOURCE_BASES. */
const PY_BASES: Record<string, [string, string]> = { WebhookHelpers: ["WebhookHelpers", "AsyncWebhookHelpers"] };

const ident = (name: string): string => (KEYWORDS.has(name) ? `${name}_` : name);

/** A Python string literal for docstrings: only what would end the literal early is escaped. */
function docstring(lines: string[], indent: string): string {
  let text = lines.join("\n").replace(/\\/g, "\\\\").replace(/"""/g, '\\"\\"\\"');
  if (text.endsWith('"')) text = `${text.slice(0, -1)}\\"`;
  const body = text
    .split("\n")
    .map((l, i) => (i === 0 || !l ? l : `${indent}${l}`))
    .join("\n");
  return lines.length === 1 ? `${indent}"""${body}"""\n` : `${indent}"""${body}\n${indent}"""\n`;
}

class TypeWriter {
  readonly used = new Set<string>();

  type(t: TypeNode): string {
    switch (t.kind) {
      case "string":
        if (t.enum) return this.use("Literal", `Literal[${t.enum.map((v) => JSON.stringify(v)).join(", ")}]`);
        return t.format === "binary" ? this.use("FileContent", "FileContent") : "str";
      case "integer":
        return "int";
      case "number":
        return "float";
      case "boolean":
        return "bool";
      case "null":
        return "None";
      case "any":
        return this.use("Any", "Any");
      case "array":
        return this.use("List", `List[${this.type(t.items)}]`);
      case "map":
        return this.use("Dict", `Dict[str, ${this.type(t.values)}]`);
      case "ref":
        return t.name;
      case "union": {
        const nullable = t.variants.some((v) => v.kind === "null");
        const rest = t.variants.filter((v) => v.kind !== "null").map((v) => this.type(v));
        const merged = mergeLiterals(rest);
        const inner = merged.length === 1 ? merged[0] : this.use("Union", `Union[${merged.join(", ")}]`);
        if (!nullable) return inner;
        if (merged.length === 0) return "None";
        return this.use("Optional", `Optional[${inner}]`);
      }
    }
  }

  private use(name: string, value: string): string {
    this.used.add(name);
    return value;
  }
}

/** `Literal["a"], Literal["b"]` → `Literal["a", "b"]`, which reads better in hovers. */
function mergeLiterals(parts: string[]): string[] {
  const literals = parts.filter((p) => p.startsWith("Literal["));
  if (literals.length < 2) return parts;
  const values = literals.map((l) => l.slice("Literal[".length, -1)).join(", ");
  const out: string[] = [];
  let placed = false;
  for (const p of parts) {
    if (!p.startsWith("Literal[")) out.push(p);
    else if (!placed) {
      out.push(`Literal[${values}]`);
      placed = true;
    }
  }
  return out;
}

/** Named types a node refers to. */
function refs(t: TypeNode, out = new Set<string>()): Set<string> {
  if (t.kind === "ref") out.add(t.name);
  else if (t.kind === "array") refs(t.items, out);
  else if (t.kind === "map") refs(t.values, out);
  else if (t.kind === "union") t.variants.forEach((v) => refs(v, out));
  return out;
}

/** Whether a TypedDict needs the functional syntax: a key that isn't a usable identifier. */
const needsFunctional = (t: NamedType): boolean =>
  !!t.object && t.object.properties.some((p) => !IDENT.test(p.name) || KEYWORDS.has(p.name) || SHADOWING.has(p.name));

function emitTypes(api: Api): string {
  const w = new TypeWriter();
  const classes: string[] = [];
  const lazy = new Map<string, { deps: Set<string>; code: (quote: boolean) => string }>();

  for (const t of api.types) {
    const head = t.description ? brief(t.description) : "";
    if (t.object && !needsFunctional(t)) {
      let out = `class ${t.name}(TypedDict):\n`;
      if (head) out += docstring([head], "    ") + "\n";
      if (!t.object.properties.length) out += "    pass\n";
      for (const p of t.object.properties) {
        const type = w.type(p.type);
        out += `    ${p.name}: ${p.required ? type : `NotRequired[${type}]`}\n`;
        if (p.description) out += docstring([brief(p.description, 400)], "    ");
      }
      classes.push(out);
      continue;
    }
    // Aliases and functional TypedDicts are evaluated at import time, so they come after the
    // classes, ordered so that each one follows the others it refers to.
    if (t.object) {
      const props = t.object.properties.map((p) => ({ p, type: w.type(p.type) }));
      const deps = new Set<string>();
      t.object.properties.forEach((p) => refs(p.type, deps));
      lazy.set(t.name, {
        deps,
        code: (quote) => {
          let out = head ? `# ${head}\n` : "";
          out += `${t.name} = TypedDict(\n    ${JSON.stringify(t.name)},\n    {\n`;
          for (const { p, type } of props) {
            const value = p.required ? type : `NotRequired[${type}]`;
            out += `        ${JSON.stringify(p.name)}: ${quote ? JSON.stringify(value) : value},\n`;
          }
          return `${out}    },\n)\n`;
        },
      });
    } else {
      const alias = t.alias ?? { kind: "any" };
      const type = w.type(alias);
      lazy.set(t.name, {
        deps: refs(alias),
        code: (quote) => {
          let out = `${t.name}: TypeAlias = ${quote ? JSON.stringify(type) : type}\n`;
          if (head) out += docstring([head], "");
          return out;
        },
      });
    }
  }
  if ([...lazy.values()].length) w.used.add("TypeAlias");
  if (api.types.some((t) => t.object?.properties.some((p) => !p.required))) w.used.add("NotRequired");

  const ordered: string[] = [];
  const state = new Map<string, "visiting" | "done">();
  const cyclic = new Set<string>();
  const visit = (name: string) => {
    if (!lazy.has(name) || state.get(name) === "done") return;
    if (state.get(name) === "visiting") {
      cyclic.add(name);
      return;
    }
    state.set(name, "visiting");
    for (const dep of lazy.get(name)!.deps) visit(dep);
    state.set(name, "done");
    ordered.push(name);
  };
  for (const name of lazy.keys()) visit(name);

  const typing = ["Any", "Dict", "List", "Optional", "Tuple", "Union"].filter((n) => w.used.has(n) || n === "Tuple");
  const extensions = ["Literal", "NotRequired", "TypeAlias", "TypedDict"].filter((n) => w.used.has(n) || n === "TypedDict");
  const names = [...api.types.map((t) => t.name), "WEBHOOK_EVENT_TYPES"].sort();

  let out = `# ${HEADER}\n# fmt: off\nfrom __future__ import annotations\n\n`;
  out += `from typing import ${typing.join(", ")}\n\n`;
  out += `from typing_extensions import ${extensions.join(", ")}\n`;
  if (w.used.has("FileContent")) out += "\nfrom .._files import FileContent\n";
  out += `\n__all__ = [\n${names.map((n) => `    ${JSON.stringify(n)},`).join("\n")}\n]\n\n\n`;
  out += classes.join("\n\n");
  out += "\n\n" + ordered.map((name) => lazy.get(name)!.code(cyclic.has(name))).join("\n\n");
  out += `\n\nWEBHOOK_EVENT_TYPES: Tuple[str, ...] = (\n${api.webhookEvents.map((e) => `    ${JSON.stringify(e)},`).join("\n")}\n)\n`;
  out += '"""Every webhook event type, as `WebhookEvent["type"]` carries it."""\n';
  return out;
}

type Mode = { async: boolean; raw: boolean };

const className = (r: Resource, mode: Mode): string =>
  `${mode.async ? "Async" : ""}${pascal(r.name)}Resource${mode.raw ? "WithResponse" : ""}`;

const specName = (op: Operation): string => `_OP_${snake(op.operationId).toUpperCase()}`;
const pagesName = (op: Operation): string => `_PAGES_${snake(op.operationId).toUpperCase()}`;

function checkNames(api: Api, typeNames: Set<string>): void {
  const reserved = new Set(["with_response", "verify"]);
  for (const r of api.resources) {
    for (const mode of [false, true].flatMap((a) => [false, true].map((raw) => ({ async: a, raw })))) {
      const name = className(r, mode);
      if (typeNames.has(name)) throw new Error(`python: resource class ${name} collides with a type of the same name`);
    }
    for (const op of r.operations) {
      const method = snake(op.operationId);
      if (reserved.has(method) || KEYWORDS.has(method)) throw new Error(`python: ${op.operationId} would be named ${method}`);
      const args = new Set(["self", "request_options", "data", "params"]);
      for (const p of op.pathParams) {
        const arg = ident(snake(p.name));
        if (args.has(arg)) throw new Error(`python: path parameter ${p.name} of ${op.operationId} clashes with ${arg}`);
        args.add(arg);
      }
      const params = op.paramsType ? api.types.find((t) => t.name === op.paramsType) : undefined;
      for (const p of params?.object?.properties ?? []) {
        if (p.name === "request_options" || p.name === "self") {
          throw new Error(`python: ${op.operationId} has a parameter named ${p.name}, which the method signature reserves`);
        }
      }
    }
  }
}

function emitSpecs(api: Api): string {
  let out = "";
  for (const r of api.resources) {
    for (const op of r.operations) {
      const query = op.queryParams.map((p) => JSON.stringify(p.name));
      const args = [
        JSON.stringify(op.method),
        JSON.stringify(op.path),
        `query=(${query.join(", ")}${query.length === 1 ? "," : ""})`,
        `body=${op.bodyKind ? JSON.stringify(op.bodyKind) : "None"}`,
        `idempotency=${op.idempotency ? JSON.stringify(op.idempotency) : "None"}`,
        `auth=${op.auth ? "True" : "False"}`,
        `customer_token=${op.customerToken ? "True" : "False"}`,
      ];
      out += `${specName(op)} = OperationSpec(${args.join(", ")})\n`;
      if (op.pagination && op.itemType) {
        const p = op.pagination;
        const pargs =
          p.style === "page"
            ? `"page"`
            : `"cursor", param=${JSON.stringify(p.param)}, items=${JSON.stringify(p.items)}, next=(${p.next.map((k) => JSON.stringify(k)).join(", ")}${p.next.length === 1 ? "," : ""})`;
        out += `${pagesName(op)} = Pagination(${pargs})\n`;
      }
    }
  }
  return out;
}

function signature(op: Operation, extra: string[] = []): string[] {
  const args = ["self"];
  for (const p of op.pathParams) args.push(`${ident(snake(p.name))}: Union[str, int]`);
  if (op.bodyKind === "binary") args.push("data: bytes");
  if (args.length > 1) args.push("/");
  args.push("*", "request_options: Optional[RequestOptions] = None", ...extra);
  if (op.paramsType) args.push(op.paramsOpaque ? "**params: Any" : `**params: Unpack[${op.paramsType}]`);
  return args;
}

function emitMethod(op: Operation, mode: Mode): string {
  const name = snake(op.operationId);
  const args = signature(op);
  const pathDict = `{${op.pathParams.map((p) => `${JSON.stringify(p.name)}: ${ident(snake(p.name))}`).join(", ")}}`;
  const call = [specName(op), pathDict, op.paramsType ? "params" : "{}", "request_options"];
  if (op.bodyKind === "binary") call.push("content=data");
  const request = `self._client._request(${call.join(", ")})`;
  const awaited = mode.async ? `await ${request}` : request;
  const response = op.responseType ?? "None";
  const returns = mode.raw ? `APIResponse[${response}]` : response;

  let out = `    ${mode.async ? "async " : ""}def ${name}(\n${args.map((a) => `        ${a},\n`).join("")}    ) -> ${returns}:\n`;
  const lines = operationDoc(op).map((l) => (l === "@deprecated" ? "Deprecated." : l));
  out += docstring(lines, "        ");
  if (mode.raw) out += `        return ${awaited}\n`;
  else if (!op.responseType) out += `        ${awaited}\n`;
  else out += `        return cast(${response}, ${mode.async ? `(${awaited})` : awaited}.data)\n`;

  if (op.pagination && op.itemType && !mode.raw) {
    const fetch = `self._client._request(${[specName(op), pathDict, `{**${op.paramsType ? "params" : "{}"}, **page}`, "request_options"].join(", ")})`;
    out += "\n";
    out += `    def ${name}_all(\n${args.map((a) => `        ${a},\n`).join("")}    ) -> ${mode.async ? "AsyncIterator" : "Iterator"}[${op.itemType}]:\n`;
    out += docstring([`Every item of \`${name}\`, fetching the next page as you iterate.`], "        ");
    if (mode.async) {
      out += `        async def fetch(page: Dict[str, Any]) -> Any:\n            return (await ${fetch}).data\n\n`;
      out += `        return apaginate(${pagesName(op)}, fetch, ${op.paramsType ? "params" : "{}"})\n`;
    } else {
      out += `        def fetch(page: Dict[str, Any]) -> Any:\n            return ${fetch}.data\n\n`;
      out += `        return paginate(${pagesName(op)}, fetch, ${op.paramsType ? "params" : "{}"})\n`;
    }
  }
  return out;
}

function emitResource(r: Resource, mode: Mode): string {
  const helpers = RESOURCE_BASES[r.tag];
  const base =
    helpers && !mode.raw ? PY_BASES[helpers][mode.async ? 1 : 0] : mode.async ? "AsyncAPIResource" : "SyncAPIResource";
  let out = `class ${className(r, mode)}(${base}):\n`;
  if (mode.raw) out += docstring([`\`${className(r, { ...mode, raw: false })}\`, returning an \`APIResponse\` with the status and headers.`], "    ");
  else if (r.description) out += docstring([brief(r.description)], "    ");
  out += "\n";
  if (!mode.raw) {
    const raw = className(r, { ...mode, raw: true });
    out += "    @cached_property\n";
    out += `    def with_response(self) -> ${raw}:\n`;
    out += docstring(["The same methods, returning an `APIResponse` with the status code and headers."], "        ");
    out += `        return ${raw}(self._client)\n\n`;
  }
  out += r.operations.map((op) => emitMethod(op, mode)).join("\n");
  return out;
}

function emitResources(api: Api): string {
  const used = new Set<string>();
  for (const r of api.resources) {
    for (const op of r.operations) {
      if (op.paramsType && !op.paramsOpaque) used.add(op.paramsType);
      if (op.responseType) used.add(op.responseType);
      if (op.itemType && op.pagination) used.add(op.itemType);
    }
  }

  let out = `# ${HEADER}\n# fmt: off\nfrom __future__ import annotations\n\n`;
  out += "from functools import cached_property\n";
  out += "from typing import Any, AsyncIterator, Dict, Iterator, Optional, Union, cast\n\n";
  out += "from typing_extensions import Unpack\n\n";
  out += "from .._base_client import AsyncAPIClient, OperationSpec, SyncAPIClient\n";
  out += "from .._pagination import Pagination, apaginate, paginate\n";
  out += "from .._resource import AsyncAPIResource, SyncAPIResource\n";
  out += "from .._response import APIResponse\n";
  out += "from .._types import RequestOptions\n";
  out += "from .._webhooks import AsyncWebhookHelpers, WebhookHelpers\n";
  out += `from .types import (\n${[...used].sort().map((t) => `    ${t},\n`).join("")})\n\n`;
  out += emitSpecs(api);

  for (const mode of [
    { async: false, raw: true },
    { async: false, raw: false },
    { async: true, raw: true },
    { async: true, raw: false },
  ]) {
    for (const r of api.resources) out += "\n\n" + emitResource(r, mode);
  }

  for (const isAsync of [false, true]) {
    const name = isAsync ? "AsyncConnectResources" : "ConnectResources";
    out += `\n\nclass ${name}(${isAsync ? "AsyncAPIClient" : "SyncAPIClient"}):\n`;
    out += docstring(["The resources of the API, one per tag of the OpenAPI document."], "    ");
    for (const r of api.resources) {
      const cls = className(r, { async: isAsync, raw: false });
      out += `\n    @cached_property\n    def ${snake(r.name)}(self) -> ${cls}:\n`;
      if (r.description) out += docstring([brief(r.description, 300)], "        ");
      out += `        return ${cls}(self)\n`;
    }
  }
  return out;
}

export function emitPython(api: Api): Record<string, string> {
  checkNames(api, new Set(api.types.map((t) => t.name)));
  return {
    "__init__.py": `# ${HEADER}\n`,
    "types.py": emitTypes(api),
    "resources.py": emitResources(api),
  };
}
