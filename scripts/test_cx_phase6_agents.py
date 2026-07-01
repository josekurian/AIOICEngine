#!/usr/bin/env python3
"""Smoke test CX Phase 6 agent enablement artifacts and runtime profile loading."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PORT = int(os.getenv("CX_PHASE6_TEST_PORT", "8096"))
BASE = f"http://127.0.0.1:{PORT}"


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


def validate_config() -> None:
    config = json.loads((ROOT / "config" / "cx_phase6_agent_enablement.json").read_text())
    agents = config.get("agents", [])
    if len(agents) != 20:
        raise AssertionError(f"expected 20 agents, got {len(agents)}")
    prompt_dir = ROOT / "config" / "prompt_templates" / "cx"
    seen_workflows = set()
    for agent in agents:
        for key in ["id", "name", "supervisorWorkspace", "workflowId", "assistant", "subAgents", "toolBindings", "promptTemplateId"]:
            if not agent.get(key):
                raise AssertionError(f"{agent.get('id')}: missing {key}")
        if len(agent["subAgents"]) < 1:
            raise AssertionError(f"{agent['id']}: expected at least one sub-agent")
        if len(agent["toolBindings"]) < 1:
            raise AssertionError(f"{agent['id']}: expected at least one tool binding")
        seen_workflows.add(agent["workflowId"])
        prompt_path = prompt_dir / f"{agent['id'].replace('-', '_')}.json"
        if not prompt_path.exists():
            raise AssertionError(f"{agent['id']}: missing prompt template {prompt_path}")
        prompt = json.loads(prompt_path.read_text())
        if prompt.get("agentId") != agent["id"]:
            raise AssertionError(f"{agent['id']}: prompt template agent mismatch")
    if len(seen_workflows) != 20:
        raise AssertionError(f"expected 20 workflow bindings, got {len(seen_workflows)}")
    print("Phase 6 config validation passed")


def validate_runtime() -> None:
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
        result = post_payload(ROOT / "tests" / "payloads" / "CX_PHASE6_AGENT_ENABLEMENT_SAMPLE.json")
        if result.get("status") != "MOCK_COMPLETED":
            raise AssertionError(f"expected MOCK_COMPLETED, got {result.get('status')}")
        profile = result.get("agentProfile") or {}
        if profile.get("id") != "CX-AGT-016":
            raise AssertionError(f"expected CX-AGT-016 profile, got {profile.get('id')}")
        if not profile.get("assistant") or not profile.get("subAgents") or not profile.get("promptTemplateId"):
            raise AssertionError(f"incomplete runtime agent profile: {profile}")
        evidence_types = {item.get("type") for item in result.get("evidence", [])}
        if "PHASE6_AGENT_PROFILE" not in evidence_types:
            raise AssertionError(f"missing PHASE6_AGENT_PROFILE evidence: {result.get('evidence')}")
        print("Phase 6 runtime profile validation passed")
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()


def main() -> int:
    validate_config()
    validate_runtime()
    print("CX Phase 6 agent enablement smoke test passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
