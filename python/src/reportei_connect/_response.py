from __future__ import annotations

from typing import Generic, TypeVar

import httpx

__all__ = ["APIResponse"]

T = TypeVar("T")


class APIResponse(Generic[T]):
    """The parsed body of a response, with its HTTP details."""

    data: T
    status_code: int
    headers: httpx.Headers

    def __init__(self, data: T, status_code: int, headers: httpx.Headers) -> None:
        self.data = data
        self.status_code = status_code
        self.headers = headers

    @property
    def idempotent_replay(self) -> bool:
        """True when Connect answered with the stored result of an earlier call with the same `Idempotency-Key`."""
        return bool(self.headers.get("idempotent-replay") == "true")

    def __repr__(self) -> str:
        return f"<APIResponse status_code={self.status_code}>"
