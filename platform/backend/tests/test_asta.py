import json

import httpx

from app.sources import asta


def test_asta_reads_cited_papers_over_mcp(monkeypatch):
    monkeypatch.setattr(asta, "_log_request", lambda *_: None)
    order = []
    def serve(req):
        msg = json.loads(req.content)
        order.append(msg["method"])
        if msg["method"] == "initialize":
            return httpx.Response(200, headers={"Mcp-Session-Id": "session"},
                                  json={"id": 1, "result": {"protocolVersion": asta.PROTOCOL}})
        assert req.headers["Mcp-Session-Id"] == "session"
        if msg["method"] == "notifications/initialized":
            return httpx.Response(202)
        assert msg["params"]["arguments"]["keyword"] == "A000166"
        data = {"id": 2, "result": {"content": [{"type": "text", "text": json.dumps({
            "data": [{"title": "Derangements", "url": "https://example.com/paper", "abstract": "A result."}]
        })}]}}
        return httpx.Response(200, headers={"Content-Type": "text/event-stream"},
                              text="event: message\ndata: " + json.dumps(data) + "\n\n")
    rows, error = asta.search("A000166", transport=httpx.MockTransport(serve))
    assert order == ["initialize", "notifications/initialized", "tools/call"]
    assert error is None and rows[0]["title"] == "Derangements"


def test_asta_failure_is_optional(monkeypatch):
    monkeypatch.setattr(asta, "_log_request", lambda *_: None)
    rows, error = asta.search("A000166", transport=httpx.MockTransport(lambda _: httpx.Response(429)))
    assert not rows and error
