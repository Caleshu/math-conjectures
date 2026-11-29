"""Asta literature retrieval for public problem identifiers only."""
from __future__ import annotations

import json
from time import monotonic

import httpx

from app.config import get_settings
from app.sources.base import _log_request

URL = "https://asta-tools.allen.ai/mcp/v1"
PROTOCOL = "2025-06-18"


def _decode(response: httpx.Response) -> dict:
    if "text/event-stream" in response.headers.get("content-type", ""):
        for line in response.text.splitlines():
            if line.startswith("data:"):
                obj = json.loads(line[5:])
                if "id" in obj:
                    return obj
        raise ValueError("Asta returned no response event")
    return response.json()


def _records(obj):
    if isinstance(obj, str):
        try:
            yield from _records(json.loads(obj))
        except ValueError:
            pass
    elif isinstance(obj, list):
        for item in obj:
            yield from _records(item)
    elif isinstance(obj, dict):
        if isinstance(obj.get("title"), str):
            yield obj
        else:
            for name in ("data", "papers", "results", "result", "text"):
                if name in obj:
                    yield from _records(obj[name])


def search(public_query: str, *, transport=None) -> tuple[list[dict], str | None]:
    """Get a few cited literature leads; a failure never blocks proof work."""
    since = monotonic()
    status = None
    headers = {"Accept": "application/json, text/event-stream"}
    key = get_settings().asta_api_key
    if key:
        headers["x-api-key"] = key
    try:
        with httpx.Client(headers=headers, timeout=6.0, transport=transport) as client:
            def rpc(method, params=None, request_id=None):
                nonlocal status
                message = {"jsonrpc": "2.0", "method": method}
                if params is not None:
                    message["params"] = params
                if request_id is not None:
                    message["id"] = request_id
                r = client.post(URL, json=message)
                status = r.status_code
                r.raise_for_status()
                if r.headers.get("mcp-session-id"):
                    client.headers["Mcp-Session-Id"] = r.headers["mcp-session-id"]
                if request_id is None:
                    return {}
                obj = _decode(r)
                if obj.get("error"):
                    raise ValueError("Asta returned a protocol error")
                return obj["result"]

            init = rpc("initialize", {"protocolVersion": PROTOCOL, "capabilities": {},
                                      "clientInfo": {"name": "MathResearchLab", "version": "0.1"}}, 1)
            client.headers["MCP-Protocol-Version"] = init.get("protocolVersion", PROTOCOL)
            rpc("notifications/initialized")
            out = rpc("tools/call", {"name": "search_papers_by_relevance", "arguments": {
                "keyword": public_query, "limit": 5, "fields": "title,abstract,url,publicationDate"}}, 2)
            if out.get("isError"):
                raise ValueError("Asta literature search returned an error")
        rows = {}
        for p in _records(out.get("structuredContent") or out.get("content", [])):
            url = str(p.get("url") or "")
            if url.startswith("https://"):
                rows[url] = {"title": p["title"][:300], "url": url[:500],
                             "abstract": str(p.get("abstract") or "")[:700]}
        return list(rows.values())[:5], None
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as e:
        return [], f"Asta lookup unavailable ({type(e).__name__})"
    finally:
        _log_request("asta", URL, status, int((monotonic() - since) * 1000), None if status == 200 else "request incomplete")
