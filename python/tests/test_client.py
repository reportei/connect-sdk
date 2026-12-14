import json
import re
from typing import Any, Callable, Dict, Iterable, List, Tuple

import httpx
import pytest

from reportei_connect import (
    APIConnectionError,
    APIError,
    AuthenticationError,
    ConflictError,
    Connect,
    ConnectError,
    InternalServerError,
    PermissionDeniedError,
    RateLimitError,
    ValidationError,
    WebhookVerificationError,
    verify_webhook,
)
from reportei_connect import _base_client

Api = Callable[[List[Any]], List[httpx.Request]]


def make_client(**options: Any) -> Connect:
    return Connect(**{"api_key": "sk_test", "max_retries": 2, **options})


def json_body(request: httpx.Request) -> Any:
    content = request.read()
    return json.loads(content) if content else None


class TestAuthentication:
    def test_sends_the_api_key_as_a_bearer_token(self, api: Api) -> None:
        sent = api([{"body": {"data": [], "meta": {}}}])
        make_client().customers.list_customers()
        assert sent[0].headers["authorization"] == "Bearer sk_test"
        assert sent[0].headers["user-agent"].startswith("reportei-connect-python/")
        assert str(sent[0].url) == "https://connect.reportei.com/api/customers"

    def test_reads_the_key_from_the_environment(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("REPORTEI_CONNECT_API_KEY", "sk_env")
        Connect()
        monkeypatch.delenv("REPORTEI_CONNECT_API_KEY")
        with pytest.raises(ConnectError):
            Connect()

    def test_never_shows_the_api_key(self) -> None:
        client = make_client(customer_token="ct_secret")
        assert "sk_test" not in repr(client)
        assert "ct_secret" not in repr(client)

    def test_sends_the_customer_token_only_on_customer_operations(self, api: Api) -> None:
        sent = api([{"body": {}}, {"body": {"data": [], "meta": {}}}])
        scoped = make_client().with_customer_token("ct_123")
        scoped.customers.get_customer_settings()
        scoped.customers.list_customers()
        assert sent[0].headers["x-customer-token"] == "ct_123"
        assert "x-customer-token" not in sent[1].headers

    def test_refuses_a_customer_operation_without_a_token_before_calling_the_api(self, api: Api) -> None:
        sent = api([])
        with pytest.raises(ConnectError, match="with_customer_token"):
            make_client().customers.get_customer_settings()
        assert sent == []

    def test_takes_the_customer_token_per_call(self, api: Api) -> None:
        sent = api([{"body": {}}])
        make_client().customers.get_customer_settings(request_options={"customer_token": "ct_call"})
        assert sent[0].headers["x-customer-token"] == "ct_call"


class TestRequests:
    def test_puts_path_query_and_body_parameters_in_their_place(self, api: Api) -> None:
        sent = api([{"body": {"data": []}}, {"status": 201, "body": {}}])
        client = make_client()
        client.customers.list_customers(page=2, per_page=50, descending=True, name="Ana")
        client.customers.update_customer("c-1", name="Novo nome")

        params = sent[0].url.params
        assert params["page"] == "2"
        assert params["descending"] == "1"
        assert params["name"] == "Ana"
        assert json_body(sent[0]) is None

        assert sent[1].method == "PUT"
        assert sent[1].url.path == "/api/customers/c-1"
        assert json_body(sent[1]) == {"name": "Novo nome"}
        assert sent[1].headers["content-type"] == "application/json"

    def test_sends_accept_language_from_the_client_or_the_call(self, api: Api) -> None:
        sent = api([{"body": {"data": []}}, {"body": {"data": []}}])
        client = make_client(locale="pt-BR")
        client.toolkits.list_toolkits()
        client.toolkits.list_toolkits(request_options={"locale": "es"})
        assert sent[0].headers["accept-language"] == "pt-BR"
        assert sent[1].headers["accept-language"] == "es"

    def test_uploads_a_file_as_multipart(self, api: Api) -> None:
        sent = api([{"status": 201, "body": {}}])
        make_client().with_customer_token("ct").media.create_media(file=b"\x01\x02\x03")
        assert sent[0].headers["content-type"].startswith("multipart/form-data")
        assert b'name="file"' in sent[0].read()
        assert b"\x01\x02\x03" in sent[0].read()
        assert re.fullmatch(r"[0-9a-f-]{36}", sent[0].headers["idempotency-key"])

    def test_uploads_a_named_file(self, api: Api) -> None:
        sent = api([{"status": 201, "body": {}}])
        make_client().with_customer_token("ct").media.create_media(file=("photo.jpg", b"\xff\xd8"))
        assert b'filename="photo.jpg"' in sent[0].read()

    def test_sends_an_upload_part_as_raw_bytes(self, api: Api) -> None:
        sent = api([{"status": 204}])
        result = make_client().with_customer_token("ct").media.put_media_upload_part("u-1", 1, b"\x09\x09")
        assert result is None
        assert sent[0].url.path == "/api/media/uploads/u-1/parts/1"
        assert sent[0].headers["content-type"] == "application/octet-stream"
        assert sent[0].read() == b"\x09\x09"

    def test_encodes_query_values_like_the_other_sdks(self) -> None:
        query: List[Tuple[str, str]] = []
        for key, value in {"ids": ["a", 2], "on": False, "filter": {"a": 1}, "skip": None, "n": 2.0}.items():
            _base_client._append_query(query, key, value)
        assert query == [("ids[]", "a"), ("ids[]", "2"), ("on", "0"), ("filter", '{"a":1}'), ("n", "2")]


class TestIdempotencyAndRetries:
    def test_generates_one_idempotency_key_and_reuses_it_on_every_retry(self, api: Api, no_backoff: List[float]) -> None:
        sent = api([{"status": 503, "body": {}}, {"status": 503, "body": {}}, {"status": 202, "body": {"post": {}}}])
        make_client().with_customer_token("ct").posts.create_post(
            external_reference="r-1", request_options={"max_retries": 2}
        )
        assert len(sent) == 3
        keys = {request.headers["idempotency-key"] for request in sent}
        assert len(keys) == 1 and keys.pop()
        assert len(no_backoff) == 2
        assert 0.375 <= no_backoff[0] <= 0.5 and 0.75 <= no_backoff[1] <= 1.0

    def test_uses_the_key_you_pass(self, api: Api) -> None:
        sent = api([{"status": 202, "body": {}}])
        make_client().with_customer_token("ct").posts.create_post(
request_options={"idempotency_key": "my-key"})
        assert sent[0].headers["idempotency-key"] == "my-key"

    def test_reports_an_idempotent_replay(self, api: Api) -> None:
        api([{"status": 200, "body": {"post": {}}, "headers": {"Idempotent-Replay": "true"}}])
        response = make_client().with_customer_token("ct").posts.with_response.create_post()
        assert response.idempotent_replay is True
        assert response.status_code == 200
        assert response.data == {"post": {}}

    def test_does_not_retry_a_write_without_an_idempotency_key(self, api: Api) -> None:
        sent = api([{"status": 503, "body": {}}, {"status": 201, "body": {}}])
        with pytest.raises(InternalServerError):
            make_client().customers.create_customer(name="A")
        assert len(sent) == 1

    def test_does_not_retry_a_write_on_a_route_that_ignores_the_key(self, api: Api) -> None:
        sent = api([{"status": 503, "body": {}}, {"status": 201, "body": {}}])
        with pytest.raises(InternalServerError):
            make_client().customers.create_customer(name="A", request_options={"idempotency_key": "k-1"})
        assert len(sent) == 1

    def test_retries_a_get_after_a_network_failure(self, api: Api) -> None:
        sent = api([httpx.ConnectError("fetch failed"), {"body": {"data": []}}])
        make_client().customers.list_customers()
        assert len(sent) == 2

    def test_gives_up_after_max_retries(self, api: Api) -> None:
        sent = api([httpx.ConnectError("down"), httpx.ConnectError("down"), httpx.ConnectError("down")])
        with pytest.raises(APIConnectionError):
            make_client().customers.list_customers()
        assert len(sent) == 3

    def test_does_not_wait_when_retry_after_asks_for_more_than_a_minute(self, api: Api, fixtures: Dict[str, Any]) -> None:
        rate_limited = fixtures["errors"]["rate_limited"]["body"]
        sent = api([{"status": 429, "body": rate_limited, "headers": {"Retry-After": "120"}}])
        with pytest.raises(RateLimitError):
            make_client().customers.list_customers()
        assert len(sent) == 1

    def test_honours_a_short_retry_after(self, api: Api, no_backoff: List[float]) -> None:
        sent = api([{"status": 429, "body": {}, "headers": {"Retry-After": "0"}}, {"body": {"data": []}}])
        make_client().customers.list_customers()
        assert len(sent) == 2
        assert no_backoff == [0.0]


ERROR_CLASSES = {
    "AuthenticationError": AuthenticationError,
    "PermissionDeniedError": PermissionDeniedError,
    "ConflictError": ConflictError,
    "ValidationError": ValidationError,
    "RateLimitError": RateLimitError,
    "InternalServerError": InternalServerError,
}


def error_cases() -> List[str]:
    from pathlib import Path

    path = Path(__file__).resolve().parents[2] / "fixtures" / "responses.json"
    return list(json.loads(path.read_text(encoding="utf-8"))["errors"])


class TestErrors:
    def test_does_not_follow_redirects(self, api: Api) -> None:
        sent = api([{"status": 302, "headers": {"Location": "https://elsewhere.example/steal"}}, {"body": {}}])
        client = make_client(customer_token="ct_secret", http_client=httpx.Client(follow_redirects=True))
        with pytest.raises(APIError) as caught:
            client.customers.list_customers()
        assert caught.value.status_code == 302
        assert len(sent) == 1

    @pytest.mark.parametrize("name", error_cases())
    def test_maps_the_status_to_its_class(self, name: str, api: Api, fixtures: Dict[str, Any]) -> None:
        error = fixtures["errors"][name]
        api([{"status": error["status"], "body": error["body"], "headers": {**error.get("headers", {}), "Retry-After": "120"}}])
        with pytest.raises(ERROR_CLASSES[error["class"]]) as caught:
            make_client().customers.list_customers()
        exc = caught.value
        assert exc.status_code == error["status"]
        assert exc.error_code == error["body"]["error_code"]
        assert exc.message == error["body"]["message"]
        assert str(exc) == error["body"]["message"]
        if name == "validation":
            assert exc.errors == error["body"]["errors"]
        if name == "rate_limited":
            assert isinstance(exc, RateLimitError)
            assert exc.retry_after == 42
            assert exc.window == "minute"
            assert exc.limit == 60

    def test_reads_the_openai_error_shape(self, api: Api) -> None:
        api([{"status": 400, "body": {"error": {"message": "Bad model", "type": "invalid_request_error", "code": "model_not_found"}}}])
        with pytest.raises(ConnectError) as caught:
            make_client().customers.list_customers()
        assert getattr(caught.value, "error_code") == "model_not_found"
        assert str(caught.value) == "Bad model"


def pagination_cases() -> Dict[str, Callable[[Connect], Iterable[Any]]]:
    return {
        "page": lambda c: c.customers.list_customers_all(per_page=2),
        "ads_page": lambda c: c.with_customer_token("ct").ads.list_ads_campaigns_all(customer_integration="ci-1"),
        "cursor_paging": lambda c: c.with_customer_token("ct").ads.list_ads_creative_library_all(
            customer_integration="ci-1"
        ),
        "cursor_next": lambda c: c.with_customer_token("ct").posts.list_instagram_audios_all(
            customer_integration="ci-1"
        ),
    }


class TestPagination:
    @pytest.mark.parametrize("style", list(pagination_cases()))
    def test_walks_every_page(self, style: str, api: Api, fixtures: Dict[str, Any]) -> None:
        fixture = fixtures["pagination"][style]
        sent = api([{"body": page} for page in fixture["pages"]])
        ids = [item.get("uuid") or item.get("id") for item in pagination_cases()[style](make_client())]
        assert ids == fixture["items"]
        assert len(sent) == len(fixture["pages"])
        for request, expected in zip(sent, fixture["requests"]):
            key, _, value = expected.partition("=")
            if not key:
                assert "after" not in request.url.params
            else:
                assert request.url.params[key] == value


class TestWebhooks:
    def test_fixture_cases(self, signatures: Dict[str, Any]) -> None:
        for case in signatures["cases"]:
            if case["valid"]:
                event = verify_webhook(case["payload"], case["header"], case["secret"], now=case["now"])
                assert event["id"].startswith("evt_"), case["name"]
            else:
                with pytest.raises(WebhookVerificationError):
                    verify_webhook(case["payload"], case["header"], case["secret"], now=case["now"])

    def test_is_also_available_on_client_webhooks(self, signatures: Dict[str, Any]) -> None:
        valid = signatures["cases"][0]
        event = make_client().webhooks.verify(valid["payload"], valid["header"], valid["secret"], now=valid["now"])
        assert event["type"] == "post.published"

    def test_verifies_the_raw_bytes(self, signatures: Dict[str, Any]) -> None:
        valid = signatures["cases"][0]
        event = verify_webhook(valid["payload"].encode(), valid["header"], valid["secret"], now=valid["now"])
        assert event["object"] == "event"
