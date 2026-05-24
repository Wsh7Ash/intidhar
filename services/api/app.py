from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

import core


REPO_ROOT = Path(__file__).resolve().parents[2]
STATIC_DIR = REPO_ROOT / "apps" / core.PROJECT["ui"]


class Handler(BaseHTTPRequestHandler):
    server_version = f"{core.PROJECT['slug']}-mvp/0.1.0"

    def _send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_payload(self):
        length = int(self.headers.get("Content-Length", "0"))
        if not length:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type,Idempotency-Key")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            return self._send_static("index.html")
        if parsed.path in {"/app.js", "/styles.css"}:
            return self._send_static(parsed.path.lstrip("/"))
        try:
            self._send_json(200, core.handle_endpoint(parsed.path, "GET"))
        except Exception as exc:
            self._send_json(400, {"error": str(exc)})

    def do_POST(self):
        parsed = urlparse(self.path)
        try:
            payload = self._read_payload()
            self._send_json(200, core.handle_endpoint(parsed.path, "POST", payload))
        except Exception as exc:
            self._send_json(400, {"error": str(exc)})

    def _send_static(self, filename):
        target = STATIC_DIR / filename
        if not target.exists():
            self.send_error(404)
            return
        content_type = "text/html; charset=utf-8" if filename.endswith(".html") else "text/css; charset=utf-8" if filename.endswith(".css") else "application/javascript; charset=utf-8"
        body = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(json.dumps({"level": "info", "project": core.PROJECT["slug"], "message": format % args}, ensure_ascii=False))


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(json.dumps({"level": "info", "event": "server_started", "project": core.PROJECT["slug"], "port": port}, ensure_ascii=False))
    server.serve_forever()


if __name__ == "__main__":
    main()
