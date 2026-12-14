from __future__ import annotations

import asyncio
import email.utils
import json
import math
import os
import random
import re
import time
import uuid
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Tuple, TypeVar, Union
from urllib.parse import quote

import httpx
from typing_extensions import Self

from ._exceptions import APIConnectionError, APIError, APITimeoutError, ConnectError
from ._files import to_file
from ._response import APIResponse
from ._types import RequestOptions
from ._version import __version__

__all__ = ["DEFAULT_BASE_URL", "OperationSpec", "SyncAPIClient", "AsyncAPIClient"]

DEFAULT_BASE_URL = "https://connect.reportei.com/api"

RETRY_STATUSES = frozenset({429, 502, 503, 504})
MAX_RETRY_AFTER_SECONDS = 60.0


@dataclass(frozen=True)
class OperationSpec:
    """What the generated resources pass for each operation."""

    method: str
    path: str
    query: Tuple[str, ...]
    body: Optional[str]
    idempotency: Optional[str]
    auth: bool
    customer_token: bool


class _NotGiven:
    def __repr__(self) -> str:
        return "NOT_GIVEN"


NOT_GIVEN: Any = _NotGiven()


@dataclass
class _Prepared:
    method: str
    url: str
    params: List[Tuple[str, str]]
    headers: Dict[str, str]
    content: Optional[bytes]
    files: Optional[List[Tuple[str, Tuple[Optional[str], bytes]]]]
    timeout: float
    max_retries: int


class _BaseClient:
    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        customer_token: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        locale: Optional[str] = None,
        default_headers: Optional[Mapping[str, str]] = None,
    ) -> None:
        key = api_key if api_key is not None else os.environ.get("REPORTEI_CONNECT_API_KEY") or None
        if not key:
            raise ConnectError(
                "Missing API key: pass api_key= or set the REPORTEI_CONNECT_API_KEY environment variable."
            )
        self._api_key = key
        self.customer_token = customer_token
        self.base_url = (base_url or os.environ.get("REPORTEI_CONNECT_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.locale = locale
        self.default_headers: Dict[str, str] = dict(default_headers or {})

    def __repr__(self) -> str:
        return f"<{type(self).__name__} base_url={self.base_url!r}>"

    def _options(self, overrides: Mapping[str, Any]) -> Dict[str, Any]:
        """The constructor arguments of this client, with some replaced."""
        options: Dict[str, Any] = {
            "api_key": self._api_key,
            "customer_token": self.customer_token,
            "base_url": self.base_url,
            "timeout": self.timeout,
            "max_retries": self.max_retries,
            "locale": self.locale,
            "default_headers": self.default_headers,
        }
        options.update({k: v for k, v in overrides.items() if v is not NOT_GIVEN})
        return options

    def _prepare(
        self,
        spec: OperationSpec,
        path_params: Mapping[str, Union[str, int]],
        params: Mapping[str, Any],
        options: Optional[RequestOptions],
        content: Optional[bytes],
    ) -> _Prepared:
        opts: RequestOptions = options or {}
        customer_token = _pick(opts.get("customer_token"), self.customer_token)
        if spec.customer_token and not customer_token:
            raise ConnectError(
                f"{spec.method} {spec.path} needs the customer's token: use client.with_customer_token(token) "
                'or pass request_options={"customer_token": token}.'
            )

        query: List[Tuple[str, str]] = []
        body_fields: Dict[str, Any] = {}
        for key, value in params.items():
            if key in spec.query:
                _append_query(query, key, value)
            else:
                body_fields[key] = value

        headers: Dict[str, str] = {
            "Accept": "application/json",
            "User-Agent": f"reportei-connect-python/{__version__}",
            **self.default_headers,
        }
        if spec.auth:
            headers["Authorization"] = f"Bearer {self._api_key}"
        if spec.customer_token and customer_token:
            headers["x-customer-token"] = customer_token
        locale = _pick(opts.get("locale"), self.locale)
        if locale:
            headers["Accept-Language"] = locale
        idempotency_key = opts.get("idempotency_key") or (str(uuid.uuid4()) if spec.idempotency else None)
        if idempotency_key:
            headers["Idempotency-Key"] = idempotency_key
        headers.update(opts.get("extra_headers") or {})

        body: Optional[bytes] = None
        files: Optional[List[Tuple[str, Tuple[Optional[str], bytes]]]] = None
        if spec.body == "binary":
            if content is None:
                raise ConnectError(f"{spec.method} {spec.path} needs the file contents")
            headers["Content-Type"] = "application/octet-stream"
            body = bytes(content)
        elif spec.body == "multipart":
            files = []
            for key, value in body_fields.items():
                if value is None:
                    continue
                upload = to_file(value, key)
                if upload is not None:
                    files.append((key, upload))
                else:
                    files.append((key, (None, _js_string(value).encode())))
        elif spec.body == "json" and (body_fields or spec.method != "GET"):
            headers["Content-Type"] = "application/json"
            body = json.dumps(body_fields, ensure_ascii=False, separators=(",", ":")).encode()

        # A key on a route that ignores it would not stop the write from running twice.
        retriable = spec.method in ("GET", "DELETE") or (spec.idempotency is not None and bool(idempotency_key))
        max_retries = _pick(opts.get("max_retries"), self.max_retries) if retriable else 0
        return _Prepared(
            method=spec.method,
            url=self.base_url + _build_path(spec.path, path_params),
            params=query,
            headers=headers,
            content=body,
            files=files,
            timeout=_pick(opts.get("timeout"), self.timeout),
            max_retries=max_retries,
        )

    def _build_request(self, http: Union[httpx.Client, httpx.AsyncClient], p: _Prepared) -> httpx.Request:
        return http.build_request(
            p.method,
            p.url,
            params=tuple(p.params),
            headers=p.headers,
            content=p.content,
            files=p.files,
            timeout=p.timeout,
        )


class SyncAPIClient(_BaseClient):
    """The HTTP layer of `Connect`: request building, retries and error mapping."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        customer_token: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        locale: Optional[str] = None,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        super().__init__(
            api_key,
            customer_token=customer_token,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            locale=locale,
            default_headers=default_headers,
        )
        self._http = http_client or httpx.Client()

    def close(self) -> None:
        """Closes the HTTP connections. Copies made with `with_options` share them."""
        self._http.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _request(
        self,
        spec: OperationSpec,
        path_params: Mapping[str, Union[str, int]],
        params: Mapping[str, Any],
        options: Optional[RequestOptions],
        content: Optional[bytes] = None,
    ) -> APIResponse[Any]:
        """Sends one operation. Called by the generated resources."""
        p = self._prepare(spec, path_params, params, options, content)
        attempt = 0
        while True:
            try:
                response = self._http.send(self._build_request(self._http, p), follow_redirects=False)
            except httpx.TransportError as error:
                if attempt < p.max_retries:
                    _sleep(_backoff(attempt))
                    attempt += 1
                    continue
                raise _connection_error(error, p) from error

            if response.is_success:
                return _parse_success(response)

            wait = _retry_delay(response, attempt)
            if attempt < p.max_retries and response.status_code in RETRY_STATUSES and wait is not None:
                response.close()
                _sleep(wait)
                attempt += 1
                continue
            raise APIError.from_response(response.status_code, _parse_body(response.text), response.headers)


class AsyncAPIClient(_BaseClient):
    """The HTTP layer of `AsyncConnect`."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        customer_token: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        locale: Optional[str] = None,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        super().__init__(
            api_key,
            customer_token=customer_token,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            locale=locale,
            default_headers=default_headers,
        )
        self._http = http_client or httpx.AsyncClient()

    async def close(self) -> None:
        """Closes the HTTP connections. Copies made with `with_options` share them."""
        await self._http.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()

    async def _request(
        self,
        spec: OperationSpec,
        path_params: Mapping[str, Union[str, int]],
        params: Mapping[str, Any],
        options: Optional[RequestOptions],
        content: Optional[bytes] = None,
    ) -> APIResponse[Any]:
        """Sends one operation. Called by the generated resources."""
        p = self._prepare(spec, path_params, params, options, content)
        attempt = 0
        while True:
            try:
                response = await self._http.send(self._build_request(self._http, p), follow_redirects=False)
            except httpx.TransportError as error:
                if attempt < p.max_retries:
                    await _async_sleep(_backoff(attempt))
                    attempt += 1
                    continue
                raise _connection_error(error, p) from error

            if response.is_success:
                return _parse_success(response)

            wait = _retry_delay(response, attempt)
            if attempt < p.max_retries and response.status_code in RETRY_STATUSES and wait is not None:
                await response.aclose()
                await _async_sleep(wait)
                attempt += 1
                continue
            raise APIError.from_response(response.status_code, _parse_body(response.text), response.headers)


_T = TypeVar("_T")


def _pick(value: Optional[_T], default: _T) -> _T:
    return default if value is None else value


def _sleep(seconds: float) -> None:
    time.sleep(seconds)


async def _async_sleep(seconds: float) -> None:
    await asyncio.sleep(seconds)


def _build_path(template: str, values: Mapping[str, Union[str, int]]) -> str:
    def replace(match: "re.Match[str]") -> str:
        value = values.get(match.group(1))
        if value is None or value == "":
            raise ConnectError(f"Missing path parameter {match.group(1)}")
        return quote(str(value), safe="")

    return re.sub(r"\{([^}]+)\}", replace, template)


def _js_string(value: object) -> str:
    """A form or query value, encoded the same way by every SDK.

    Booleans go as "1"/"0": Laravel's boolean rule refuses "true"/"false" outside JSON.
    """
    if isinstance(value, bool):
        return "1" if value else "0"
    if value is None:
        return "null"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return str(value)


def _append_query(query: List[Tuple[str, str]], key: str, value: object) -> None:
    if isinstance(value, (list, tuple)):
        query.extend((f"{key}[]", _js_string(item)) for item in value)
    elif isinstance(value, bool):
        query.append((key, "1" if value else "0"))
    elif value is not None:
        query.append((key, _js_string(value)))


def _parse_body(text: str) -> object:
    try:
        return json.loads(text)
    except ValueError:
        return text


def _parse_success(response: httpx.Response) -> APIResponse[Any]:
    text = "" if response.status_code == 204 else response.text
    data = _parse_body(text) if text else None
    return APIResponse(data, response.status_code, response.headers)


def _connection_error(error: httpx.TransportError, p: _Prepared) -> APIConnectionError:
    if isinstance(error, httpx.TimeoutException):
        return APITimeoutError(f"Request timed out after {p.timeout} seconds")
    origin = httpx.URL(p.url)
    return APIConnectionError(f"Could not reach {origin.scheme}://{origin.netloc.decode()}: {error}")


def _retry_delay(response: httpx.Response, attempt: int) -> Optional[float]:
    """Seconds to wait before retrying, or None when `Retry-After` asks for more than a minute."""
    header = response.headers.get("retry-after")
    if header is not None:
        try:
            seconds = float(header)
        except ValueError:
            seconds = math.nan
        if math.isfinite(seconds):
            return None if seconds > MAX_RETRY_AFTER_SECONDS else max(0.0, seconds)
        try:
            date = email.utils.parsedate_to_datetime(header)
        except (TypeError, ValueError):
            date = None
        if date is not None:
            delta = date.timestamp() - time.time()
            return None if delta > MAX_RETRY_AFTER_SECONDS else max(0.0, delta)
    return _backoff(attempt)


def _backoff(attempt: int) -> float:
    base = min(0.5 * float(2**attempt), 8.0)
    return base * (0.75 + random.random() * 0.25)
