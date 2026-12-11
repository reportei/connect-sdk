import { pascal } from "./names.ts";

export type TypeNode =
  | { kind: "string"; enum?: string[]; format?: string }
  | { kind: "integer" }
  | { kind: "number" }
  | { kind: "boolean" }
  | { kind: "null" }
  | { kind: "any" }
  | { kind: "array"; items: TypeNode }
  | { kind: "map"; values: TypeNode }
  | { kind: "ref"; name: string }
  | { kind: "union"; variants: TypeNode[] };

export interface Prop {
  name: string;
  type: TypeNode;
  required: boolean;
  description?: string;
}

export interface NamedType {
  name: string;
  description?: string;
  /** An object with known properties, or an alias of any other shape. */
  object?: { properties: Prop[]; additional?: TypeNode };
  alias?: TypeNode;
}

export interface Param {
  name: string;
  type: TypeNode;
  required: boolean;
  description?: string;
}

export type Pagination =
  | { style: "page" }
  | { style: "cursor"; param: string; items: string; next: string[] };

export interface Operation {
  operationId: string;
  resource: string;
  method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  path: string;
  summary: string;
  description?: string;
  deprecated: boolean;
  pathParams: Param[];
  queryParams: Param[];
  bodyKind: "json" | "multipart" | "binary" | null;
  bodyRequired: boolean;
  /** Names of the properties of an object body, sent in the body rather than the query. */
  bodyFields: string[];
  /** Name of the params type (query and body fields), or null when the operation takes none. */
  paramsType: string | null;
  paramsRequired: boolean;
  /** True when the params type is a union that the body accepts as a whole. */
  paramsOpaque: boolean;
  responseType: string | null;
  idempotency: "required" | "optional" | null;
  auth: boolean;
  customerToken: boolean;
  acceptLanguage: boolean;
  pagination: Pagination | null;
  itemType: string | null;
}

export interface Resource {
  tag: string;
  name: string;
  description?: string;
  operations: Operation[];
}

export interface Api {
  baseUrl: string;
  resources: Resource[];
  types: NamedType[];
  webhookEvents: string[];
}

const METHODS = ["get", "post", "put", "patch", "delete"] as const;
const EXCLUDED_TAGS = new Set(["LLM"]);
const EXCLUDED_OPERATIONS = new Set(["getStatus"]);

type Json = any;

/**
 * Normalizes the OpenAPI document into what every emitter needs: named types (inline
 * objects are lifted out with a name derived from where they sit, so all four languages
 * share the same type names) and one entry per operation.
 */
export function buildApi(spec: Json): Api {
  const schemas: Record<string, Json> = spec.components?.schemas ?? {};
  const parameters: Record<string, Json> = spec.components?.parameters ?? {};
  const responses: Record<string, Json> = spec.components?.responses ?? {};
  const types = new Map<string, NamedType>();
  const taken = new Set(Object.keys(schemas));

  const deref = (node: Json, table: Record<string, Json>): Json => {
    let current = node;
    while (current && current.$ref) current = table[current.$ref.split("/").pop()];
    return current;
  };

  const uniqueName = (base: string): string => {
    let name = base;
    let n = 2;
    while (taken.has(name)) name = `${base}${n++}`;
    taken.add(name);
    return name;
  };

  const hasShape = (s: Json): boolean =>
    s && typeof s === "object" && s.properties && Object.keys(s.properties).length > 0;

  const objectType = (s: Json, nameHint: string): { properties: Prop[]; additional?: TypeNode } => {
    const required = new Set<string>(s.required ?? []);
    const properties = Object.entries<Json>(s.properties ?? {}).map(([name, prop]) => ({
      name,
      type: toType(prop, `${nameHint}${pascal(name)}`),
      required: required.has(name),
      description: prop?.description,
    }));
    const additional =
      s.additionalProperties && typeof s.additionalProperties === "object"
        ? toType(s.additionalProperties, `${nameHint}Value`)
        : undefined;
    return { properties, additional };
  };

  const lift = (s: Json, nameHint: string): TypeNode => {
    const name = uniqueName(nameHint);
    types.set(name, { name, description: s.description, object: objectType(s, name) });
    return { kind: "ref", name };
  };

  const merge = (parts: Json[]): Json => {
    const out: Json = { type: "object", properties: {}, required: [] };
    for (const part of parts) {
      const p = part.$ref ? deref(part, schemas) : part;
      const flat = p.allOf ? merge(p.allOf) : p;
      Object.assign(out.properties, flat.properties ?? {});
      out.required.push(...(flat.required ?? []));
      if (flat.additionalProperties) out.additionalProperties = flat.additionalProperties;
    }
    return out;
  };

  function toType(s: Json, nameHint: string): TypeNode {
    if (!s || typeof s !== "object" || Object.keys(s).length === 0) return { kind: "any" };
    if (s.$ref) {
      const ref: TypeNode = { kind: "ref", name: s.$ref.split("/").pop() };
      return acceptsNull(deref(s, schemas)) ? union([ref, { kind: "null" }]) : ref;
    }
    if (s.allOf) return toType(merge(s.allOf), nameHint);
    const variants = s.oneOf ?? s.anyOf;
    if (variants) {
      const nodes = variants.map((v: Json, i: number) => toType(v, `${nameHint}Variant${i + 1}`));
      return union(nodes);
    }
    if ("const" in s) {
      return typeof s.const === "string" ? { kind: "string", enum: [s.const] } : primitive(typeof s.const);
    }
    const typeList: string[] = Array.isArray(s.type) ? s.type : s.type ? [s.type] : inferType(s);
    const nodes = typeList.map((t) => single(t, s, nameHint));
    return union(nodes);
  }

  /** A component declared as `["object", "null"]` stays nullable wherever it is referenced. */
  const acceptsNull = (s: Json): boolean =>
    !!s && ((Array.isArray(s.type) && s.type.includes("null")) || (s.oneOf ?? s.anyOf ?? []).some((v: Json) => v?.type === "null"));

  const inferType = (s: Json): string[] => {
    if (s.properties || s.additionalProperties) return ["object"];
    if (s.items) return ["array"];
    if (s.enum) return [typeof s.enum[0] === "string" ? "string" : "integer"];
    return [];
  };

  const primitive = (t: string): TypeNode => {
    if (t === "number") return { kind: "number" };
    if (t === "boolean") return { kind: "boolean" };
    return { kind: "any" };
  };

  function single(t: string, s: Json, nameHint: string): TypeNode {
    switch (t) {
      case "string": {
        const values = (s.enum ?? []).filter((v: unknown) => typeof v === "string");
        return values.length ? { kind: "string", enum: values } : { kind: "string", format: s.format };
      }
      case "integer":
        return { kind: "integer" };
      case "number":
        return { kind: "number" };
      case "boolean":
        return { kind: "boolean" };
      case "null":
        return { kind: "null" };
      case "array":
        return { kind: "array", items: toType(s.items ?? {}, `${nameHint}Item`) };
      case "object":
        if (hasShape(s)) return lift(s, nameHint);
        if (s.additionalProperties && typeof s.additionalProperties === "object") {
          return { kind: "map", values: toType(s.additionalProperties, `${nameHint}Value`) };
        }
        return { kind: "map", values: { kind: "any" } };
      default:
        return { kind: "any" };
    }
  }

  const union = (nodes: TypeNode[]): TypeNode => {
    const flat: TypeNode[] = [];
    for (const node of nodes) {
      for (const n of node.kind === "union" ? node.variants : [node]) {
        if (!flat.some((f) => JSON.stringify(f) === JSON.stringify(n))) flat.push(n);
      }
    }
    if (flat.length === 0 || flat.some((n) => n.kind === "any")) return { kind: "any" };
    return flat.length === 1 ? flat[0] : { kind: "union", variants: flat };
  };

  for (const [name, schema] of Object.entries<Json>(schemas)) {
    const s = schema.allOf ? { ...merge(schema.allOf), description: schema.description } : schema;
    if (hasShape(s) && !s.oneOf && !s.anyOf) {
      types.set(name, { name, description: s.description, object: objectType(s, name) });
    } else {
      const placeholder: NamedType = { name, description: s.description };
      types.set(name, placeholder);
      placeholder.alias = toType({ ...s, description: undefined }, name);
    }
  }

  const resources = new Map<string, Resource>();
  const tagInfo = new Map<string, string>((spec.tags ?? []).map((t: Json) => [t.name, t.description]));

  for (const [path, item] of Object.entries<Json>(spec.paths)) {
    for (const method of METHODS) {
      const op = item[method];
      if (!op) continue;
      const tag = op.tags?.[0];
      if (!tag || EXCLUDED_TAGS.has(tag) || EXCLUDED_OPERATIONS.has(op.operationId)) continue;

      const base = pascal(op.operationId);
      const params = [...(item.parameters ?? []), ...(op.parameters ?? [])].map((p: Json) => deref(p, parameters));
      const toParam = (p: Json): Param => ({
        name: p.name,
        type: toType(p.schema ?? {}, `${base}${pascal(p.name)}`),
        required: !!p.required,
        description: p.description,
      });
      const pathParams = params.filter((p) => p.in === "path").map(toParam);
      const queryParams = params.filter((p) => p.in === "query").map(toParam);
      const headerNames = params.filter((p) => p.in === "header").map((p) => p.name.toLowerCase());
      const idemParam = params.find((p) => p.in === "header" && p.name.toLowerCase() === "idempotency-key");

      let bodyKind: Operation["bodyKind"] = null;
      let bodySchema: Json = null;
      const body = op.requestBody;
      if (body) {
        const content = body.content ?? {};
        if (content["application/json"]) {
          bodyKind = "json";
          bodySchema = content["application/json"].schema;
        } else if (content["multipart/form-data"]) {
          bodyKind = "multipart";
          bodySchema = content["multipart/form-data"].schema;
        } else if (content["application/octet-stream"]) {
          bodyKind = "binary";
        }
      }

      const resolvedBody = bodySchema ? (bodySchema.$ref ? deref(bodySchema, schemas) : bodySchema) : null;
      const flatBody = resolvedBody?.allOf ? merge(resolvedBody.allOf) : resolvedBody;
      const bodyIsObject = flatBody && hasShape(flatBody) && !flatBody.oneOf && !flatBody.anyOf;

      let paramsType: string | null = null;
      let paramsOpaque = false;
      let bodyFields: string[] = [];
      const paramsName = `${base}Params`;
      if (bodyKind === "binary") {
        paramsType = null;
      } else if (bodySchema && !bodyIsObject) {
        paramsOpaque = true;
        paramsType = uniqueName(paramsName);
        types.set(paramsType, { name: paramsType, alias: toType(bodySchema, `${paramsType}Body`) });
      } else if (queryParams.length || bodyIsObject) {
        const required = new Set<string>(flatBody?.required ?? []);
        const bodyProps = Object.entries<Json>(flatBody?.properties ?? {});
        bodyFields = bodyProps.map(([n]) => n);
        paramsType = uniqueName(paramsName);
        const properties: Prop[] = [
          ...queryParams.map((p) => ({ name: p.name, type: p.type, required: p.required, description: p.description })),
          ...bodyProps.map(([n, p]) => ({
            name: n,
            type: toType(p, `${paramsType}${pascal(n)}`),
            required: required.has(n),
            description: p?.description,
          })),
        ];
        types.set(paramsType, { name: paramsType, object: { properties } });
      }
      const paramsRequired =
        !!(body?.required && bodyKind !== "binary") || queryParams.some((p) => p.required);

      const success = Object.keys(op.responses ?? {}).filter((c) => c.startsWith("2"));
      const responseSchemas = success
        .map((c) => deref(op.responses[c], responses))
        .map((r) => r?.content?.["application/json"]?.schema)
        .filter(Boolean);
      let responseType: string | null = null;
      if (responseSchemas.length) {
        const distinct = responseSchemas.filter(
          (s, i) => responseSchemas.findIndex((o) => JSON.stringify(o) === JSON.stringify(s)) === i,
        );
        const node = union(distinct.map((s) => toType(s, `${base}Response`)));
        if (node.kind === "ref") {
          responseType = node.name;
        } else {
          responseType = uniqueName(`${base}Response`);
          types.set(responseType, { name: responseType, alias: node });
        }
      }

      const security: Json[] = op.security ?? spec.security ?? [];
      const auth = security.length > 0;
      const customerToken = security.some((req: Json) => "customerToken" in req);

      const pagination = detectPagination(queryParams, responseSchemas[0] ? deref(responseSchemas[0], schemas) : null);
      const itemType = pagination ? itemTypeOf(responseType, pagination) : null;

      const resourceName = tag;
      if (!resources.has(resourceName)) {
        resources.set(resourceName, { tag, name: resourceName, description: tagInfo.get(tag), operations: [] });
      }
      resources.get(resourceName)!.operations.push({
        operationId: op.operationId,
        resource: resourceName,
        method: method.toUpperCase() as Operation["method"],
        path,
        summary: op.summary ?? op.operationId,
        description: op.description,
        deprecated: !!op.deprecated,
        pathParams,
        queryParams,
        bodyKind,
        bodyRequired: !!body?.required,
        bodyFields,
        paramsType,
        paramsRequired,
        paramsOpaque,
        responseType,
        idempotency: idemParam ? (idemParam.required ? "required" : "optional") : null,
        auth,
        customerToken,
        acceptLanguage: headerNames.includes("accept-language"),
        pagination,
        itemType,
      });
    }
  }

  function itemTypeOf(responseType: string | null, p: Pagination): string | null {
    if (!responseType) return null;
    const t = types.get(responseType);
    const key = p.style === "page" ? "data" : p.items;
    const prop = t?.object?.properties.find((x) => x.name === key);
    if (prop?.type.kind === "array" && prop.type.items.kind === "ref") return prop.type.items.name;
    return null;
  }

  const webhookEvents = Object.keys(spec.webhooks ?? {});
  const resourceOrder = (spec.tags ?? []).map((t: Json) => t.name);
  const ordered = [...resources.values()].sort(
    (a, b) => indexOr(resourceOrder, a.tag) - indexOr(resourceOrder, b.tag),
  );

  return {
    baseUrl: spec.servers?.[0]?.url ?? "https://connect.reportei.com/api",
    resources: ordered,
    types: [...types.values()].sort((a, b) => a.name.localeCompare(b.name)),
    webhookEvents,
  };
}

function indexOr(list: string[], value: string): number {
  const i = list.indexOf(value);
  return i === -1 ? list.length : i;
}

/**
 * The API pages lists in two ways: page/per_page (Laravel meta, or Ads meta with links)
 * and an `after` cursor, returned either in `paging.after` or in `next_cursor`.
 */
function detectPagination(query: Param[], response: Json): Pagination | null {
  const names = new Set(query.map((p) => p.name));
  const props = response?.properties ?? {};
  if (names.has("page") && "data" in props && "meta" in props) return { style: "page" };
  if (names.has("after")) {
    const items = Object.keys(props).find((k) => props[k]?.type === "array");
    if (!items) return null;
    if (props.paging?.properties?.after) return { style: "cursor", param: "after", items, next: ["paging", "after"] };
    if ("next_cursor" in props) return { style: "cursor", param: "after", items, next: ["next_cursor"] };
  }
  return null;
}
