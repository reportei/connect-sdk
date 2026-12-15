from __future__ import annotations

from dataclasses import dataclass
from typing import Any, AsyncIterator, Awaitable, Callable, Dict, Iterator, List, Mapping, Optional, Tuple

__all__ = ["Pagination", "paginate", "apaginate"]


@dataclass(frozen=True)
class Pagination:
    """How a list operation pages: `page` (page/per_page) or `cursor` (an `after` cursor)."""

    style: str
    param: str = "after"
    items: str = "data"
    next: Tuple[str, ...] = ()


def paginate(
    pagination: Pagination,
    fetch: Callable[[Dict[str, Any]], Any],
    params: Mapping[str, Any],
) -> Iterator[Any]:
    """Walks every page of a list.

    Page lists stop when `links.next` is empty (Ads) or `meta.current_page` reaches
    `meta.last_page`; cursor lists stop when the cursor is empty.
    """
    if pagination.style == "page":
        page = _start_page(params)
        while True:
            body = fetch({"page": page})
            yield from _list(body, "data")
            if not _has_next_page(body):
                return
            page += 1

    cursor = params.get(pagination.param)
    while True:
        body = fetch({pagination.param: cursor} if cursor else {})
        items = _list(body, pagination.items)
        yield from items
        next_cursor = _dig(body, pagination.next)
        if not next_cursor or not items or next_cursor == cursor:
            return
        cursor = next_cursor


async def apaginate(
    pagination: Pagination,
    fetch: Callable[[Dict[str, Any]], Awaitable[Any]],
    params: Mapping[str, Any],
) -> AsyncIterator[Any]:
    """The async version of `paginate`."""
    if pagination.style == "page":
        page = _start_page(params)
        while True:
            body = await fetch({"page": page})
            for item in _list(body, "data"):
                yield item
            if not _has_next_page(body):
                return
            page += 1

    cursor = params.get(pagination.param)
    while True:
        body = await fetch({pagination.param: cursor} if cursor else {})
        items = _list(body, pagination.items)
        for item in items:
            yield item
        next_cursor = _dig(body, pagination.next)
        if not next_cursor or not items or next_cursor == cursor:
            return
        cursor = next_cursor


def _start_page(params: Mapping[str, Any]) -> int:
    page = params.get("page")
    return page if isinstance(page, int) and not isinstance(page, bool) else 1


def _list(body: Any, key: str) -> List[Any]:
    items = body.get(key) if isinstance(body, dict) else None
    return items if isinstance(items, list) else []


def _dig(body: Any, keys: Tuple[str, ...]) -> Optional[Any]:
    value = body
    for key in keys:
        value = value.get(key) if isinstance(value, dict) else None
    return value


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _has_next_page(body: Any) -> bool:
    if not _list(body, "data"):
        return False
    links = body.get("links")
    if isinstance(links, dict) and "next" in links:
        return bool(links["next"])
    meta = body.get("meta")
    if isinstance(meta, dict) and _is_number(meta.get("current_page")) and _is_number(meta.get("last_page")):
        return bool(meta["current_page"] < meta["last_page"])
    return False
