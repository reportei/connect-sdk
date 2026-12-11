"""Official Python client for the Reportei Connect API."""

from ._base_client import DEFAULT_BASE_URL
from ._client import AsyncConnect, Connect
from ._exceptions import (
    APIConnectionError,
    APIError,
    APITimeoutError,
    AuthenticationError,
    ConflictError,
    ConnectError,
    InternalServerError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ValidationError,
    WebhookVerificationError,
)
from ._files import FileContent
from ._generated.types import WEBHOOK_EVENT_TYPES, WebhookEvent
from ._response import APIResponse
from ._types import RequestOptions
from ._version import __version__
from ._webhooks import verify_webhook

__all__ = [
    "Connect",
    "AsyncConnect",
    "DEFAULT_BASE_URL",
    "RequestOptions",
    "APIResponse",
    "FileContent",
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
    "verify_webhook",
    "WebhookEvent",
    "WEBHOOK_EVENT_TYPES",
    "__version__",
]
