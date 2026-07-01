#!/usr/bin/env python3
"""Smoke test the CX Phase 2 foundation runtime."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PORT = int(os.getenv("CX_PHASE2_TEST_PORT", "8092"))
BASE = f"http://127.0.0.1:{PORT}"
PAYLOADS = [
    ("CX_PHASE2_FOUNDATION_RUNTIME_ANALYZE.json", "MOCK_COMPLETED"),
    ("CX_PHASE2_FOUNDATION_RUNTIME_APPROVAL.json", "MOCK_APPROVAL_REQUIRED"),
    ("CX_PHASE2_FOUNDATION_RUNTIME_BLOCKED.json", "MOCK_BLOCKED"),
]


def wait_for_health() -> None:
    for _ in range(40):
        try:
            with urllib.request.urlopen(f"{BASE}/health", timeout=0.5) as response:
                if response.status == 200:
                    return
        except Exception:
            time.sleep(0.1)
    raise RuntimeError("mock runtime did not become healthy")


def post_payload(path: Path) -> dict:
    data = path.read_bytes()
    req = urllib.request.Request(
        f"{BASE}/agent/aioic/run",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=5) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> int:
    env = os.environ.copy()
    env["MOCK_PORT"] = str(PORT)
    env["MOCK_HOST"] = "127.0.0.1"
    server = subprocess.Popen(
        [sys.executable, str(ROOT / "scripts" / "mock_aioicengine.py")],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        wait_for_health()
        for filename, expected_status in PAYLOADS:
            result = post_payload(ROOT / "tests" / "payloads" / filename)
            status = result.get("status")
            if status != expected_status:
                raise AssertionError(f"{filename}: expected {expected_status}, got {status}: {result}")
            route = result.get("route") or {}
            if not route.get("workflowId") or not route.get("agentId") or not route.get("primaryOicTools"):
                raise AssertionError(f"{filename}: missing route evidence: {result}")
            if not result.get("policyDecision"):
                raise AssertionError(f"{filename}: missing policy decision")
            print(f"{filename}: {status} route={route.get('workflowId')} agent={route.get('agentId')}")

        event_stream = ROOT / "observability" / "events" / "cx_runtime_events.jsonl"
        approval_queue = ROOT / "approvals" / "queue" / "cx_approval_requests.jsonl"
        if not event_stream.exists() or event_stream.stat().st_size == 0:
            raise AssertionError("CX runtime event stream was not written")
        if not approval_queue.exists() or approval_queue.stat().st_size == 0:
            raise AssertionError("CX approval queue was not written")
        print("CX Phase 2 runtime smoke test passed")
        return 0
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()


if __name__ == "__main__":
    raise SystemExit(main())
