import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import {
  APIConnectionError,
  APIError,
  APITimeoutError,
  AuthenticationError,
  Connect,
  ConnectError,
  ConflictError,
  InternalServerError,
  PermissionDeniedError,
  RateLimitError,
  ValidationError,
  WebhookVerificationError,
  fileFromPath,
  verifyWebhook,
} from "../src/index.js";

const fixtures = JSON.parse(readFileSync(new URL("../../fixtures/responses.json", import.meta.url), "utf8"));
const signatures = JSON.parse(readFileSync(new URL("../../fixtures/webhook-signatures.json", import.meta.url), "utf8"));

interface Sent {
  method: string;
  url: URL;
  headers: Headers;
  body: unknown;
  redirect?: RequestRedirect;
}

type Reply = { status?: number; body?: unknown; headers?: Record<string, string> } | Error;

function fakeFetch(replies: Reply[]) {
  const sent: Sent[] = [];
  const fetch = async (input: URL | RequestInfo, init?: RequestInit): Promise<Response> => {
    const headers = new Headers(init?.headers);
    const body = init?.body;
    sent.push({
      method: init?.method ?? "GET",
      url: new URL(String(input)),
      headers,
      body: typeof body === "string" ? JSON.parse(body) : body,
      redirect: init?.redirect,
    });
    const reply = replies.shift() ?? { status: 200, body: {} };
    if (reply instanceof Error) throw reply;
    const status = reply.status ?? 200;
    return new Response(status === 204 ? null : JSON.stringify(reply.body ?? {}), {
      status,
      headers: { "Content-Type": "application/json", ...reply.headers },
    });
  };
  return { fetch: fetch as typeof globalThis.fetch, sent };
}

function client(replies: Reply[], options: ConstructorParameters<typeof Connect>[0] = {}) {
  const fake = fakeFetch(replies);
  return { client: new Connect({ apiKey: "sk_test", fetch: fake.fetch, maxRetries: 2, ...options }), sent: fake.sent };
}

describe("authentication", () => {
  it("sends the API key as a Bearer token", async () => {
    const { client: c, sent } = client([{ body: { data: [], meta: {} } }]);
    await c.customers.listCustomers();
    expect(sent[0].headers.get("authorization")).toBe("Bearer sk_test");
    expect(sent[0].headers.get("user-agent")).toMatch(/^reportei-connect-node\//);
    expect(sent[0].url.href).toBe("https://connect.reportei.com/api/customers");
  });

  it("reads the key from REPORTEI_CONNECT_API_KEY", () => {
    process.env.REPORTEI_CONNECT_API_KEY = "sk_env";
    try {
      expect(() => new Connect()).not.toThrow();
    } finally {
      delete process.env.REPORTEI_CONNECT_API_KEY;
    }
    expect(() => new Connect()).toThrow(ConnectError);
  });

  it("sends x-customer-token only on customer operations", async () => {
    const { client: c, sent } = client([{ body: {} }, { body: { data: [], meta: {} } }]);
    const scoped = c.withCustomerToken("ct_123");
    await scoped.customers.getCustomerSettings();
    await scoped.customers.listCustomers();
    expect(sent[0].headers.get("x-customer-token")).toBe("ct_123");
    expect(sent[1].headers.has("x-customer-token")).toBe(false);
  });

  it("refuses a customer operation without a customer token, before calling the API", async () => {
    const { client: c, sent } = client([]);
    await expect(c.customers.getCustomerSettings()).rejects.toThrow(/withCustomerToken/);
    expect(sent).toHaveLength(0);
  });

  it("takes the customer token per call", async () => {
    const { client: c, sent } = client([{ body: {} }]);
    await c.customers.getCustomerSettings({ customerToken: "ct_call" });
    expect(sent[0].headers.get("x-customer-token")).toBe("ct_call");
  });
});

describe("requests", () => {
  it("puts path parameters in the path, query parameters in the query and the rest in the body", async () => {
    const { client: c, sent } = client([{ body: { data: [] } }, { status: 201, body: {} }]);
    await c.customers.listCustomers({ page: 2, per_page: 50, descending: true, name: "Ana" });
    await c.customers.updateCustomer("c-1", { name: "Novo nome" });

    expect(sent[0].url.searchParams.get("page")).toBe("2");
    expect(sent[0].url.searchParams.get("descending")).toBe("1");
    expect(sent[0].url.searchParams.get("name")).toBe("Ana");
    expect(sent[0].body).toBeUndefined();

    expect(sent[1].method).toBe("PUT");
    expect(sent[1].url.pathname).toBe("/api/customers/c-1");
    expect(sent[1].body).toEqual({ name: "Novo nome" });
    expect(sent[1].headers.get("content-type")).toBe("application/json");
  });

  it("sends Accept-Language from the client or the call", async () => {
    const { client: c, sent } = client([{ body: { data: [] } }, { body: { data: [] } }], { locale: "pt-BR" });
    await c.toolkits.listToolkits();
    await c.toolkits.listToolkits(undefined, { locale: "es" });
    expect(sent[0].headers.get("accept-language")).toBe("pt-BR");
    expect(sent[1].headers.get("accept-language")).toBe("es");
  });

  it("uploads a file as multipart", async () => {
    const { client: c, sent } = client([{ status: 201, body: {} }]);
    await c.withCustomerToken("ct").media.createMedia({ file: new Uint8Array([1, 2, 3]) });
    expect(sent[0].body).toBeInstanceOf(FormData);
    expect(sent[0].headers.get("idempotency-key")).toMatch(/^[0-9a-f-]{36}$/);
  });

  it("sends the file name fileFromPath reads", async () => {
    const path = join(mkdtempSync(join(tmpdir(), "connect-")), "photo.jpg");
    writeFileSync(path, new Uint8Array([1, 2, 3]));
    const { client: c, sent } = client([{ status: 201, body: {} }]);
    await c.withCustomerToken("ct").media.createMedia({ file: await fileFromPath(path) });
    expect(((sent[0].body as FormData).get("file") as File).name).toBe("photo.jpg");
  });

  it("sends an upload part as raw bytes", async () => {
    const { client: c, sent } = client([{ status: 204 }]);
    const result = await c.withCustomerToken("ct").media.putMediaUploadPart("u-1", 1, new Uint8Array([9, 9]));
    expect(result).toBeUndefined();
    expect(sent[0].url.pathname).toBe("/api/media/uploads/u-1/parts/1");
    expect(sent[0].headers.get("content-type")).toBe("application/octet-stream");
  });
});

describe("idempotency and retries", () => {
  it("generates one Idempotency-Key and reuses it on every retry", async () => {
    const { client: c, sent } = client([{ status: 503, body: {} }, { status: 503, body: {} }, { status: 202, body: { post: {} } }]);
    await c.withCustomerToken("ct").posts.createPost({ external_reference: "r-1" } as any, { maxRetries: 2 });
    expect(sent).toHaveLength(3);
    const keys = sent.map((s) => s.headers.get("idempotency-key"));
    expect(keys[0]).toBeTruthy();
    expect(new Set(keys).size).toBe(1);
  });

  it("uses the key you pass", async () => {
    const { client: c, sent } = client([{ status: 202, body: {} }]);
    await c.withCustomerToken("ct").posts.createPost({} as any, { idempotencyKey: "my-key" });
    expect(sent[0].headers.get("idempotency-key")).toBe("my-key");
  });

  it("reports an idempotent replay", async () => {
    const { client: c } = client([{ status: 200, body: { post: {} }, headers: { "Idempotent-Replay": "true" } }]);
    const { response } = await c.withCustomerToken("ct").posts.createPost({} as any).withResponse();
    expect(response.idempotentReplay).toBe(true);
    expect(response.status).toBe(200);
  });

  it("does not retry a write without an idempotency key", async () => {
    const { client: c, sent } = client([{ status: 503, body: {} }, { status: 201, body: {} }]);
    await expect(c.customers.createCustomer({ name: "A" } as any)).rejects.toBeInstanceOf(InternalServerError);
    expect(sent).toHaveLength(1);
  });

  it("does not retry a write on a route that ignores the key you pass", async () => {
    const { client: c, sent } = client([{ status: 503, body: {} }, { status: 201, body: {} }]);
    await expect(c.customers.createCustomer({ name: "A" } as any, { idempotencyKey: "k-1" })).rejects.toBeInstanceOf(InternalServerError);
    expect(sent).toHaveLength(1);
  });

  it("sends nothing when the signal is already cancelled", async () => {
    const { client: c, sent } = client([{ body: { data: [] } }]);
    const controller = new AbortController();
    controller.abort(new Error("cancelled"));
    await expect(c.customers.listCustomers({}, { signal: controller.signal })).rejects.toThrow("cancelled");
    expect(sent).toHaveLength(0);
  });

  it("stops when the caller cancels while waiting to retry", async () => {
    const { client: c, sent } = client([{ status: 503, body: {}, headers: { "Retry-After": "5" } }, { status: 202, body: {} }]);
    const controller = new AbortController();
    setTimeout(() => controller.abort(new Error("cancelled")), 20);
    await expect(c.withCustomerToken("ct").posts.createPost({} as any, { signal: controller.signal })).rejects.toThrow("cancelled");
    expect(sent).toHaveLength(1);
  });

  it("times out while the body is still arriving", async () => {
    const fetch = (async (_input: URL | RequestInfo, init?: RequestInit) => {
      const stream = new ReadableStream({
        start(controller) {
          controller.enqueue(new TextEncoder().encode('{"data": ['));
          init?.signal?.addEventListener("abort", () => controller.error(init.signal!.reason));
        },
      });
      return new Response(stream, { status: 200 });
    }) as typeof globalThis.fetch;
    const c = new Connect({ apiKey: "sk_test", fetch, maxRetries: 0, timeout: 30 });
    await expect(c.customers.listCustomers()).rejects.toBeInstanceOf(APITimeoutError);
  });

  it("retries a GET after a network failure", async () => {
    const { client: c, sent } = client([new TypeError("fetch failed"), { body: { data: [] } }]);
    await c.customers.listCustomers();
    expect(sent).toHaveLength(2);
  });

  it("gives up after maxRetries", async () => {
    const { client: c, sent } = client([new TypeError("down"), new TypeError("down"), new TypeError("down")]);
    await expect(c.customers.listCustomers()).rejects.toBeInstanceOf(APIConnectionError);
    expect(sent).toHaveLength(3);
  });

  it("does not wait when Retry-After asks for more than a minute", async () => {
    const { client: c, sent } = client([{ status: 429, body: fixtures.errors.rate_limited.body, headers: { "Retry-After": "120" } }]);
    await expect(c.customers.listCustomers()).rejects.toBeInstanceOf(RateLimitError);
    expect(sent).toHaveLength(1);
  });

  it("honours a short Retry-After", async () => {
    const { client: c, sent } = client([{ status: 429, body: {}, headers: { "Retry-After": "0" } }, { body: { data: [] } }]);
    await c.customers.listCustomers();
    expect(sent).toHaveLength(2);
  });
});

describe("redirects", () => {
  it("does not follow a redirect, so the customer token never reaches another host", async () => {
    const { client: c, sent } = client([{ status: 302, headers: { Location: "https://elsewhere.example/steal" } }], {
      customerToken: "ct_secret",
    });
    const error = await c.customers.listCustomers().catch((e: unknown) => e);
    expect(error).toBeInstanceOf(APIError);
    expect((error as APIError).status).toBe(302);
    expect(sent).toHaveLength(1);
    expect(sent[0].redirect).toBe("manual");
  });
});

describe("errors", () => {
  const classes: Record<string, unknown> = {
    AuthenticationError,
    PermissionDeniedError,
    ConflictError,
    ValidationError,
    RateLimitError,
    InternalServerError,
  };

  for (const [name, error] of Object.entries<any>(fixtures.errors)) {
    it(`maps ${error.status} to ${error.class}`, async () => {
      const { client: c } = client([{ status: error.status, body: error.body, headers: { ...error.headers, "Retry-After": "120" } }]);
      const caught: any = await c.customers.listCustomers().then(
        () => null,
        (e: unknown) => e,
      );
      expect(caught).toBeInstanceOf(classes[error.class] as any);
      expect(caught.status).toBe(error.status);
      expect(caught.errorCode).toBe(error.body.error_code);
      expect(caught.message).toBe(error.body.message);
      if (name === "validation") expect(caught.errors).toEqual(error.body.errors);
      if (name === "rate_limited") {
        expect(caught.retryAfter).toBe(42);
        expect(caught.window).toBe("minute");
        expect(caught.limit).toBe(60);
      }
    });
  }
});

describe("pagination", () => {
  const cases: Record<string, (c: Connect) => AsyncIterable<any>> = {
    page: (c) => c.customers.listCustomersAll({ per_page: 2 }),
    ads_page: (c) => c.withCustomerToken("ct").ads.listAdsCampaignsAll({ customer_integration: "ci-1" } as any),
    cursor_paging: (c) => c.withCustomerToken("ct").ads.listAdsCreativeLibraryAll({ customer_integration: "ci-1" } as any),
    cursor_next: (c) => c.withCustomerToken("ct").posts.listInstagramAudiosAll({ customer_integration: "ci-1" } as any),
  };

  for (const [style, list] of Object.entries(cases)) {
    it(`walks every page of a ${style} list`, async () => {
      const fixture = fixtures.pagination[style];
      const { client: c, sent } = client(fixture.pages.map((body: unknown) => ({ body })));
      const ids: string[] = [];
      for await (const item of list(c)) ids.push(item.uuid ?? item.id);
      expect(ids).toEqual(fixture.items);
      expect(sent).toHaveLength(fixture.pages.length);
      fixture.requests.forEach((expected: string, i: number) => {
        const [key, value] = expected.split("=");
        if (!key) expect(sent[i].url.searchParams.has("after")).toBe(false);
        else expect(sent[i].url.searchParams.get(key)).toBe(value);
      });
    });
  }
});

describe("webhooks", () => {
  for (const testCase of signatures.cases) {
    it(testCase.name, () => {
      const verify = () => verifyWebhook(testCase.payload, testCase.header, testCase.secret, { now: testCase.now });
      if (testCase.valid) expect(verify().id).toMatch(/^evt_/);
      else expect(verify).toThrow(WebhookVerificationError);
    });
  }

  it("is also available on client.webhooks", () => {
    const valid = signatures.cases[0];
    const c = new Connect({ apiKey: "sk_test" });
    expect(c.webhooks.verify(valid.payload, valid.header, valid.secret, { now: valid.now }).type).toBe("post.published");
  });

  it("verifies the raw bytes", () => {
    const valid = signatures.cases[0];
    const bytes = new TextEncoder().encode(valid.payload);
    expect(verifyWebhook(bytes, valid.header, valid.secret, { now: valid.now }).object).toBe("event");
  });
});
