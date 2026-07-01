#!/usr/bin/env python3
"""AIOICEngine Frontend + Mock API Server.

Serves the static frontend and returns mock JSON for all AIOICEngine API paths.
No external Python dependencies are required.
"""
import json
import os
import re
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1] / "public"
CATALOG = json.loads((ROOT / "assets" / "data" / "api-catalog.json").read_text())

class Handler(SimpleHTTPRequestHandler):
    server_version = "AIOICEngineMock/1.0"

    def translate_path(self, path):
        parsed = urlparse(path)
        if self.is_api_path_path(parsed.path):
            return str(ROOT / "index.html")
        p = parsed.path.lstrip("/") or "index.html"
        return str(ROOT / p)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-AIOICEngine-Frontend")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        if self.is_api_path():
            return self.send_mock()
        return super().do_GET()

    def do_POST(self):
        if self.is_api_path():
            return self.send_mock()
        self.send_error(404)

    @staticmethod
    def is_api_path_path(p):
        return p.startswith(("/agent/", "/tools/", "/engines/", "/rag", "/kg", "/recipes/", "/oic/", "/testing/", "/observability/", "/approvals/"))

    def is_api_path(self):
        return self.is_api_path_path(urlparse(self.path).path)

    def read_json(self):
        length = int(self.headers.get("content-length", "0") or 0)
        if not length:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        try:
            return json.loads(raw)
        except Exception:
            return {"raw": raw}

    def match_catalog(self, path):
        for api in CATALOG:
            pattern = re.escape(api["path"]).replace(re.escape("{flowInstanceId}"), r"[^/]+") + "$"
            if re.match(pattern, path):
                return api
        return None

    def send_mock(self):
        path = urlparse(self.path).path
        payload = self.read_json() if self.command != "GET" else {}
        api = self.match_catalog(path)
        body = {
            "mock": True,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "requestPath": path,
            "requestMethod": self.command,
            "requestPayload": payload,
            "correlationId": payload.get("requestId") or payload.get("conversationId") or f"MOCK-{int(time.time())}",
            "status": "SUCCESS",
            "summary": "Mock execution completed. Replace API Base URL with real OIC/API Gateway endpoint for integration testing.",
            "api": api["title"] if api else "Uncataloged API",
            "sampleResponse": api.get("response") if api else None,
            "agentTrace": [
                {"step": "Route request", "status": "DONE"},
                {"step": "Select agent/tool", "status": "DONE"},
                {"step": "Apply guardrails", "status": "DONE"},
                {"step": "Return response", "status": "DONE"}
            ]
        }
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body, indent=2).encode("utf-8"))

if __name__ == "__main__":
    port = int(os.environ.get("AIOIC_FRONTEND_PORT", "8099"))
    os.chdir(ROOT)
    print(f"AIOICEngine Frontend running at http://localhost:{port}")
    print(f"Serving static files from {ROOT}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
