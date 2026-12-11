import asyncio
from typing import Any, Awaitable, Callable, Dict, List, TypeVar

import httpx
import pytest

from reportei_connect import AsyncConnect, ConnectError, InternalServerError, ValidationError, WebhookVerificationError

Api = Callable[[List[Any]], List[httpx.Request]]
T = TypeVar("T")


def run(make: Callable[[AsyncConnect], Awaitable[T]], **options: Any) -> T:
    async def main() -> T:
        async with AsyncConnect(**{"api_key": "sk_test", "max_retries": 2, **options}) as client:
            return await make(client)

    return asyncio.run(main())


def test_sends_the_api_key_and_the_customer_token(api: Api) -> None:
    sent = api([{"body": {}}])
    run(lambda c: c.with_customer_token("ct_123").customers.get_customer_settings())
    assert sent[0].headers["authorization"] == "Bearer sk_test"
    assert sent[0].headers["x-customer-token"] == "ct_123"


def test_refuses_a_customer_operation_without_a_token(api: Api) -> None:
    sent = api([])
    with pytest.raises(ConnectError, match="with_customer_token"):
        run(lambda c: c.customers.get_customer_settings())
    assert sent == []


def test_reuses_the_idempotency_key_on_every_retry(api: Api, no_backoff: List[float]) -> None:
    sent = api([{"status": 503, "body": {}}, {"status": 202, "body": {"post": {}}}])
    result = run(lambda c: c.with_customer_token("ct").posts.create_post(external_reference="r-1", format="feed"))
    assert result == {"post": {}}
    assert len(sent) == 2
    assert len({request.headers["idempotency-key"] for request in sent}) == 1
    assert len(no_backoff) == 1


def test_does_not_retry_a_write_without_an_idempotency_key(api: Api) -> None:
    sent = api([{"status": 503, "body": {}}])
    with pytest.raises(InternalServerError):
        run(lambda c: c.customers.create_customer(name="A"))
    assert len(sent) == 1


def test_maps_a_validation_error(api: Api, fixtures: Dict[str, Any]) -> None:
    error = fixtures["errors"]["validation"]
    api([{"status": 422, "body": error["body"]}])
    with pytest.raises(ValidationError) as caught:
        run(lambda c: c.customers.create_customer(name=""))
    assert caught.value.error_code == "validation_error"
    assert caught.value.errors == error["body"]["errors"]


def test_returns_the_response_details(api: Api) -> None:
    api([{"status": 200, "body": {"post": {}}, "headers": {"Idempotent-Replay": "true"}}])
    response = run(lambda c: c.with_customer_token("ct").posts.with_response.create_post(external_reference="r", format="feed"))
    assert response.idempotent_replay is True
    assert response.status_code == 200


@pytest.mark.parametrize("style", ["page", "cursor_next"])
def test_walks_every_page(style: str, api: Api, fixtures: Dict[str, Any]) -> None:
    fixture = fixtures["pagination"][style]
    sent = api([{"body": page} for page in fixture["pages"]])

    async def collect(c: AsyncConnect) -> List[Any]:
        if style == "page":
            return [item["uuid"] async for item in c.customers.list_customers_all(per_page=2)]
        scoped = c.with_customer_token("ct")
        return [item["id"] async for item in scoped.posts.list_instagram_audios_all(customer_integration="ci-1")]

    assert run(collect) == fixture["items"]
    assert len(sent) == len(fixture["pages"])


def test_verifies_webhooks(signatures: Dict[str, Any]) -> None:
    valid, tampered = signatures["cases"][0], signatures["cases"][3]
    client = AsyncConnect(api_key="sk_test")
    assert client.webhooks.verify(valid["payload"], valid["header"], valid["secret"], now=valid["now"])["type"] == "post.published"
    with pytest.raises(WebhookVerificationError):
        client.webhooks.verify(tampered["payload"], tampered["header"], tampered["secret"], now=tampered["now"])
