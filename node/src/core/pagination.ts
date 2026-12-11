import type { APIPromise } from "./api-promise.js";

export type Pagination =
  | { style: "page" }
  | { style: "cursor"; param: string; items: string; next: string[] };

/**
 * Walks every page of a list. Page lists stop when `links.next` is empty (Ads) or
 * `meta.current_page` reaches `meta.last_page`; cursor lists stop when the cursor is empty.
 */
export async function* paginate<T>(
  pagination: Pagination,
  fetchPage: (page: Record<string, unknown>) => APIPromise<any>,
  params?: object,
): AsyncGenerator<T, void, undefined> {
  const start = (params ?? {}) as Record<string, unknown>;
  if (pagination.style === "page") {
    let page = typeof start.page === "number" ? start.page : 1;
    for (;;) {
      const body = await fetchPage({ page });
      yield* (body?.data ?? []) as T[];
      if (!hasNextPage(body)) return;
      page++;
    }
  }

  let cursor = start[pagination.param] as string | undefined;
  for (;;) {
    const body = await fetchPage(cursor ? { [pagination.param]: cursor } : {});
    const items = (body?.[pagination.items] ?? []) as T[];
    yield* items;
    const next = pagination.next.reduce<any>((value, key) => value?.[key], body);
    if (!next || items.length === 0 || next === cursor) return;
    cursor = next;
  }
}

function hasNextPage(body: any): boolean {
  if ((body?.data ?? []).length === 0) return false;
  if (body?.links && "next" in body.links) return !!body.links.next;
  const meta = body?.meta;
  if (meta && typeof meta.current_page === "number" && typeof meta.last_page === "number") {
    return meta.current_page < meta.last_page;
  }
  return false;
}
