import requests

from thzdaqapi.adapters.http_adapter import HttpAdapter


class DummyResponse:
    def __init__(self, status_code: int, payload: dict):
        self.status_code = status_code
        self._payload = payload

    def json(self):
        return self._payload


def test_http_adapter_post_success(monkeypatch) -> None:
    monkeypatch.setattr(
        requests,
        "post",
        lambda *args, **kwargs: DummyResponse(200, {"ok": True}),
    )

    adapter = HttpAdapter(host="127.0.0.1", port=8000)
    status, payload = adapter.post(url="/ping", data={"a": 1})

    assert status == 200
    assert payload == {"ok": True}


def test_http_adapter_post_request_exception(monkeypatch) -> None:
    def fail(*args, **kwargs):
        raise requests.RequestException("boom")

    monkeypatch.setattr(requests, "post", fail)

    adapter = HttpAdapter(host="127.0.0.1")
    status, payload = adapter.post(url="/ping", data={})

    assert status == 400
    assert "error" in payload
