import json
import sys
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Union

import httpx
import pytest
import respx

# The codegen check treats every file under _generated as generated, bytecode caches included.
sys.dont_write_bytecode = True

from reportei_connect import _base_client  # noqa: E402

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"

Reply = Union[Dict[str, Any], Exception]


@pytest.fixture(scope="session")
def fixtures() -> Dict[str, Any]:
    return json.loads((FIXTURES / "responses.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def signatures() -> Dict[str, Any]:
    return json.loads((FIXTURES / "webhook-signatures.json").read_text(encoding="utf-8"))


@pytest.fixture(autouse=True)
def no_backoff(monkeypatch: pytest.MonkeyPatch) -> List[float]:
    """Records the waits instead of sleeping."""
    waits: List[float] = []

    async def async_sleep(seconds: float) -> None:
        waits.append(seconds)

    monkeypatch.setattr(_base_client, "_sleep", waits.append)
    monkeypatch.setattr(_base_client, "_async_sleep", async_sleep)
    return waits


@pytest.fixture
def api() -> Iterator[Callable[[List[Reply]], List[httpx.Request]]]:
    """Answers the requests with the given replies, in order, and records what was sent."""
    with respx.mock(assert_all_mocked=True, assert_all_called=False) as router:

        def reply_with(replies: List[Reply]) -> List[httpx.Request]:
            sent: List[httpx.Request] = []
            queue = list(replies)

            def handler(request: httpx.Request) -> httpx.Response:
                sent.append(request)
                reply = queue.pop(0) if queue else {"status": 200, "body": {}}
                if isinstance(reply, Exception):
                    raise reply
                status = reply.get("status", 200)
                headers = {"Content-Type": "application/json", **reply.get("headers", {})}
                if status == 204:
                    return httpx.Response(204, headers=headers)
                return httpx.Response(status, headers=headers, content=json.dumps(reply.get("body", {})).encode())

            router.route().mock(side_effect=handler)
            return sent

        yield reply_with

