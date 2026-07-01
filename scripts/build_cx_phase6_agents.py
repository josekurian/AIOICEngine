#!/usr/bin/env python3
"""Generate Phase 6 CX agent, assistant, and prompt template artifacts."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "config" / "cx_oic_ai_automation_catalog.json"
OUT_CONFIG = ROOT / "config" / "cx_phase6_agent_enablement.json"
PROMPT_DIR = ROOT / "config" / "prompt_templates" / "cx"
RAG_SEED = ROOT / "rag" / "corpus" / "cx" / "cx_phase6_agent_enablement_seed.md"
DOC = ROOT / "docs" / "Oracle_CX_OIC_AI_Automation_Phase6_Agent_Enablement.md"


TOOL_MAP = {
    "CX-WF-001": ["CXLeadCaptureAndEnrichmentTool", "CXAccountContactMasterSyncTool"],
    "CX-WF-002": ["CXAccountContactMasterSyncTool", "CXDataQualityDuplicateResolutionTool"],
    "CX-WF-003": ["CXLeadCaptureAndEnrichmentTool", "CXCustomer360AggregationTool"],
    "CX-WF-004": ["CXOpportunityToCPQQuoteTool", "CXCPQApprovalDocumentTool"],
    "CX-WF-005": ["CXQuoteToERPOrderTool", "CXOrderShipmentInvoiceVisibilityTool"],
    "CX-WF-006": ["CXOrderShipmentInvoiceVisibilityTool", "CXCustomer360AggregationTool"],
    "CX-WF-007": ["CXServiceRequestIntakeClassificationTool", "CXDigitalCustomerServiceDeflectionTool"],
    "CX-WF-008": ["CXKnowledgeRecommendationResponseTool", "CXServiceRequestIntakeClassificationTool"],
    "CX-WF-009": ["CXEntitlementWarrantyVerificationTool", "CXServiceRequestIntakeClassificationTool"],
    "CX-WF-010": ["CXFieldServiceDispatchSyncTool", "CXPartsAvailabilityReservationTool"],
    "CX-WF-011": ["CXFieldServiceDispatchSyncTool", "CXKnowledgeRecommendationResponseTool"],
    "CX-WF-012": ["CXSubscriptionActivationRenewalTool", "CXEntitlementWarrantyVerificationTool"],
    "CX-WF-013": ["CXDigitalCustomerServiceDeflectionTool", "CXKnowledgeRecommendationResponseTool"],
    "CX-WF-014": ["CXPartnerDealRegistrationPRMSyncTool", "CXLeadCaptureAndEnrichmentTool"],
    "CX-WF-015": ["CXIncentiveCompensationCreditFeedTool", "CXOrderShipmentInvoiceVisibilityTool"],
    "CX-WF-016": ["CXCustomer360AggregationTool", "CXOrderShipmentInvoiceVisibilityTool"],
    "CX-WF-017": ["CXDataQualityDuplicateResolutionTool", "CXAccountContactMasterSyncTool"],
    "CX-WF-018": ["CXCommerceCartQuoteOrderHandoffTool", "CXOpportunityToCPQQuoteTool"],
    "CX-WF-019": ["CXMarketingNurtureCampaignFeedbackTool", "CXLeadCaptureAndEnrichmentTool"],
    "CX-WF-020": ["CXOICFaultMonitoringRemediationTool"],
}


def parse_sub_agents(value: str) -> tuple[list[dict], dict]:
    parts = [item.strip() for item in value.split(";") if item.strip()]
    sub_agents = []
    assistant = {"name": "CX Assistant", "persona": "General CX user assistant"}
    for idx, part in enumerate(parts, start=1):
        if part.lower().endswith("assistant"):
            assistant = {
                "name": part,
                "persona": "User-facing assistant for the agent's supervisor workspace",
                "allowedResponseModes": ["summary", "draft", "evidence", "nextAction"],
            }
        else:
            sub_agents.append(
                {
                    "id": f"SUB-{idx:02d}",
                    "name": part,
                    "purpose": f"Performs specialized {part.replace(' Sub-Agent', '').lower()} checks and evidence gathering.",
                }
            )
    return sub_agents, assistant


def build() -> dict:
    catalog = json.loads(CATALOG.read_text())
    workflows = {item["agentId"]: item for item in catalog["workflows"]}
    agents = []
    for agent in catalog["agents"]:
        workflow = workflows[agent["id"]]
        sub_agents, assistant = parse_sub_agents(agent["subAgentsAndAssistant"])
        prompt_id = f"{agent['id'].replace('-', '_')}_PROMPT|01.00.0000"
        agents.append(
            {
                "id": agent["id"],
                "name": agent["name"],
                "pattern": agent["pattern"],
                "supervisorWorkspace": agent["supervisorWorkspace"],
                "workflowId": workflow["id"],
                "workflowName": workflow["name"],
                "assistant": assistant,
                "subAgents": sub_agents,
                "toolBindings": TOOL_MAP.get(workflow["id"], []),
                "sharedTools": [
                    "KnowledgeBaseSearchTool",
                    "KnowledgeGraphSearchTool",
                    "GovernanceEvaluateTool",
                    "ApprovalCreateTool",
                    "ObservabilityLogTool",
                ],
                "promptTemplateId": prompt_id,
                "ragCollections": ["rag/corpus/cx"],
                "knowledgeGraphScopes": ["Agent", "Integration", "FusionObject", "Policy", "Approval", "Fault"],
                "guardrails": {
                    "defaultMode": agent["defaultMode"],
                    "riskLevel": agent["riskLevel"],
                    "requireEvidence": True,
                    "requireApprovalForPolicyMatches": True,
                    "maskSensitiveDataInLogs": True,
                },
            }
        )
    return {
        "version": "1.0",
        "phase": "Phase 6 - Agent and Assistant Enablement",
        "status": "DRY_RUN_AGENT_CONFIG_READY",
        "supervisorWorkspaceAgents": catalog["supervisorWorkspaceAgents"],
        "agents": agents,
    }


def prompt_text(agent: dict) -> str:
    return (
        f"You are {agent['name']} for AIOICEngine Oracle CX automation.\\n\\n"
        f"Supervisor workspace: {agent['supervisorWorkspace']}\\n"
        f"Workflow: {agent['workflowId']} - {agent['workflowName']}\\n"
        f"Assistant: {agent['assistant']['name']}\\n"
        f"Sub-agents: {', '.join(item['name'] for item in agent['subAgents'])}\\n"
        f"Tools: {', '.join(agent['toolBindings'] + agent['sharedTools'])}\\n\\n"
        "Rules:\\n"
        "- Use tools and retrieved evidence before recommending action.\\n"
        "- Respect execution mode. Do not perform write actions in ANALYZE_ONLY, SUGGEST_ACTION, or CREATE_DRAFT modes.\\n"
        "- Request approval when governance policy, risk, low confidence, customer-master changes, billing impact, order creation, entitlement override, incentive adjustment, or production retry requires it.\\n"
        "- Return route, evidence, policy decision, recommended next action, and concise user-facing summary.\\n"
    )


def write_outputs(config: dict) -> None:
    OUT_CONFIG.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    PROMPT_DIR.mkdir(parents=True, exist_ok=True)
    for agent in config["agents"]:
        prompt = {
            "promptTemplateId": agent["promptTemplateId"],
            "agentId": agent["id"],
            "description": f"Phase 6 prompt for {agent['name']}.",
            "template": prompt_text(agent),
        }
        path = PROMPT_DIR / f"{agent['id'].replace('-', '_')}.json"
        path.write_text(json.dumps(prompt, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Oracle CX Phase 6 Agent Enablement Seed",
        "",
        "Phase 6 configures 20 CX agents with supervisor workspaces, sub-agents, assistants, prompt templates, tool bindings, RAG collections, knowledge graph scopes, and guardrails.",
        "",
        "## Agents",
    ]
    for agent in config["agents"]:
        lines.append(
            f"- {agent['id']} {agent['name']}: workflow {agent['workflowId']}, supervisor {agent['supervisorWorkspace']}, assistant {agent['assistant']['name']}, tools {', '.join(agent['toolBindings'])}."
        )
    RAG_SEED.write_text("\n".join(lines) + "\n", encoding="utf-8")

    doc_lines = [
        "# Oracle CX OIC AI Automation Phase 6 Agent and Assistant Enablement",
        "",
        "## Scope",
        "",
        "Phase 6 configures the 20 CX AI agents, supervisor workspace agents, sub-agents, assistants, prompts, tool bindings, RAG collections, knowledge graph scopes, and runtime guardrails.",
        "",
        "## Implemented Artifacts",
        "",
        "- Agent configuration: `config/cx_phase6_agent_enablement.json`",
        "- Prompt templates: `config/prompt_templates/cx/*.json`",
        "- Runtime profile support: `scripts/mock_aioicengine.py`",
        "- Smoke test runner: `scripts/test_cx_phase6_agents.py`",
        "",
        "## Validation Command",
        "",
        "```bash",
        "python3 scripts/test_cx_phase6_agents.py",
        "```",
        "",
        "## Agent Inventory",
        "",
    ]
    for agent in config["agents"]:
        doc_lines.append(f"- `{agent['id']}` {agent['name']} -> `{agent['workflowId']}` using assistant {agent['assistant']['name']}.")
    DOC.write_text("\n".join(doc_lines) + "\n", encoding="utf-8")


def main() -> int:
    config = build()
    write_outputs(config)
    print(f"Generated {OUT_CONFIG}")
    print(f"Generated {len(config['agents'])} prompt templates in {PROMPT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
