#!/usr/bin/env python3
"""Smoke test CX Phase 3 Wave 1 integration dry-run contracts."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PORT = int(os.getenv("CX_PHASE3_TEST_PORT", "8093"))
BASE = f"http://127.0.0.1:{PORT}"
TESTS = [
    ("CX_PHASE3_WAVE1_WF001_LEAD_INTAKE.json", "CX-WF-001", ["CX-OIC-001", "CX-OIC-002"], "MOCK_COMPLETED"),
    ("CX_PHASE3_WAVE1_WF002_CUSTOMER_STEWARDSHIP.json", "CX-WF-002", ["CX-OIC-002"], "MOCK_COMPLETED"),
    ("CX_PHASE3_WAVE1_WF003_OPPORTUNITY_HEALTH.json", "CX-WF-003", ["CX-OIC-001"], "MOCK_COMPLETED"),
    ("CX_PHASE3_WAVE1_WF004_CPQ_QUOTE_DRAFT.json", "CX-WF-004", ["CX-OIC-003", "CX-OIC-004"], "MOCK_COMPLETED"),
    ("CX_PHASE3_WAVE1_WF005_QUOTE_TO_ORDER.json", "CX-WF-005", ["CX-OIC-005", "CX-OIC-006"], "MOCK_APPROVAL_REQUIRED"),
    ("CX_PHASE3_WAVE1_WF006_ORDER_VISIBILITY.json", "CX-WF-006", ["CX-OIC-006"], "MOCK_COMPLETED"),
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
                missing = item.get("missingRequiredFields")
                integration_id = item.get("integrationId")
                # WF005 calls order visibility after order creation; an order number
                # is expected to be absent in the pre-submit dry-run payload.
                allowed_warning = workflow_id == "CX-WF-005" and integration_id == "CX-OIC-006"
                if integration_id in expected_tools and missing and not allowed_warning:
                    raise AssertionError(f"{filename}: missing fields for {integration_id}: {missing}")
            print(f"{filename}: {expected_status} {workflow_id} tools={','.join(returned_tools)}")
        print("CX Phase 3 Wave 1 smoke test passed")
        return 0
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()


if __name__ == "__main__":
    raise SystemExit(main())
