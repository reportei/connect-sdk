from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Tuple

import httpx

__all__ = [
    "ConnectError",
    "APIError",
    "AuthenticationError",
    "PermissionDeniedError",
    "NotFoundError",
    "ConflictError",
    "ValidationError",
    "RateLimitError",
    "InternalServerError",
    "APIConnectionError",
    "APITimeoutError",
    "WebhookVerificationError",
]


class ConnectError(Exception):
    """Base class of every error this SDK raises."""


class APIError(ConnectError):
    """The API answered with a status outside 2xx."""

    status_code: int
    """HTTP status of the response."""
    error_code: Optional[str]
    """Stable identifier of the refusal. Branch on it, never on the message."""
    errors: Optional[Dict[str, List[str]]]
    """Per-field messages of a validation error (`errors` in the body)."""
    body: object
    """The parsed body, or the raw text when it isn't JSON."""
    headers: httpx.Headers
    message: str

    def __init__(self, status_code: int, body: object, headers: httpx.Headers, message: Optional[str] = None) -> None:
        parsed_message, code, errors = _read_error(body)
        self.message = message or parsed_message or f"Request failed with status {status_code}"
        super().__init__(self.message)
        self.status_code = status_code
        self.error_code = code
        self.errors = errors
        self.body = body
        self.headers = headers

    @staticmethod
    def from_response(status_code: int, body: object, headers: httpx.Headers) -> APIError:
        cls: type[APIError] = _BY_STATUS.get(status_code, InternalServerError if status_code >= 500 else APIError)
        return cls(status_code, body, headers)


class AuthenticationError(APIError):
    """401: the API key is missing or invalid, or the operation needs `x-customer-token`."""


class PermissionDeniedError(APIError):
    """403. Connect also answers 403, not 404, for a resource that doesn't exist or belongs to
    another merchant, so `error_code` is what tells the cases apart."""


class NotFoundError(APIError):
    """404."""


class ConflictError(APIError):
    """409: a conflict with the current state, such as an `external_reference` already published."""


class ValidationError(APIError):
    """422: the request was refused by validation. `errors` holds the per-field messages, when given."""


class RateLimitError(APIError):
    """429: a request limit was reached."""

    retry_after: Optional[float]
    """Seconds to wait before trying again."""
    window: Optional[str]
    """The window that ran out, such as `minute`."""
    limit: Optional[int]
    """The limit of that window."""

    def __init__(self, status_code: int, body: object, headers: httpx.Headers, message: Optional[str] = None) -> None:
        super().__init__(status_code, body, headers, message)
        b: Mapping[str, Any] = body if isinstance(body, dict) else {}
        retry_after = b.get("retry_after")
        if _is_number(retry_after):
            self.retry_after = retry_after
        else:
            self.retry_after = _parse_float(headers.get("retry-after"))
        window = b.get("window")
        self.window = window if isinstance(window, str) else None
        limit = b.get("limit")
        self.limit = limit if isinstance(limit, int) and not isinstance(limit, bool) else None


class InternalServerError(APIError):
    """5xx."""


class APIConnectionError(ConnectError):
    """The request never got an answer: DNS, connection or TLS failure."""


class APITimeoutError(APIConnectionError):
    """The request took longer than the `timeout` option."""


class WebhookVerificationError(ConnectError):
    """The `Connect-Signature` header didn't match the payload, or its timestamp is out of tolerance."""


_BY_STATUS: Dict[int, type[APIError]] = {
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    422: ValidationError,
    429: RateLimitError,
}


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _parse_float(value: Optional[str]) -> Optional[float]:
    if value is None:
        return None
    try:
        number = float(value)
    except ValueError:
        return None
    return number if number == number and number not in (float("inf"), float("-inf")) else None


def _read_error(body: object) -> Tuple[Optional[str], Optional[str], Optional[Dict[str, List[str]]]]:
    if not isinstance(body, dict):
        return (body[:500] if isinstance(body, str) and body else None), None, None
    # The LLM routes answer in the OpenAI format: {"error": {"message", "code"}}.
    nested = body.get("error")
    nested = nested if isinstance(nested, dict) else {}
    message = body.get("message")
    if not isinstance(message, str):
        message = nested.get("message") if isinstance(nested.get("message"), str) else None
    code = body.get("error_code")
    if not isinstance(code, str):
        code = nested.get("code") if isinstance(nested.get("code"), str) else None
    errors = body.get("errors")
    return message, code, errors if isinstance(errors, dict) else None
