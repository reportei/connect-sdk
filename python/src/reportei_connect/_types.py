from __future__ import annotations

from typing import Mapping

from typing_extensions import TypedDict

__all__ = ["RequestOptions"]


class RequestOptions(TypedDict, total=False):
    """Options of one call, passed as `request_options=`."""

    idempotency_key: str
    """Sent as `Idempotency-Key`. Operations that accept one get a random key when you don't
    pass it, reused on every retry of the same call. Pass your own to make a call safe to
    repeat across processes, such as after a crash."""
    customer_token: str
    """The customer's `x-customer-token` for this call, instead of the client's."""
    locale: str
    """`Accept-Language` for this call, such as `pt-BR`."""
    timeout: float
    """Seconds before giving up on each attempt."""
    max_retries: int
    """Retries on a network failure, 429, 502, 503 or 504."""
    extra_headers: Mapping[str, str]
    """Extra headers for this call."""
