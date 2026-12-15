import type { Api, NamedType, Operation, Resource, TypeNode } from "../ir.ts";
import { camel, pascal } from "../names.ts";
import { HEADER, RESOURCE_BASES, brief } from "./shared.ts";

const NAMESPACE = "Reportei\\Connect\\Generated";
const FILE_HEAD = `<?php\n\n// ${HEADER}\n\ndeclare(strict_types=1);\n\n`;
const WRAP = 96;

/** Names PHP refuses as class names. */
const RESERVED_CLASSES = new Set(
  [
    "abstract", "and", "array", "as", "bool", "break", "callable", "case", "catch", "class", "clone", "const",
    "continue", "declare", "default", "do", "echo", "else", "empty", "enum", "eval", "exit", "extends", "false",
    "final", "float", "fn", "for", "foreach", "function", "global", "goto", "if", "implements", "include",
    "instanceof", "int", "interface", "isset", "iterable", "list", "match", "mixed", "namespace", "never", "new",
    "null", "numeric", "object", "or", "print", "private", "protected", "public", "readonly", "require",
    "resource", "return", "self", "static", "string", "switch", "throw", "trait", "true", "try", "unset", "use",
    "var", "void", "while", "xor", "yield",
  ],
);

/** Methods of the hand-written base classes that an operation must not shadow. */
const BASE_METHODS = new Set(["withResponse", "request", "paginate", "verify", "__construct", "__debugInfo"]);
const RESERVED_ARGS = new Set(["params", "options", "data", "this"]);

const OPTIONS_SHAPE =
  "array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>}";
const BINARY_TYPE = "string|resource|\\SplFileInfo|\\Psr\\Http\\Message\\StreamInterface";
const FILE_TYPE = `${BINARY_TYPE}|array{contents: mixed, filename?: string}`;

const str = (value: string): string => `'${value.replace(/\\/g, "\\\\").replace(/'/g, "\\'")}'`;
const list = (values: string[]): string => `[${values.map(str).join(", ")}]`;

function className(name: string): string {
  const p = pascal(name);
  return RESERVED_CLASSES.has(p.toLowerCase()) ? `${p}Resource` : p;
}

function argName(name: string): string {
  const c = camel(name);
  return RESERVED_ARGS.has(c) ? `${c}Param` : c;
}

function constName(value: string): string {
  const name = value.replace(/[^A-Za-z0-9]+/g, "_").replace(/^_+|_+$/g, "").toUpperCase();
  return /^[0-9]/.test(name) ? `_${name}` : name;
}

function wrap(text: string, width = WRAP): string[] {
  const lines: string[] = [];
  let line = "";
  for (const word of text.split(" ")) {
    if (line && line.length + word.length + 1 > width) {
      lines.push(line);
      line = word;
    } else {
      line = line ? `${line} ${word}` : word;
    }
  }
  if (line) lines.push(line);
  return lines;
}

function doc(lines: string[], indent = ""): string {
  const clean = lines.map((l) => l.replace(/\*\//g, "*\\/"));
  if (clean.length === 1 && !clean[0].startsWith("@")) return `${indent}/** ${clean[0]} */\n`;
  return `${indent}/**\n${clean.map((l) => `${indent} *${l ? ` ${l}` : ""}`).join("\n")}\n${indent} */\n`;
}

/** How many levels of nested objects get an array shape; deeper ones stay `array<string, mixed>`. */
const MAX_DEPTH = 5;

interface DocContext {
  seen: Set<string>;
  depth: number;
  indent: string;
}

const ROOT: DocContext = { seen: new Set(), depth: 0, indent: "" };

function shapeKey(name: string): string {
  return /^[A-Za-z_][A-Za-z0-9_]*$/.test(name) ? name : str(name);
}

/** The array shape of an object type, one field per line, so IDEs complete its keys. */
function objectDoc(named: NamedType, types: Map<string, NamedType>, ctx: DocContext): string {
  const { properties, additional } = named.object!;
  if (properties.length === 0) return `array<string, ${additional ? docType(additional, types, ctx) : "mixed"}>`;
  if (ctx.depth >= MAX_DEPTH || ctx.seen.has(named.name)) return "array<string, mixed>";
  const inner: DocContext = { seen: new Set([...ctx.seen, named.name]), depth: ctx.depth + 1, indent: `${ctx.indent}    ` };
  const fields = properties.map((p) => `${inner.indent}${shapeKey(p.name)}${p.required ? "" : "?"}: ${docType(p.type, types, inner)}`);
  return `array{\n${fields.join(",\n")}\n${ctx.indent}}`;
}

/** The PHPDoc type of a value, as the decoded JSON arrays carry it. */
function docType(t: TypeNode, types: Map<string, NamedType>, ctx: DocContext = ROOT): string {
  switch (t.kind) {
    case "string":
      if (t.enum) return t.enum.map(str).join("|");
      return t.format === "binary" ? FILE_TYPE : "string";
    case "integer":
      return "int";
    case "number":
      return "int|float";
    case "boolean":
      return "bool";
    case "null":
      return "null";
    case "any":
      return "mixed";
    case "array":
      return `list<${docType(t.items, types, ctx)}>`;
    case "map":
      return `array<string, ${docType(t.values, types, ctx)}>`;
    case "ref": {
      const named = types.get(t.name);
      if (!named) return "array<string, mixed>";
      if (named.object) return objectDoc(named, types, ctx);
      if (ctx.seen.has(t.name)) return "mixed";
      return docType(named.alias ?? { kind: "any" }, types, { ...ctx, seen: new Set([...ctx.seen, t.name]) });
    }
    case "union": {
      const parts = [...new Set(t.variants.map((v) => docType(v, types, ctx)))];
      return parts.includes("mixed") ? "mixed" : parts.join("|");
    }
  }
}

/** `@param` lines for the params array: an array shape when the params type is a plain object. */
function paramsDoc(op: Operation, types: Map<string, NamedType>): string[] {
  const named = op.paramsType ? types.get(op.paramsType) : undefined;
  if (!named?.object || named.object.additional || named.object.properties.length === 0) {
    return [`@param array<string, mixed> $params ${op.paramsType ?? "Query and body fields"}.`];
  }
  const shape = objectDoc(named, types, ROOT);
  const lines = shape.split("\n");
  const fields = lines.slice(1, -1).map((l) => l.trim().replace(/,$/, ""));
  if (lines.length <= 4 && fields.join(", ").length < 70) return [`@param array{${fields.join(", ")}} $params`];
  return `@param ${shape} $params`.split("\n");
}

/** `@return` lines: the response's array shape, or what stands in for it. */
function returnDoc(op: Operation, types: Map<string, NamedType>): string[] {
  if (!op.responseType) return ["@return null No content."];
  return `@return ${docType({ kind: "ref", name: op.responseType }, types)} ${op.responseType}.`.split("\n");
}

function phpSpec(op: Operation, types: Map<string, NamedType>): string {
  const params = op.paramsType ? types.get(op.paramsType) : undefined;
  const files =
    op.bodyKind === "multipart"
      ? (params?.object?.properties ?? [])
          .filter((p) => JSON.stringify(p.type).includes('"binary"'))
          .map((p) => p.name)
      : [];
  const parts = [
    `'method' => ${str(op.method)}`,
    `'path' => ${str(op.path)}`,
    `'query' => ${list(op.queryParams.map((p) => p.name))}`,
    `'body' => ${op.bodyKind ? str(op.bodyKind) : "null"}`,
    `'files' => ${list(files)}`,
    `'idempotency' => ${op.idempotency ? str(op.idempotency) : "null"}`,
    `'auth' => ${op.auth}`,
    `'customerToken' => ${op.customerToken}`,
  ];
  return `[${parts.join(", ")}]`;
}

function emitOperation(op: Operation, types: Map<string, NamedType>): string {
  const name = camel(op.operationId);
  if (BASE_METHODS.has(name)) throw new Error(`php: operation ${op.operationId} shadows a base method`);

  const pathArgs = op.pathParams.map((p) => ({ name: p.name, arg: argName(p.name) }));
  const args: string[] = pathArgs.map((p) => `string|int $${p.arg}`);
  if (op.bodyKind === "binary") args.push("mixed $data");
  if (op.paramsType) args.push(op.paramsRequired ? "array $params" : "array $params = []");
  args.push("array $options = []");
  const pathArray = `[${pathArgs.map((p) => `${str(p.name)} => $${p.arg}`).join(", ")}]`;

  const lines = [...wrap(op.summary.replace(/\s+/g, " ").trim())];
  const extra = brief(op.description);
  if (extra && extra !== op.summary.trim()) lines.push("", ...wrap(extra));
  lines.push("", `${op.method} ${op.path}`, "");
  if (op.bodyKind === "binary") lines.push(`@param ${BINARY_TYPE} $data The file contents.`);
  if (op.paramsType) lines.push(...paramsDoc(op, types));
  lines.push(`@param ${OPTIONS_SHAPE} $options`);
  lines.push(...returnDoc(op, types), "");
  if (op.deprecated) lines.push("@deprecated");
  lines.push("@throws \\Reportei\\Connect\\Exceptions\\ApiException");

  const callArgs = [phpSpec(op, types), pathArray, op.paramsType ? "$params" : "[]", "$options"];
  if (op.bodyKind === "binary") callArgs.push("$data");

  let out = doc(lines, "    ");
  out += `    public function ${name}(${args.join(", ")}): mixed\n    {\n`;
  out += `        return $this->request(\n${callArgs.map((a) => `            ${a},`).join("\n")}\n        );\n    }\n`;

  if (op.pagination && op.itemType) {
    const pageArgs = args.filter((a) => !a.includes("$options"));
    const fetchArgs = [...pathArgs.map((p) => `$${p.arg}`), "[...$params, ...$page]", "$options"];
    const pagination =
      op.pagination.style === "page"
        ? "['style' => 'page']"
        : `['style' => 'cursor', 'param' => ${str(op.pagination.param)}, 'items' => ${str(op.pagination.items)}, 'next' => ${list(op.pagination.next)}]`;
    const allLines = [
      `Every item of {@see ${name}()}, fetching the next page as you iterate.`,
      "",
      ...(op.paramsType ? paramsDoc(op, types) : []),
      `@param ${OPTIONS_SHAPE} $options`,
      ...`@return \\Generator<int, ${docType({ kind: "ref", name: op.itemType }, types)}> ${op.itemType} items.`.split("\n"),
      "",
      ...(op.deprecated ? ["@deprecated"] : []),
      "@throws \\Reportei\\Connect\\Exceptions\\ApiException",
    ];
    out += "\n";
    out += doc(allLines, "    ");
    out += `    public function ${name}All(${[...pageArgs, "array $options = []"].join(", ")}): \\Generator\n    {\n`;
    out += `        return $this->paginate(\n            ${pagination},\n`;
    out += `            fn (array $page): mixed => $this->${name}(${fetchArgs.join(", ")}),\n`;
    out += `            ${op.paramsType ? "$params" : "[]"},\n        );\n    }\n`;
  }
  return out;
}

function emitResource(r: Resource, types: Map<string, NamedType>): string {
  const base = RESOURCE_BASES[r.tag] ?? "ApiResource";
  let out = FILE_HEAD;
  out += `namespace ${NAMESPACE}\\Resources;\n\n`;
  out += `use Reportei\\Connect\\Core\\${base};\n\n`;
  if (r.description) out += doc(wrap(brief(r.description)));
  out += `final class ${className(r.name)} extends ${base}\n{\n`;
  out += r.operations.map((op) => emitOperation(op, types)).join("\n");
  out += "}\n";
  return out;
}

function emitConnectResources(api: Api): string {
  let out = FILE_HEAD;
  out += `namespace ${NAMESPACE};\n\n`;
  out += "use Reportei\\Connect\\Core\\BaseClient;\n\n";
  out += doc(["The resources of the API, one per tag of the OpenAPI document."]);
  out += "abstract class ConnectResources extends BaseClient\n{\n";
  out += api.resources
    .map((r) => {
      const d = r.description ? doc(wrap(brief(r.description, 300)), "    ") : "";
      return `${d}    public readonly Resources\\${className(r.name)} $${camel(r.name)};\n`;
    })
    .join("\n");
  out += "\n    protected function bootResources(): void\n    {\n";
  for (const r of api.resources) out += `        $this->${camel(r.name)} = new Resources\\${className(r.name)}($this);\n`;
  out += "    }\n}\n";
  return out;
}

function emitWebhookEventType(api: Api): string {
  let out = FILE_HEAD;
  out += `namespace ${NAMESPACE};\n\n`;
  out += doc(["Every webhook event type, as the `type` of an event carries it."]);
  out += "final class WebhookEventType\n{\n";
  for (const event of api.webhookEvents) out += `    public const ${constName(event)} = ${str(event)};\n`;
  out += "\n    /** @var list<string> */\n";
  out += `    public const ALL = [\n${api.webhookEvents.map((e) => `        self::${constName(e)},`).join("\n")}\n    ];\n`;
  out += "\n    private function __construct()\n    {\n    }\n}\n";
  return out;
}

export function emitPhp(api: Api): Record<string, string> {
  const types = new Map(api.types.map((t) => [t.name, t]));
  const files: Record<string, string> = {
    "ConnectResources.php": emitConnectResources(api),
    "WebhookEventType.php": emitWebhookEventType(api),
  };
  for (const r of api.resources) files[`Resources/${className(r.name)}.php`] = emitResource(r, types);
  return files;
}
