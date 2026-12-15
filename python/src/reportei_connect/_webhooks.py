from __future__ import annotations

import hashlib
import hmac
import json
import math
import time
from typing import List, Optional, Union, cast

from ._exceptions import WebhookVerificationError
from ._generated.types import WebhookEvent
from ._resource import AsyncAPIResource, SyncAPIResource

__all__ = ["verify_webhook", "WebhookHelpers", "AsyncWebhookHelpers"]

DEFAULT_TOLERANCE = 300


def verify_webhook(
    payload: Union[bytes, str],
    signature_header: Optional[str],
    secret: str,
    *,
    tolerance: int = DEFAULT_TOLERANCE,
    now: Optional[int] = None,
) -> WebhookEvent:
    """Checks the `Connect-Signature` header of a delivery and returns the parsed event.

    `payload` must be the raw body as received: parsing and re-serializing the JSON changes
    the bytes and the signature no longer matches. Raises `WebhookVerificationError` when no
    `v1` matches the secret or `t` is more than `tolerance` seconds away from `now`.
    """
    raw = payload.encode() if isinstance(payload, str) else bytes(payload)
    if not signature_header:
        raise WebhookVerificationError("Missing Connect-Signature header")
    if not secret:
        raise WebhookVerificationError("Missing webhook secret")

    timestamp: Optional[int] = None
    signatures: List[str] = []
    for part in signature_header.split(","):
        pieces = part.strip().split("=")
        key, value = pieces[0], pieces[1] if len(pieces) > 1 else None
        if key == "t":
            timestamp = _integer(value)
        if key == "v1" and value:
            signatures.append(value)
    if timestamp is None:
        raise WebhookVerificationError("Connect-Signature has no valid timestamp")
    if not signatures:
        raise WebhookVerificationError("Connect-Signature has no v1 signature")

    current = int(time.time()) if now is None else now
    if abs(current - timestamp) > tolerance:
        raise WebhookVerificationError("Connect-Signature timestamp is outside the tolerance")

    expected = hmac.new(secret.encode(), f"{timestamp}.".encode() + raw, hashlib.sha256).hexdigest().encode()
    if not any(hmac.compare_digest(signature.encode(), expected) for signature in signatures):
        raise WebhookVerificationError("No signature in Connect-Signature matches the payload")

    try:
        return cast(WebhookEvent, json.loads(raw))
    except ValueError as error:
        raise WebhookVerificationError("The payload is not valid JSON") from error


def _integer(value: Optional[str]) -> Optional[int]:
    if value is None:
        return None
    try:
        number = float(value)
    except ValueError:
        return None
    return int(number) if math.isfinite(number) and number.is_integer() else None


class WebhookHelpers(SyncAPIResource):
    """Mixed into `client.webhooks`, beside the endpoint operations."""

    def verify(
        self,
        payload: Union[bytes, str],
        signature_header: Optional[str],
        secret: str,
        *,
        tolerance: int = DEFAULT_TOLERANCE,
        now: Optional[int] = None,
    ) -> WebhookEvent:
        """See `reportei_connect.verify_webhook`."""
        return verify_webhook(payload, signature_header, secret, tolerance=tolerance, now=now)


class AsyncWebhookHelpers(AsyncAPIResource):
    """Mixed into `client.webhooks` of `AsyncConnect`. Verifying needs no I/O, so it isn't async."""

    def verify(
        self,
        payload: Union[bytes, str],
        signature_header: Optional[str],
        secret: str,
        *,
        tolerance: int = DEFAULT_TOLERANCE,
        now: Optional[int] = None,
    ) -> WebhookEvent:
        """See `reportei_connect.verify_webhook`."""
        return verify_webhook(payload, signature_header, secret, tolerance=tolerance, now=now)
