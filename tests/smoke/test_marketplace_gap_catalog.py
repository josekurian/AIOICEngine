#!/usr/bin/env python3
"""Validate Marketplace AI Agent gap analysis catalog structure."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "config" / "marketplace_ai_agent_gap_analysis.json"
ENTERPRISE_CATALOG = ROOT / "config" / "enterprise_ai_agents_catalog.json"
FRONTEND_DATA = ROOT / "Frontend" / "data" / "aioic_fusion_frontend_data.json"
GOVERNANCE_POLICY = ROOT / "governance" / "marketplace_ai_agent_policies.json"
OBSERVABILITY_SCHEMA = ROOT / "observability" / "marketplace_agent_event_schema.json"


REQUIRED_AGENT_FIELDS = {
    "id",
    "agentName",
    "capabilityCode",
    "listingTitle",
    "domain",
    "agentType",
    "priority",
    "buyer",
    "gapAddressed",
    "fusionObjects",
    "oicIntegrationPattern",
    "actions",
    "riskLevel",
    "approvalRequired",
    "kpis"
}


def main() -> int:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    enterprise = json.loads(ENTERPRISE_CATALOG.read_text(encoding="utf-8"))
    frontend = json.loads(FRONTEND_DATA.read_text(encoding="utf-8"))
    governance = json.loads(GOVERNANCE_POLICY.read_text(encoding="utf-8"))
    observability = json.loads(OBSERVABILITY_SCHEMA.read_text(encoding="utf-8"))
    candidates = data.get("marketplaceAgentCandidates", [])
    if len(candidates) < 16:
        raise AssertionError("Expected at least 16 Marketplace agent candidates")

    ids = set()
    capability_codes = set()
    domains = set()
    p1_count = 0
    enterprise_codes = {item.get("capabilityCode") for item in enterprise.get("agents", [])}
    frontend_codes = {item.get("capabilityCode") for item in frontend.get("marketplaceAgents", [])}

    for agent in candidates:
        missing = REQUIRED_AGENT_FIELDS - set(agent)
        if missing:
            raise AssertionError(f"{agent.get('id', 'UNKNOWN')} missing fields: {sorted(missing)}")
        if agent["id"] in ids:
            raise AssertionError(f"Duplicate id: {agent['id']}")
        if agent["capabilityCode"] in capability_codes:
            raise AssertionError(f"Duplicate capabilityCode: {agent['capabilityCode']}")
        if not agent["fusionObjects"]:
            raise AssertionError(f"{agent['id']} must declare Fusion objects")
        if not agent["actions"]:
            raise AssertionError(f"{agent['id']} must declare actions")
        if not agent["kpis"]:
            raise AssertionError(f"{agent['id']} must declare KPIs")
        manifest_path = ROOT / "agents" / "enterprise_ai_agents" / agent["agentName"] / "agent_manifest.json"
        payload_path = ROOT / "tests" / "payloads" / f"{agent['capabilityCode']}.json"
        if not manifest_path.exists():
            raise AssertionError(f"Missing manifest for {agent['agentName']}: {manifest_path}")
        if not payload_path.exists():
            raise AssertionError(f"Missing sample payload for {agent['capabilityCode']}: {payload_path}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        payload = json.loads(payload_path.read_text(encoding="utf-8"))
        if manifest.get("capabilityCode") != agent["capabilityCode"]:
            raise AssertionError(f"Manifest capability mismatch for {agent['agentName']}")
        if payload.get("capabilityCode") != agent["capabilityCode"]:
            raise AssertionError(f"Payload capability mismatch for {agent['capabilityCode']}")
        if agent["capabilityCode"] not in enterprise_codes:
            raise AssertionError(f"{agent['capabilityCode']} missing from enterprise catalog")
        if agent["capabilityCode"] not in frontend_codes:
            raise AssertionError(f"{agent['capabilityCode']} missing from frontend marketplace data")
        ids.add(agent["id"])
        capability_codes.add(agent["capabilityCode"])
        domains.add(agent["domain"])
        if agent["priority"] == "P1":
            p1_count += 1

    expected_domains = {"HCM", "SCM", "ERP", "CX"}
    if domains != expected_domains:
        raise AssertionError(f"Expected domains {expected_domains}, got {domains}")
    if p1_count < 10:
        raise AssertionError("Expected at least 10 P1 launch candidates")
    if enterprise.get("marketplaceAgentCount") != len(candidates):
        raise AssertionError("Enterprise catalog marketplaceAgentCount is out of sync")
    if frontend.get("summary", {}).get("marketplaceAgents") != len(candidates):
        raise AssertionError("Frontend marketplace summary count is out of sync")
    if governance.get("policySet") != "MARKETPLACE_AI_AGENT_GOVERNANCE":
        raise AssertionError("Marketplace governance policy set missing")
    if observability.get("schemaName") != "MarketplaceAgentEvent":
        raise AssertionError("Marketplace observability schema missing")

    print("Marketplace AI Agent gap catalog validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
