"""The agent: one read-only skill, a JSON `run` function, and the A2A agent card the Workbench validates."""
import json
import os

from .connector import search_incidents

NAME = "Hello incident helper"
VERSION = "0.1.0"


def agent_card(base_url: str) -> dict:
    return {
        "name": NAME,
        "version": VERSION,
        "description": "Searches incidents (read-only). Starter example.",
        "url": base_url.rstrip("/") + "/run",
        "protocolVersion": "0.3.0",
        "capabilities": {"streaming": False},
        "skills": [{"id": "search_incidents", "name": "Search incidents", "description": "Read-only search."}],
    }


def run(payload: dict) -> dict:
    """Never write. Never call a model unless you add your own key in the environment."""
    if payload.get("skill", "search_incidents") != "search_incidents":
        return {"error": "unknown skill"}
    query = str(payload.get("input", {}).get("query", ""))[:200]
    mode = os.environ.get("AGENT_MODE", "mock")  # mock: sample data. live: your own connector, which you write.
    if mode != "mock":
        return {"error": "live mode needs your own connector: edit hello_agent/connector.py"}
    return {"mode": mode, "incidents": search_incidents(query)}


def main() -> None:
    from http.server import BaseHTTPRequestHandler, HTTPServer

    base = os.environ.get("PUBLIC_BASE_URL", "http://localhost:8080")

    class H(BaseHTTPRequestHandler):
        def _send(self, code: int, body: dict) -> None:
            raw = json.dumps(body).encode()
            self.send_response(code)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if self.path == "/.well-known/agent-card.json":
                return self._send(200, agent_card(base))
            if self.path == "/healthz":
                return self._send(200, {"ok": True})
            self._send(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/run":
                return self._send(404, {"error": "not found"})
            n = min(int(self.headers.get("content-length", "0") or 0), 64_000)
            try:
                payload = json.loads(self.rfile.read(n) or b"{}")
            except ValueError:
                return self._send(400, {"error": "body must be JSON"})
            self._send(200, run(payload))

        def log_message(self, *a):  # keep logs free of request bodies
            pass

    HTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8080"))), H).serve_forever()


if __name__ == "__main__":
    main()
