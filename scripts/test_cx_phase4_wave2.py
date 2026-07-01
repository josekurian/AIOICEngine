#!/usr/bin/env python3
"""Smoke test CX Phase 4 Wave 2 service and field dry-run contracts."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PORT = int(os.getenv("CX_PHASE4_TEST_PORT", "8094"))
BASE = f"http://127.0.0.1:{PORT}"
TESTS = [
    ("CX_PHASE4_WAVE2_WF007_SERVICE_INTAKE.json", "CX-WF-007", ["CX-OIC-007", "CX-OIC-013"], "MOCK_COMPLETED"),
    ("CX_PHASE4_WAVE2_WF008_KNOWLEDGE_RESOLUTION.json", "CX-WF-008", ["CX-OIC-008", "CX-OIC-007"], "MOCK_COMPLETED"),
    ("CX_PHASE4_WAVE2_WF009_ENTITLEMENT_ROUTING.json", "CX-WF-009", ["CX-OIC-009", "CX-OIC-007"], "MOCK_COMPLETED"),
    ("CX_PHASE4_WAVE2_WF010_FIELD_DISPATCH.json", "CX-WF-010", ["CX-OIC-010", "CX-OIC-011"], "MOCK_COMPLETED"),
    ("CX_PHASE4_WAVE2_WF011_FIELD_COMPLETION.json", "CX-WF-011", ["CX-OIC-010", "CX-OIC-008"], "MOCK_COMPLETED"),
    ("CX_PHASE4_WAVE2_WF012_SUBSCRIPTION_RENEWAL.json", "CX-WF-012", ["CX-OIC-012", "CX-OIC-009"], "MOCK_APPROVAL_REQUIRED"),
    ("CX_PHASE4_WAVE2_WF013_SELF_SERVICE_DEFLECTION.json", "CX-WF-013", ["CX-OIC-013", "CX-OIC-008"], "MOCK_COMPLETED"),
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
    request = urllib.request.Request(
        f"{BASE}/agent/aioic/run",
        data=path.read_bytes(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=5) as response:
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
        for filename, workflow_id, expected_tools, expected_status in TESTS:
            result = post_payload(ROOT / "tests" / "payloads" / filename)
            if result.get("status") != expected_status:
                raise AssertionError(f"{filename}: expected {expected_status}, got {result.get('status')}")
            route = result.get("route") or {}
            if route.get("workflowId") != workflow_id:
                raise AssertionError(f"{filename}: expected route {workflow_id}, got {route.get('workflowId')}")
            returned_tools = [item.get("integrationId") for item in result.get("dryRunIntegrationResults", [])]
            for tool in expected_tools:
                if tool not in returned_tools:
                    raise AssertionError(f"{filename}: missing dry-run result for {tool}: {returned_tools}")
            for item in result.get("dryRunIntegrationResults", []):
                if item.get("integrationId") in expected_tools and item.get("missingRequiredFields"):
                    raise AssertionError(f"{filename}: missing fields for {item.get('integrationId')}: {item.get('missingRequiredFields')}")
            print(f"{filename}: {expected_status} {workflow_id} tools={','.join(returned_tools)}")
        print("CX Phase 4 Wave 2 smoke test passed")
        return 0
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()


if __name__ == "__main__":
    raise SystemExit(main())
