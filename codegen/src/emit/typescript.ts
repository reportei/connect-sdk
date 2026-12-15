import type { Api, NamedType, Operation, TypeNode } from "../ir.ts";
import { camel, pascal } from "../names.ts";
import { HEADER, RESOURCE_BASES, brief, operationDoc } from "./shared.ts";

const IDENT = /^[A-Za-z_$][A-Za-z0-9_$]*$/;
const key = (name: string) => (IDENT.test(name) ? name : JSON.stringify(name));

function tsType(t: TypeNode): string {
  switch (t.kind) {
    case "string":
      if (t.enum) return t.enum.map((v) => JSON.stringify(v)).join(" | ");
      return t.format === "binary" ? "Uploadable" : "string";
    case "integer":
    case "number":
      return "number";
    case "boolean":
      return "boolean";
    case "null":
      return "null";
    case "any":
      return "unknown";
    case "array": {
      const inner = tsType(t.items);
      return /[|&\s]/.test(inner) ? `Array<${inner}>` : `${inner}[]`;
    }
    case "map":
      return `Record<string, ${tsType(t.values)}>`;
    case "ref":
      return t.name;
    case "union":
      return t.variants.map(tsType).join(" | ");
  }
}

function doc(lines: string[], indent = ""): string {
  const clean = lines.map((l) => l.replace(/\*\//g, "*\\/"));
  if (clean.length === 1) return `${indent}/** ${clean[0]} */\n`;
  return `${indent}/**\n${clean.map((l) => `${indent} *${l ? ` ${l}` : ""}`).join("\n")}\n${indent} */\n`;
}

function emitType(t: NamedType): string {
  const head = t.description ? doc([brief(t.description)]) : "";
  if (t.object) {
    const props = t.object.properties.map((p) => {
      const d = p.description ? doc([brief(p.description, 400)], "  ") : "";
      return `${d}  ${key(p.name)}${p.required ? "" : "?"}: ${tsType(p.type)};`;
    });
    if (t.object.additional) props.push(`  [key: string]: ${tsType(t.object.additional)} | undefined;`);
    return `${head}export interface ${t.name} {\n${props.join("\n")}\n}\n`;
  }
  return `${head}export type ${t.name} = ${tsType(t.alias ?? { kind: "any" })};\n`;
}

function spec(op: Operation): string {
  const parts = [
    `method: "${op.method}"`,
    `path: "${op.path}"`,
    `query: [${op.queryParams.map((p) => JSON.stringify(p.name)).join(", ")}]`,
    `body: ${op.bodyKind ? `"${op.bodyKind}"` : "null"}`,
    `idempotency: ${op.idempotency ? `"${op.idempotency}"` : "null"}`,
    `auth: ${op.auth}`,
    `customerToken: ${op.customerToken}`,
  ];
  return `{ ${parts.join(", ")} }`;
}

function emitOperation(op: Operation): string {
  const name = camel(op.operationId);
  const args: string[] = op.pathParams.map((p) => `${camel(p.name)}: string | number`);
  const pathObject = op.pathParams.length
    ? `{ ${op.pathParams.map((p) => `${JSON.stringify(p.name)}: ${camel(p.name)}`).join(", ")} }`
    : "{}";
  if (op.bodyKind === "binary") args.push("data: Uploadable");
  if (op.paramsType) args.push(`params${op.paramsRequired ? "" : "?"}: ${op.paramsType}`);
  args.push("options?: RequestOptions");
  const response = op.responseType ?? "void";
  const paramsArg = op.paramsType ? "params" : "undefined";
  const dataArg = op.bodyKind === "binary" ? ", data" : "";

  let out = doc(operationDoc(op), "  ");
  out += `  ${name}(${args.join(", ")}): APIPromise<${response}> {\n`;
  out += `    return this._client.request<${response}>(${spec(op)}, ${pathObject}, ${paramsArg}, options${dataArg});\n`;
  out += "  }\n";

  if (op.pagination && op.itemType) {
    const pageArgs = args.filter((a) => !a.startsWith("options"));
    const callArgs = op.pathParams.map((p) => camel(p.name));
    const pagination = JSON.stringify(op.pagination);
    out += "\n";
    out += doc([`Every item of {@link ${name}}, fetching the next page as you iterate.`], "  ");
    out += `  ${name}All(${[...pageArgs, "options?: RequestOptions"].join(", ")}): AsyncIterable<${op.itemType}> {\n`;
    out += `    return paginate<${op.itemType}>(${pagination}, (page) => this.${name}(${[...callArgs, `{ ...params, ...page } as ${op.paramsType}`, "options"].join(", ")}), params);\n`;
    out += "  }\n";
  }
  return out;
}

export function emitTypeScript(api: Api): Record<string, string> {
  const types = `// ${HEADER}\n/* eslint-disable */\nimport type { Uploadable } from "../core/uploads.js";\n\n${api.types
    .map(emitType)
    .join("\n")}\n/** Every webhook event type, as \`WebhookEvent.type\` carries it. */\nexport const WEBHOOK_EVENT_TYPES = ${JSON.stringify(
    api.webhookEvents,
  )} as const;\n`;

  const usedTypes = new Set<string>();
  for (const r of api.resources) {
    for (const op of r.operations) {
      if (op.paramsType) usedTypes.add(op.paramsType);
      if (op.responseType) usedTypes.add(op.responseType);
      if (op.itemType) usedTypes.add(op.itemType);
    }
  }

  let resources = `// ${HEADER}\n/* eslint-disable */\n`;
  resources += `import { APIResource, BaseClient } from "../core/client.js";\n`;
  resources += `import type { APIPromise } from "../core/api-promise.js";\n`;
  resources += `import type { RequestOptions } from "../core/request-options.js";\n`;
  resources += `import { paginate } from "../core/pagination.js";\n`;
  resources += `import type { Uploadable } from "../core/uploads.js";\n`;
  resources += `import { WebhookHelpers } from "../core/webhooks.js";\n`;
  resources += `import type {\n${[...usedTypes].sort().map((t) => `  ${t},`).join("\n")}\n} from "./types.js";\n\n`;

  for (const r of api.resources) {
    const base = RESOURCE_BASES[r.tag] ?? "APIResource";
    if (r.description) resources += doc([brief(r.description)]);
    resources += `export class ${pascal(r.name)} extends ${base} {\n`;
    resources += r.operations.map(emitOperation).join("\n");
    resources += "}\n\n";
  }

  resources += `/** The resources of the API, one per tag of the OpenAPI document. */\nexport abstract class ConnectResources extends BaseClient {\n`;
  for (const r of api.resources) {
    if (r.description) resources += doc([brief(r.description, 300)], "  ");
    resources += `  readonly ${camel(r.name)}: ${pascal(r.name)} = new ${pascal(r.name)}(this);\n`;
  }
  resources += "}\n";

  return { "types.ts": types, "resources.ts": resources };
}
