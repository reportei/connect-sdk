from __future__ import annotations

from typing import Any, Mapping, Optional

import httpx

from ._base_client import NOT_GIVEN
from ._generated.resources import AsyncConnectResources, ConnectResources

__all__ = ["Connect", "AsyncConnect"]


class Connect(ConnectResources):
    """Client of the Reportei Connect API.

    ```python
    client = Connect()  # reads REPORTEI_CONNECT_API_KEY
    page = client.customers.list_customers(per_page=50)
    ```

    Arguments: `api_key` (defaults to `REPORTEI_CONNECT_API_KEY`), `customer_token` (sent as
    `x-customer-token` on the operations scoped to one customer), `base_url` (defaults to
    `REPORTEI_CONNECT_BASE_URL`, then `https://connect.reportei.com/api`), `timeout` (seconds per
    attempt), `max_retries`, `locale` (`Accept-Language`), `default_headers` and `http_client`.
    """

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
            http_client=http_client,
        )

    def with_customer_token(self, customer_token: str) -> Connect:
        """A copy of this client that sends `x-customer-token` on the operations scoped to one customer."""
        return self.with_options(customer_token=customer_token)

    def with_options(
        self,
        *,
        api_key: str = NOT_GIVEN,
        customer_token: Optional[str] = NOT_GIVEN,
        base_url: str = NOT_GIVEN,
        timeout: float = NOT_GIVEN,
        max_retries: int = NOT_GIVEN,
        locale: Optional[str] = NOT_GIVEN,
        default_headers: Mapping[str, str] = NOT_GIVEN,
        http_client: httpx.Client = NOT_GIVEN,
    ) -> Connect:
        """A copy of this client with some options replaced. It shares the HTTP connections unless given `http_client`."""
        options: dict[str, Any] = self._options(
            {
                "api_key": api_key,
                "customer_token": customer_token,
                "base_url": base_url,
                "timeout": timeout,
                "max_retries": max_retries,
                "locale": locale,
                "default_headers": default_headers,
                "http_client": http_client,
            }
        )
        options.setdefault("http_client", self._http)
        return Connect(**options)


class AsyncConnect(AsyncConnectResources):
    """Async client of the Reportei Connect API, with the same arguments as `Connect`.

    ```python
    async with AsyncConnect() as client:
        page = await client.customers.list_customers(per_page=50)
    ```
    """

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
            http_client=http_client,
        )

    def with_customer_token(self, customer_token: str) -> AsyncConnect:
        """A copy of this client that sends `x-customer-token` on the operations scoped to one customer."""
        return self.with_options(customer_token=customer_token)

    def with_options(
        self,
        *,
        api_key: str = NOT_GIVEN,
        customer_token: Optional[str] = NOT_GIVEN,
        base_url: str = NOT_GIVEN,
        timeout: float = NOT_GIVEN,
        max_retries: int = NOT_GIVEN,
        locale: Optional[str] = NOT_GIVEN,
        default_headers: Mapping[str, str] = NOT_GIVEN,
        http_client: httpx.AsyncClient = NOT_GIVEN,
    ) -> AsyncConnect:
        """A copy of this client with some options replaced. It shares the HTTP connections unless given `http_client`."""
        options: dict[str, Any] = self._options(
            {
                "api_key": api_key,
                "customer_token": customer_token,
                "base_url": base_url,
                "timeout": timeout,
                "max_retries": max_retries,
                "locale": locale,
                "default_headers": default_headers,
                "http_client": http_client,
            }
        )
        options.setdefault("http_client", self._http)
        return AsyncConnect(**options)
