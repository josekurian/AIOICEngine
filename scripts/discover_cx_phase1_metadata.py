#!/usr/bin/env python3
"""Build the Oracle CX Phase 1 discovery and metadata baseline.

The script is intentionally deterministic in DRY_RUN mode. It creates the
catalog, discovery sample, normalized metadata, RAG seed, KG seed, and summary
files required to start the CX OIC AI automation implementation.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


SUPERVISORS = [
    {
        "id": "CX-SUP-001",
        "name": "CX Automation Supervisor",
        "scope": "Top-level routing across all CX agents and workflows",
        "decisionsOwned": "Selects agent/workflow, mode, approval policy, and escalation path.",
    },
    {
        "id": "CX-SUP-002",
        "name": "Sales Workspace Supervisor",
        "scope": "Leads, accounts, contacts, opportunities, customer 360, sales actions",
        "decisionsOwned": "Controls sales-facing draft actions and opportunity/lead recommendations.",
    },
    {
        "id": "CX-SUP-003",
        "name": "Service Workspace Supervisor",
        "scope": "Service requests, knowledge, entitlement, digital service, case resolution",
        "decisionsOwned": "Controls response drafting, case routing, entitlement checks, and customer communications.",
    },
    {
        "id": "CX-SUP-004",
        "name": "CPQ Commerce Supervisor",
        "scope": "CPQ quotes, approvals, commerce handoff, order conversion",
        "decisionsOwned": "Controls quote drafts, pricing/configuration validation, and quote-to-order handoff.",
    },
    {
        "id": "CX-SUP-005",
        "name": "Field Service Supervisor",
        "scope": "Dispatch, activities, technician context, parts dependencies",
        "decisionsOwned": "Controls work-order handoff, appointment updates, parts exceptions, and field resolution updates.",
    },
    {
        "id": "CX-SUP-006",
        "name": "Data Governance Supervisor",
        "scope": "Customer master, duplicates, survivorship, customer 360 quality",
        "decisionsOwned": "Controls stewarded merges, data corrections, lineage, and data-quality exception routing.",
    },
    {
        "id": "CX-SUP-007",
        "name": "Integration Operations Supervisor",
        "scope": "OIC health, fault handling, retry, replay, release readiness",
        "decisionsOwned": "Controls retry/reprocess policy, incident evidence, and operational remediation.",
    },
    {
        "id": "CX-SUP-008",
        "name": "Executive CX Supervisor",
        "scope": "Customer/account summaries, pipeline/service risk, adoption metrics",
        "decisionsOwned": "Controls executive summaries, risk briefs, and cross-suite CX insights.",
    },
]


INTEGRATIONS = [
    ("CX-OIC-001", "Lead Capture and Enrichment", "Marketing, web forms, partner leads, Oracle Sales leads", "Normalize inbound leads, enrich account/contact data, score lead quality, and create/update Oracle Sales leads with replayable fault handling."),
    ("CX-OIC-002", "Account and Contact Master Sync", "Oracle Sales, Fusion Service, CDM, ERP customer master", "Maintain governed account/contact synchronization, duplicate prevention, survivorship rules, and customer identifier alignment."),
    ("CX-OIC-003", "Opportunity to CPQ Quote", "Oracle Sales opportunities, products, price books, Oracle CPQ", "Create CPQ quotes from qualified opportunities, preserve sales context, and return quote identifiers/status to Sales."),
    ("CX-OIC-004", "CPQ Approval and Document Generation", "Oracle CPQ, approvals, document output, notifications", "Route approval events, generate controlled quote documents, attach outputs, and expose approval status to Sales."),
    ("CX-OIC-005", "Quote to ERP Order", "Oracle CPQ approved quote, ERP Order Management, customer/item/pricing data", "Convert approved quotes to ERP sales orders using validated mappings, idempotency keys, and business error replay."),
    ("CX-OIC-006", "Order, Shipment, Invoice Visibility", "ERP Order Management, SCM fulfillment, AR invoices, Oracle Sales/Service", "Publish order status, shipment milestones, invoice summaries, and collections indicators back to CX workspaces."),
    ("CX-OIC-007", "Service Request Intake and Classification", "Digital Customer Service, email, portal, Oracle Service requests", "Create service requests, classify issue type/severity, assign queue, and attach AI-generated intake summaries."),
    ("CX-OIC-008", "Knowledge Recommendation and Response Drafting", "Oracle Service requests, Knowledge Management, RAG corpus", "Retrieve relevant articles, propose resolution steps, draft responses, and record evidence for human review."),
    ("CX-OIC-009", "Entitlement and Warranty Verification", "Oracle Service, Subscription Management, ERP contracts, installed base/assets", "Validate entitlements, warranty coverage, service-level commitments, and billable/non-billable routing."),
    ("CX-OIC-010", "Field Service Dispatch and Work Order Sync", "Oracle Service, Oracle Fusion Field Service, technicians, activities", "Create/update field activities, synchronize appointments, capture technician notes, and update service request resolution status."),
    ("CX-OIC-011", "Parts Availability and Reservation", "Field Service, SCM Inventory, Order Management, service parts", "Check parts availability, reserve or request parts, and update field dispatch plans with fulfillment exceptions."),
    ("CX-OIC-012", "Subscription Activation and Renewal", "CPQ/ERP orders, Subscription Management, AR billing, CX account data", "Activate subscriptions, synchronize renewals, expose renewal risk, and trigger service entitlement updates."),
    ("CX-OIC-013", "Digital Customer Service Deflection", "Customer portal, chatbot/digital assistant, Knowledge, Oracle Service", "Answer low-risk customer questions, deflect cases when confidence is high, and create SRs with context when escalation is needed."),
    ("CX-OIC-014", "Partner Deal Registration and PRM Sync", "Partner portal/PRM, Oracle Sales opportunities, channel account data", "Validate partner deal registration, prevent conflicts, and synchronize opportunity ownership/status."),
    ("CX-OIC-015", "Incentive Compensation Credit Feed", "Oracle Sales, ERP bookings/invoices, Incentive Compensation", "Feed attainment, bookings, revenue, and crediting data into compensation workflows with audit traceability."),
    ("CX-OIC-016", "Customer 360 Aggregation", "Sales, Service, ERP, SCM, Commerce, subscriptions, knowledge interactions", "Build a trusted customer 360 payload for agents and workspaces with role-aware data exposure."),
    ("CX-OIC-017", "CX Data Quality and Duplicate Resolution", "CDM, Sales, Service, Marketing, ERP customer records", "Detect duplicates, propose merges, route stewardship approvals, and publish corrected records."),
    ("CX-OIC-018", "Commerce Cart, Quote, and Order Handoff", "Oracle Commerce, CPQ, ERP Order Management, customer profile", "Convert commerce intent into CPQ quotes or ERP orders and return order/fulfillment status to commerce channels."),
    ("CX-OIC-019", "Marketing Nurture and Campaign Feedback", "Marketing campaigns, Sales leads/opportunities, engagement events", "Synchronize campaign responses, lead status, opportunity attribution, and AI lead-quality feedback."),
    ("CX-OIC-020", "CX OIC Fault Monitoring and Remediation", "OIC instances, logs, connections, lookups, runbooks, approval queue", "Classify CX integration faults, retrieve similar incidents, recommend remediation, and auto-retry approved low-risk failures."),
]


AGENTS = [
    ("CX-AGT-001", "Lead Qualification Agent", "Sales Workspace Supervisor", "Lead Enrichment Sub-Agent; Duplicate Check Sub-Agent; Sales Rep Assistant", "Scores leads, checks duplicates, and proposes next-best action for sales users."),
    ("CX-AGT-002", "Account Contact Steward Agent", "Data Governance Supervisor", "Customer Match Sub-Agent; Survivorship Sub-Agent; Data Steward Assistant", "Keeps account/contact records clean across Sales, Service, CDM, and ERP."),
    ("CX-AGT-003", "Opportunity Architect Agent", "Sales Workspace Supervisor", "Opportunity Health Sub-Agent; Product Fit Sub-Agent; Sales Manager Assistant", "Summarizes opportunity state, risks, missing data, and quote readiness."),
    ("CX-AGT-004", "CPQ Quote Builder Agent", "CPQ Commerce Supervisor", "Configuration Sub-Agent; Pricing Sub-Agent; CPQ Specialist Assistant", "Builds quote drafts, validates configuration/pricing, and prepares approval evidence."),
    ("CX-AGT-005", "Quote to Order Agent", "CPQ Commerce Supervisor", "Order Mapping Sub-Agent; ERP Validation Sub-Agent; Order Desk Assistant", "Prepares approved quotes for ERP order creation and monitors order handoff."),
    ("CX-AGT-006", "Order Visibility Agent", "CX Operations Supervisor", "Order Status Sub-Agent; Invoice Summary Sub-Agent; Account Team Assistant", "Explains order, shipment, invoice, and collections status inside CX."),
    ("CX-AGT-007", "Service Intake Agent", "Service Workspace Supervisor", "Case Classification Sub-Agent; Priority Routing Sub-Agent; Service Rep Assistant", "Creates and routes service requests from portal, email, chat, and manual intake."),
    ("CX-AGT-008", "Knowledge Resolution Agent", "Service Workspace Supervisor", "Knowledge Retrieval Sub-Agent; Response Draft Sub-Agent; Service Rep Assistant", "Finds articles, drafts responses, and recommends resolution actions with citations."),
    ("CX-AGT-009", "Entitlement Validation Agent", "Service Workspace Supervisor", "Contract Lookup Sub-Agent; Warranty Sub-Agent; Entitlement Assistant", "Checks warranty, subscription, SLA, and billable-service eligibility."),
    ("CX-AGT-010", "Field Dispatch Agent", "Field Service Supervisor", "Scheduling Sub-Agent; Technician Context Sub-Agent; Dispatcher Assistant", "Coordinates service requests, field appointments, technician notes, and dispatch exceptions."),
    ("CX-AGT-011", "Service Parts Agent", "Field Service Supervisor", "Inventory Check Sub-Agent; Reservation Sub-Agent; Parts Coordinator Assistant", "Checks parts availability, reservations, substitutes, and parts-related dispatch blockers."),
    ("CX-AGT-012", "Subscription Renewal Agent", "Subscription Supervisor", "Renewal Risk Sub-Agent; Billing Readiness Sub-Agent; Renewal Assistant", "Tracks activation, renewal readiness, churn risk, and service entitlement updates."),
    ("CX-AGT-013", "Digital Customer Service Agent", "Service Workspace Supervisor", "Deflection Sub-Agent; Escalation Sub-Agent; Customer Self-Service Assistant", "Answers low-risk customer questions and escalates with context when needed."),
    ("CX-AGT-014", "Partner Deal Agent", "Partner Workspace Supervisor", "Deal Conflict Sub-Agent; Channel Routing Sub-Agent; Partner Manager Assistant", "Validates partner registrations, conflict checks, and channel opportunity routing."),
    ("CX-AGT-015", "Incentive Credit Agent", "Sales Performance Supervisor", "Credit Rule Sub-Agent; Attainment Sub-Agent; Compensation Analyst Assistant", "Validates sales credit feeds, attainment context, and exception explanations."),
    ("CX-AGT-016", "Customer 360 Agent", "Executive CX Supervisor", "Profile Assembly Sub-Agent; Risk Signal Sub-Agent; Account Executive Assistant", "Builds role-aware customer summaries from sales, service, commerce, ERP, and SCM signals."),
    ("CX-AGT-017", "CX Data Quality Agent", "Data Governance Supervisor", "Duplicate Detection Sub-Agent; Merge Recommendation Sub-Agent; Data Steward Assistant", "Finds duplicate and low-quality CX data and routes stewarded corrections."),
    ("CX-AGT-018", "Commerce Handoff Agent", "CPQ Commerce Supervisor", "Cart Context Sub-Agent; Order Handoff Sub-Agent; Commerce Ops Assistant", "Moves commerce intent into CPQ/ERP and returns status to digital channels."),
    ("CX-AGT-019", "Marketing Lead Nurture Agent", "Marketing Workspace Supervisor", "Engagement Scoring Sub-Agent; Campaign Attribution Sub-Agent; Marketing Assistant", "Synchronizes lead nurture signals and recommends campaign-to-sales actions."),
    ("CX-AGT-020", "CX Integration Reliability Agent", "Integration Operations Supervisor", "Fault Classifier Sub-Agent; Retry Policy Sub-Agent; Integration Ops Assistant", "Monitors OIC faults, recommends fixes, and executes approved low-risk retries."),
]


WORKFLOWS = [
    ("CX-WF-001", "Lead Intake to Qualified Opportunity", ["CX-OIC-001", "CX-OIC-002"], "Lead arrives, enriches, de-duplicates, scores, and converts to opportunity when thresholds are met."),
    ("CX-WF-002", "Customer Master Stewardship", ["CX-OIC-002", "CX-OIC-017"], "Detect duplicate/mismatched customer data, propose steward action, and publish approved corrections."),
    ("CX-WF-003", "Opportunity Health Review", ["CX-OIC-001", "CX-OIC-016"], "Summarize opportunity risks, missing stakeholders, next actions, and customer 360 context."),
    ("CX-WF-004", "Opportunity to CPQ Quote Draft", ["CX-OIC-003", "CX-OIC-004"], "Create a CPQ quote draft from opportunity context, validate configuration, and prepare quote approval evidence."),
    ("CX-WF-005", "Approved Quote to ERP Order", ["CX-OIC-005", "CX-OIC-006"], "Convert approved quote to order, monitor fulfillment, and update CX users with status."),
    ("CX-WF-006", "Order and Invoice Answering", ["CX-OIC-006", "CX-OIC-016"], "Answer account-team questions about order, shipment, invoice, and collections status with evidence."),
    ("CX-WF-007", "Omnichannel Service Intake", ["CX-OIC-007", "CX-OIC-013"], "Create service requests from digital channels, classify priority, and decide self-service deflection vs escalation."),
    ("CX-WF-008", "Knowledge-Assisted Resolution", ["CX-OIC-008", "CX-OIC-007"], "Retrieve knowledge, draft a service response, and recommend resolution steps for human review."),
    ("CX-WF-009", "Entitlement-Aware Case Routing", ["CX-OIC-009", "CX-OIC-007"], "Validate coverage and SLA, determine billable routing, and update service request instructions."),
    ("CX-WF-010", "Service to Field Dispatch", ["CX-OIC-010", "CX-OIC-011"], "Convert service request to field appointment, validate parts availability, and manage dispatch exceptions."),
    ("CX-WF-011", "Field Visit Completion to Resolution", ["CX-OIC-010", "CX-OIC-008"], "Capture technician notes, summarize work performed, and update SR resolution and knowledge candidates."),
    ("CX-WF-012", "Subscription Activation and Renewal", ["CX-OIC-012", "CX-OIC-009"], "Activate subscriptions, update entitlements, assess renewal readiness, and trigger renewal actions."),
    ("CX-WF-013", "Self-Service Case Deflection", ["CX-OIC-013", "CX-OIC-008"], "Answer portal/chat requests when confidence and policy allow; otherwise create SR with full context."),
    ("CX-WF-014", "Partner Deal Registration", ["CX-OIC-014", "CX-OIC-001"], "Check channel conflict, register partner deal, and synchronize opportunity ownership."),
    ("CX-WF-015", "Sales Credit and Incentive Exception Review", ["CX-OIC-015", "CX-OIC-006"], "Validate crediting records against bookings/invoices and route exceptions with explanation."),
    ("CX-WF-016", "Customer 360 Briefing", ["CX-OIC-016", "CX-OIC-006"], "Generate account, service, order, subscription, and risk summaries for sellers and executives."),
    ("CX-WF-017", "Data Quality Remediation", ["CX-OIC-017", "CX-OIC-002"], "Prioritize duplicates, propose merges, obtain approval, and synchronize golden records."),
    ("CX-WF-018", "Commerce to Quote or Order", ["CX-OIC-018", "CX-OIC-003"], "Handoff commerce cart/customer context to CPQ or ERP and return quote/order status."),
    ("CX-WF-019", "Campaign Response to Sales Action", ["CX-OIC-019", "CX-OIC-001"], "Move campaign responses into Sales, update attribution, and recommend rep follow-up."),
    ("CX-WF-020", "CX Integration Fault Recovery", ["CX-OIC-020"], "Classify OIC failure, retrieve prior fixes, request approval when needed, and retry/reprocess safely."),
]


FUSION_OBJECTS = [
    ("Account", "Oracle Sales/CDM", "Customer profile and relationship context"),
    ("Contact", "Oracle Sales/CDM", "Customer person and communication context"),
    ("Lead", "Oracle Sales", "Inbound demand and qualification state"),
    ("Opportunity", "Oracle Sales", "Pipeline, forecast, and quote readiness"),
    ("Quote", "Oracle CPQ", "Configuration, pricing, approval, and document output"),
    ("SalesOrder", "ERP Order Management", "Order creation and fulfillment handoff"),
    ("ServiceRequest", "Oracle Fusion Service", "Customer issue, severity, queue, and resolution"),
    ("KnowledgeArticle", "Knowledge Management", "Resolution content and service guidance"),
    ("Entitlement", "Oracle Service/Subscription", "Warranty, SLA, and billable service coverage"),
    ("FieldActivity", "Oracle Fusion Field Service", "Dispatch appointment and technician work"),
    ("InventoryAvailability", "SCM Inventory", "Parts availability and reservation status"),
    ("Subscription", "Subscription Management", "Activation, renewal, billing, and entitlement context"),
    ("PartnerDealRegistration", "PRM", "Channel conflict and partner ownership context"),
    ("IncentiveCredit", "Incentive Compensation", "Sales credit and attainment records"),
    ("CommerceCart", "Oracle Commerce", "Digital buying intent and cart context"),
    ("CampaignResponse", "Marketing", "Engagement signal and attribution context"),
]


def slug(value: str) -> str:
    return value.lower().replace("&", "and").replace("/", " ").replace(",", " ").replace("  ", " ").replace(" ", "_")


def integration_records() -> list[dict]:
    records = []
    for idx, (code, name, systems, outcome) in enumerate(INTEGRATIONS, start=1):
        records.append(
            {
                "id": code,
                "name": name,
                "integrationCode": f"AIOIC_CX_{idx:03d}_{slug(name).upper()}",
                "project": "AIOIC_CX_AUTOMATION",
                "package": "AIOIC_CX_PHASE1_BASELINE",
                "status": "DISCOVERY_BASELINE",
                "riskLevel": "READ_ONLY" if "Fault" not in name and "Order" not in name else "DRAFT",
                "defaultMode": "ANALYZE_ONLY",
                "systemsAndObjects": systems,
                "mainOutcome": outcome,
                "businessIdentifiers": ["requestId", "conversationId", "customerId", "sourceObjectId", "correlationId"],
                "expectedAdapters": ["REST", "Oracle Fusion SaaS Adapter", "Business Events"],
                "faultPolicy": "Global fault handler, idempotency key, replay-safe retry, and approval for production mutations.",
            }
        )
    return records


def agent_records() -> list[dict]:
    records = []
    for code, name, supervisor, sub_agents, purpose in AGENTS:
        records.append(
            {
                "id": code,
                "name": name,
                "supervisorWorkspace": supervisor,
                "subAgentsAndAssistant": sub_agents,
                "purpose": purpose,
                "pattern": "PlanAndExecute" if "Reliability" not in name else "ReAct",
                "riskLevel": "READ_ONLY",
                "defaultMode": "ANALYZE_ONLY",
                "tools": [
                    "KnowledgeBaseSearchTool",
                    "KnowledgeGraphSearchTool",
                    "GovernanceEvaluateTool",
                    "ApprovalCreateTool",
                    "ObservabilityLogTool",
                ],
            }
        )
    return records


def workflow_records() -> list[dict]:
    records = []
    for idx, (code, name, tools, result) in enumerate(WORKFLOWS, start=1):
        records.append(
            {
                "id": code,
                "name": name,
                "primaryOicTools": tools,
                "automationResult": result,
                "agentId": f"CX-AGT-{idx:03d}",
                "supervisor": agent_records()[idx - 1]["supervisorWorkspace"],
                "defaultMode": "ANALYZE_ONLY",
                "requiresApproval": any(token in name.lower() for token in ["order", "credit", "remediation", "registration", "subscription"]),
            }
        )
    return records


def catalog(generated_at: str) -> dict:
    return {
        "version": "1.0",
        "phase": "Phase 1 - Discovery and Metadata Baseline",
        "generatedAt": generated_at,
        "sourcePlan": "docs/Oracle_CX_OIC_AI_Automation_Implementation_Plan.md",
        "executionMode": "DRY_RUN",
        "supervisorWorkspaceAgents": SUPERVISORS,
        "integrations": integration_records(),
        "agents": agent_records(),
        "workflows": workflow_records(),
        "fusionObjects": [
            {"name": name, "systemOfRecord": system, "description": description}
            for name, system, description in FUSION_OBJECTS
        ],
    }


def discovery_payload(cat: dict) -> dict:
    connections = sorted(
        {
            "Oracle Sales",
            "Oracle Fusion Service",
            "Oracle CPQ",
            "Oracle ERP",
            "Oracle SCM",
            "Oracle Fusion Field Service",
            "Oracle Commerce",
            "Oracle Marketing",
            "Oracle CDM",
            "Oracle Subscription Management",
            "Oracle PRM",
            "AIOICEngine Knowledge Graph",
            "AIOICEngine RAG",
        }
    )
    return {
        "discoveryRunId": "CX-PHASE1-DRY-RUN",
        "mode": "DRY_RUN",
        "integrations": cat["integrations"],
        "connections": [{"name": name, "status": "DISCOVERY_TARGET", "credentialMode": "PLACEHOLDER"} for name in connections],
        "lookups": [
            {"name": "CX_CANONICAL_OBJECT_MAP", "status": "DISCOVERY_TARGET"},
            {"name": "CX_ERROR_CATEGORY_MAP", "status": "DISCOVERY_TARGET"},
            {"name": "CX_APPROVAL_POLICY_MAP", "status": "DISCOVERY_TARGET"},
            {"name": "CX_AGENT_ROUTING_MAP", "status": "DISCOVERY_TARGET"},
        ],
        "packages": [{"name": "AIOIC_CX_PHASE1_BASELINE", "status": "DISCOVERY_BASELINE"}],
        "schedules": [{"name": "CX_METADATA_REFRESH_DAILY", "status": "PLANNED"}],
        "businessEvents": [
            {"name": "LeadCreated", "source": "Oracle Sales"},
            {"name": "OpportunityUpdated", "source": "Oracle Sales"},
            {"name": "QuoteApproved", "source": "Oracle CPQ"},
            {"name": "SalesOrderCreated", "source": "Oracle ERP"},
            {"name": "ServiceRequestCreated", "source": "Oracle Fusion Service"},
            {"name": "FieldActivityCompleted", "source": "Oracle Fusion Field Service"},
        ],
        "fusionObjects": cat["fusionObjects"],
        "agents": cat["agents"],
        "workflows": cat["workflows"],
    }


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, sort_keys=True) + "\n")


def normalized_records(payload: dict) -> list[dict]:
    records = []
    for kind, items in payload.items():
        if isinstance(items, list):
            for item in items:
                if isinstance(item, dict):
                    records.append({"kind": kind, **item})
    return records


def kg_relationships(cat: dict) -> list[dict]:
    records = []
    for workflow in cat["workflows"]:
        records.append(
            {
                "from": workflow["id"],
                "type": "OWNED_BY_AGENT",
                "to": workflow["agentId"],
                "source": "cx_phase1_discovery",
            }
        )
        for tool_id in workflow["primaryOicTools"]:
            records.append(
                {
                    "from": workflow["id"],
                    "type": "USES_OIC_INTEGRATION",
                    "to": tool_id,
                    "source": "cx_phase1_discovery",
                }
            )
    for agent in cat["agents"]:
        records.append(
            {
                "from": agent["id"],
                "type": "GOVERNED_BY_SUPERVISOR",
                "to": agent["supervisorWorkspace"],
                "source": "cx_phase1_discovery",
            }
        )
    return records


def rag_seed(cat: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Oracle CX Phase 1 Discovery Baseline",
        "",
        "This corpus seed summarizes the Oracle CX OIC AI automation baseline for RAG and implementation review.",
        "",
        "## Scope",
        "",
        "- 20 OIC integrations for lead-to-quote, quote-to-order, service-to-resolution, field service, customer 360, commerce, marketing, and OIC reliability.",
        "- 20 AI agents with supervisor workspaces, sub-agents, and assistants.",
        "- 20 AI workflows that run in ANALYZE_ONLY mode until controls and approvals are implemented.",
        "",
        "## Key Controls",
        "",
        "- Use canonical payloads, business identifiers, correlation IDs, global fault handling, and idempotent replay.",
        "- Require human approval for customer merges, order creation, quote submission, entitlement overrides, billing-impacting changes, incentive adjustments, and production retries.",
        "- Ground agent responses in retrieved records, tool results, policy decisions, and observability evidence.",
        "",
        "## Integrations",
    ]
    for item in cat["integrations"]:
        lines.append(f"- {item['id']} {item['name']}: {item['mainOutcome']}")
    lines.extend(["", "## Agents"])
    for item in cat["agents"]:
        lines.append(f"- {item['id']} {item['name']}: {item['purpose']}")
    lines.extend(["", "## Workflows"])
    for item in cat["workflows"]:
        lines.append(f"- {item['id']} {item['name']}: {item['automationResult']}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def summary(cat: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Oracle CX Phase 1 Discovery Summary",
        "",
        f"Generated: {cat['generatedAt']}",
        "",
        "## Baseline Counts",
        "",
        f"- Supervisor workspace agents: {len(cat['supervisorWorkspaceAgents'])}",
        f"- OIC integrations: {len(cat['integrations'])}",
        f"- AI agents: {len(cat['agents'])}",
        f"- AI workflows: {len(cat['workflows'])}",
        f"- Fusion objects: {len(cat['fusionObjects'])}",
        "",
        "## Phase 1 Status",
        "",
        "Discovery baseline files are available for dry-run review. Real OIC and Fusion discovery can be wired into this script by replacing the deterministic catalog source with authenticated OIC Developer API and Fusion REST calls.",
        "",
        "## Next Phase Entry Criteria",
        "",
        "- Confirm OIC host, project/package naming, and service account strategy.",
        "- Confirm Fusion CX pods and REST resource versions for Sales, Service, CPQ, Field Service, Commerce, CDM, Subscription Management, PRM, and Marketing.",
        "- Confirm the approved canonical object model and customer data stewardship rules.",
        "- Confirm approval owners for quote, order, entitlement, subscription, incentive, data merge, and production retry actions.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--mode", choices=["dry-run"], default="dry-run")
    args = parser.parse_args()

    root = Path(args.project_root).resolve()
    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    cat = catalog(generated_at)
    payload = discovery_payload(cat)

    write_json(root / "config" / "cx_oic_ai_automation_catalog.json", cat)
    write_json(root / "metadata" / "oic" / "cx_phase1_discovery.json", payload)
    write_json(root / "metadata" / "fusion" / "cx_phase1_fusion_objects.json", {"fusionObjects": cat["fusionObjects"]})
    write_jsonl(root / "metadata" / "normalized" / "cx_phase1_metadata.jsonl", normalized_records(payload))
    write_jsonl(root / "kg" / "data" / "cx_phase1_relationships.jsonl", kg_relationships(cat))
    rag_seed(cat, root / "rag" / "corpus" / "cx" / "cx_phase1_knowledge_seed.md")
    summary(cat, root / "reports" / "output" / "cx" / "phase1_discovery_summary.md")

    print("Oracle CX Phase 1 discovery baseline generated.")
    print(f"Project root: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
