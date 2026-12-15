import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import type { Api, NamedType, Operation, Prop, TypeNode } from "../ir.ts";
import { camel, goName } from "../names.ts";
import { HEADER, brief, operationDoc } from "./shared.ts";

const GO_KEYWORDS = new Set([
  "break", "case", "chan", "const", "continue", "default", "defer", "else", "fallthrough", "for", "func", "go",
  "goto", "if", "import", "interface", "map", "package", "range", "return", "select", "struct", "switch", "type", "var",
]);

const nonNull = (t: TypeNode): TypeNode[] => (t.kind === "union" ? t.variants.filter((v) => v.kind !== "null") : t.kind === "null" ? [] : [t]);
const isNullable = (t: TypeNode): boolean => t.kind === "union" && t.variants.some((v) => v.kind === "null");

/** The Go type of a value, without the pointer that optional fields get. */
function goType(t: TypeNode, enums: Set<string>): string {
  const variants = nonNull(t);
  if (variants.length !== 1) return "any";
  const v = variants[0];
  switch (v.kind) {
    case "string":
      return v.format === "binary" ? "File" : "string";
    case "integer":
      return "int";
    case "number":
      return "float64";
    case "boolean":
      return "bool";
    case "array":
      return `[]${goType(v.items, enums)}`;
    case "map":
      return `map[string]${goType(v.values, enums)}`;
    case "ref":
      return v.name;
    default:
      return "any";
  }
}

/** Optional or nullable scalars and structs become pointers; slices, maps and `any` already have a nil. */
function fieldType(p: { type: TypeNode; required: boolean }, enums: Set<string>, structs: Set<string>): string {
  const base = goType(p.type, enums);
  const pointable = ["string", "int", "float64", "bool"].includes(base) || enums.has(base) || structs.has(base);
  return pointable && (!p.required || isNullable(p.type)) ? `*${base}` : base;
}

function comment(text: string, indent = ""): string {
  if (!text) return "";
  return `${indent}// ${text.replace(/\n/g, " ")}\n`;
}

function uniqueFieldNames(props: Prop[]): string[] {
  const used = new Map<string, number>();
  return props.map((p) => {
    let name = goName(p.name) || "Field";
    if (/^[0-9]/.test(name)) name = `F${name}`;
    const n = used.get(name) ?? 0;
    used.set(name, n + 1);
    return n ? `${name}${n + 1}` : name;
  });
}

function emitStruct(
  t: NamedType,
  enums: Set<string>,
  structs: Set<string>,
  tagFor: (p: Prop) => string,
  sendsNull: (p: Prop) => boolean = () => false,
): string {
  const props = t.object!.properties;
  const names = uniqueFieldNames(props);
  let out = t.description ? comment(`${t.name}: ${brief(t.description, 300)}`) : "";
  out += `type ${t.name} struct {\n`;
  props.forEach((p, i) => {
    if (p.description) out += comment(brief(p.description, 300), "\t");
    // With omitempty a nil pointer is dropped, so an optional field could never carry null.
    const type = sendsNull(p) ? `*Nullable[${goType(p.type, enums)}]` : fieldType(p, enums, structs);
    out += `\t${names[i]} ${type} \`${tagFor(p)}\`\n`;
  });
  return `${out}}\n`;
}

function enumConstName(type: string, value: string, used: Set<string>): string {
  let name = `${type}${goName(value) || "Empty"}`;
  let n = 2;
  while (used.has(name)) name = `${type}${goName(value)}${n++}`;
  used.add(name);
  return name;
}

/** Named types only ever sent in a JSON body: there an optional field may have to say null. */
function requestOnlyTypes(api: Api, ops: Operation[]): Set<string> {
  const byName = new Map(api.types.map((t) => [t.name, t]));
  const reach = (roots: string[]): Set<string> => {
    const seen = new Set<string>();
    const stack = [...roots];
    const visit = (t: TypeNode): void => {
      if (t.kind === "ref") stack.push(t.name);
      else if (t.kind === "array") visit(t.items);
      else if (t.kind === "map") visit(t.values);
      else if (t.kind === "union") t.variants.forEach(visit);
    };
    while (stack.length) {
      const name = stack.pop()!;
      const t = byName.get(name);
      if (!t || seen.has(name)) continue;
      seen.add(name);
      t.object?.properties.forEach((p) => visit(p.type));
      if (t.object?.additional) visit(t.object.additional);
      if (t.alias) visit(t.alias);
    }
    return seen;
  };
  const sent = reach(ops.filter((o) => o.bodyKind === "json" && o.paramsType).map((o) => o.paramsType!));
  const received = reach([...ops.flatMap((o) => [o.responseType, o.itemType]), "WebhookEvent"].filter((n): n is string => !!n));
  return new Set([...sent].filter((n) => !received.has(n)));
}

/**
 * Gives every string enum written inline on a field a named type of its own, `<Struct><Field>`,
 * so it gets constants like the enums the spec names.
 */
function nameInlineEnums(types: NamedType[]): NamedType[] {
  const taken = new Set(types.map((t) => t.name));
  const out: NamedType[] = [];
  for (const t of types) {
    if (!t.object) {
      out.push(t);
      continue;
    }
    const extra: NamedType[] = [];
    const names = uniqueFieldNames(t.object.properties);
    const lift = (node: TypeNode, name: string, description?: string): TypeNode => {
      if (node.kind === "string" && node.enum) {
        let typeName = name;
        while (taken.has(typeName)) typeName = `${typeName}Value`;
        taken.add(typeName);
        extra.push({ name: typeName, description, alias: node });
        return { kind: "ref", name: typeName };
      }
      if (node.kind === "array") return { ...node, items: lift(node.items, name, description) };
      if (node.kind === "union" && nonNull(node).length === 1) {
        return { ...node, variants: node.variants.map((v) => (v.kind === "null" ? v : lift(v, name, description))) };
      }
      return node;
    };
    const properties = t.object.properties.map((p, i) => ({ ...p, type: lift(p.type, `${t.name}${names[i]}`, p.description) }));
    out.push({ ...t, object: { ...t.object, properties } }, ...extra);
  }
  return out;
}

function emitTypes(api: Api, ops: Operation[]): { code: string; enums: Set<string>; structs: Set<string> } {
  const enums = new Set<string>();
  const structs = new Set<string>();
  for (const t of api.types) {
    if (t.object) structs.add(t.name);
    else if (t.alias?.kind === "string" && t.alias.enum) enums.add(t.name);
  }

  const requestOnly = requestOnlyTypes(api, ops);
  const paramsTypes = new Map<string, Operation>();
  for (const op of ops) if (op.paramsType && !op.paramsOpaque) paramsTypes.set(op.paramsType, op);

  let code = "";
  const usedConsts = new Set<string>();
  for (const t of api.types) {
    if (t.object) {
      const op = paramsTypes.get(t.name);
      const inJsonBody = (p: Prop) => !!op && op.bodyKind === "json" && !op.queryParams.some((q) => q.name === p.name);
      code += emitStruct(
        t,
        enums,
        structs,
        (p) => {
          if (op && op.queryParams.some((q) => q.name === p.name)) return `query:"${p.name}" json:"-"`;
          if (op?.bodyKind === "multipart") return `form:"${p.name}" json:"-"`;
          const optional = !p.required ? ",omitempty" : "";
          return `json:"${p.name}${optional}"`;
        },
        (p) => requestOnly.has(t.name) && (!op || inJsonBody(p)) && !p.required && isNullable(p.type),
      );
    } else if (enums.has(t.name)) {
      const values = (t.alias as { enum: string[] }).enum;
      code += t.description ? comment(`${t.name}: ${brief(t.description, 300)}`) : "";
      code += `type ${t.name} string\n\nconst (\n`;
      for (const v of values) code += `\t${enumConstName(t.name, v, usedConsts)} ${t.name} = ${JSON.stringify(v)}\n`;
      code += ")\n";
    } else {
      code += t.description ? comment(`${t.name}: ${brief(t.description, 300)}`) : "";
      code += `type ${t.name} = ${goType(t.alias ?? { kind: "any" }, enums)}\n`;
    }
    code += "\n";
  }

  code += "// WebhookEventTypes lists every value of WebhookEvent.Type.\n";
  code += `var WebhookEventTypes = []string{${api.webhookEvents.map((e) => JSON.stringify(e)).join(", ")}}\n`;
  return { code, enums, structs };
}

function argName(name: string): string {
  const n = camel(name);
  return GO_KEYWORDS.has(n) ? `${n}Value` : n;
}

function emitOperation(op: Operation, service: string): string {
  const name = goName(op.operationId);
  const args = ["ctx context.Context", ...op.pathParams.map((p) => `${argName(p.name)} ${p.type.kind === "integer" ? "int" : "string"}`)];
  if (op.bodyKind === "binary") args.push("data io.Reader");
  if (op.paramsType) args.push(op.paramsOpaque ? "params any" : `params *${op.paramsType}`);
  args.push("opts ...Option");

  const path = op.pathParams.length
    ? `map[string]string{${op.pathParams.map((p) => `${JSON.stringify(p.name)}: ${p.type.kind === "integer" ? `strconv.Itoa(${argName(p.name)})` : argName(p.name)}`).join(", ")}}`
    : "nil";
  const spec = `&operation{method: "${op.method}", path: "${op.path}", body: "${op.bodyKind ?? ""}", idempotency: "${op.idempotency ?? ""}", auth: ${op.auth}, customerToken: ${op.customerToken}}`;
  const paramsArg = op.paramsType ? "params" : "nil";
  const dataArg = op.bodyKind === "binary" ? "data" : "nil";

  let out = operationDoc(op).map((l, i) => (i === 0 ? `// ${name}: ${l}` : l ? `// ${l}` : "//")).join("\n") + "\n";
  if (op.responseType) {
    out += `func (s *${service}) ${name}(${args.join(", ")}) (*${op.responseType}, error) {\n`;
    out += `\tvar out ${op.responseType}\n`;
    out += `\tif err := s.client.do(ctx, ${spec}, ${path}, ${paramsArg}, ${dataArg}, nil, &out, opts); err != nil {\n\t\treturn nil, err\n\t}\n`;
    out += "\treturn &out, nil\n}\n";
  } else {
    out += `func (s *${service}) ${name}(${args.join(", ")}) error {\n`;
    out += `\treturn s.client.do(ctx, ${spec}, ${path}, ${paramsArg}, ${dataArg}, nil, nil, opts)\n}\n`;
  }

  if (op.pagination && op.itemType && !op.paramsOpaque) {
    const pageArgs = args.filter((a) => !a.startsWith("opts"));
    const p = op.pagination;
    const pg = p.style === "page" ? `pagination{style: "page"}` : `pagination{style: "cursor", param: "${p.param}", items: "${p.items}", next: []string{${p.next.map((k) => JSON.stringify(k)).join(", ")}}}`;
    out += `\n// ${name}All iterates over every item of ${name}, fetching the next page as the loop advances.\n`;
    out += `func (s *${service}) ${name}All(${[...pageArgs, "opts ...Option"].join(", ")}) iter.Seq2[${op.itemType}, error] {\n`;
    out += `\treturn paginate[${op.itemType}](ctx, s.client, ${spec}, ${path}, ${op.paramsType ? "params" : "nil"}, ${pg}, opts)\n}\n`;
  }
  return out;
}

function gofmt(source: string, file: string): string {
  const candidates = [process.env.GOFMT, "/usr/local/go/bin/gofmt", "gofmt"].filter(Boolean) as string[];
  const bin = candidates.find((c) => c === "gofmt" || existsSync(c))!;
  const result = spawnSync(bin, [], { input: source, encoding: "utf8" });
  if (result.error || result.status !== 0) {
    throw new Error(`gofmt failed on ${file} (Go must be installed to generate the Go SDK): ${result.error?.message ?? result.stderr}`);
  }
  return result.stdout;
}

export function emitGo(api: Api): Record<string, string> {
  const ops = api.resources.flatMap((r) => r.operations);
  const { code } = emitTypes({ ...api, types: nameInlineEnums(api.types) }, ops);
  const header = `// ${HEADER}\n\npackage connect\n\n`;

  const types = gofmt(`${header}${code}`, "zz_generated_types.go");

  let res = `${header}import (\n\t"context"\n\t"io"\n\t"iter"\n\t"strconv"\n)\n\n`;
  res += "var (\n\t_ io.Reader\n\t_ iter.Seq2[int, error]\n\t_ = strconv.Itoa\n)\n\n";
  res += "// resources holds one service per tag of the API reference.\ntype resources struct {\n";
  for (const r of api.resources) {
    if (r.description) res += comment(brief(r.description, 300), "\t");
    res += `\t${goName(r.name)} *${goName(r.name)}Service\n`;
  }
  res += "}\n\nfunc newResources(c *Client) resources {\n\treturn resources{\n";
  for (const r of api.resources) res += `\t\t${goName(r.name)}: &${goName(r.name)}Service{client: c},\n`;
  res += "\t}\n}\n\n";
  for (const r of api.resources) {
    const service = `${goName(r.name)}Service`;
    res += `// ${service} groups the operations of the ${r.tag} tag.\ntype ${service} struct {\n\tclient *Client\n}\n\n`;
    res += r.operations.map((op) => emitOperation(op, service)).join("\n");
    res += "\n";
  }

  return {
    "zz_generated_types.go": types,
    "zz_generated_resources.go": gofmt(res, "zz_generated_resources.go"),
  };
}
