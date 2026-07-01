# Oracle CX OIC AI Automation Implementation Plan
**Project:** AIOICEngine Oracle Fusion Cloud CX expansion  
**Prepared:** 2026-06-26  
**Primary goal:** Add an Oracle CX Cloud AI automation layer with 20 OIC integrations, 20 AI agents, and 20 AI workflows, supported by supervisor workspace agents, AI sub-agents, and user-facing AI assistants.
## 1. Executive Summary
The attached Oracle Fusion Cloud CX Technical Architect document is strongest as a role, architecture, and interview-preparation baseline. It highlights the delivery themes this implementation must operationalize: target-state CX architecture, cross-suite integrations, lead-to-quote, quote-to-order, service-to-resolution, service-to-billing, customer 360, OIC integration governance, production troubleshooting, quarterly-update discipline, and practical AI adoption.
This plan turns that baseline into an implementation blueprint for AIOICEngine. The solution introduces a governed CX automation plane where Oracle Integration Cloud integrations are exposed as controlled tools, AI agents use those tools with RAG and knowledge-graph context, supervisors route and govern work, sub-agents perform specialized checks, and assistants present safe actions to sales, service, CPQ, field service, partner, marketing, data-stewardship, and integration-operations users.
## 2. Source Review Findings
- The source document covers the right CX architecture domains: Sales, Service, CPQ, Field Service, Subscription Management, Marketing, PRM, ERP/SCM integration, OIC, REST/SOAP, events, security, performance, observability, AI, and troubleshooting.
- It should be treated as a baseline for requirements and interview readiness, not as a delivery plan. It does not yet define named OIC integrations, deployable agent contracts, workflow IDs, supervisor workspaces, assistant personas, test gates, or release phases.
- AIOICEngine already contains a Fusion Applications expansion model and a CX module catalog. This implementation should extend those assets rather than creating a separate CX-only pattern.
- Oracle Integration Agentic AI documentation supports the target architecture because AI agents in Oracle Integration can use integrations as tools to communicate with external systems and perform tasks.
## 3. Target Architecture
```text
Oracle CX Users and Channels
  Sales | Service | CPQ | Field Service | Commerce | Partners | Marketing | Executives
        |
        v
Supervisor Workspace Agents
  CX Automation Supervisor | Sales Supervisor | Service Supervisor | CPQ/Commerce Supervisor
  Field Service Supervisor | Data Governance Supervisor | Integration Operations Supervisor
        |
        v
20 CX AI Agents + AI Assistants
        |
        v
Specialized AI Sub-Agents
  Data validation | Knowledge retrieval | Quote validation | Entitlement check | Fault classification
        |
        v
Oracle Integration Cloud Tool Layer
  20 governed OIC integrations, REST/SOAP adapters, events, schedules, lookups, global fault handler
        |
        v
Oracle Fusion CX, ERP, SCM, Commerce, Field Service, Knowledge, CDM, Subscription, PRM
        |
        v
AIOICEngine Knowledge Graph, RAG Corpus, Approval Queue, Observability, Audit Evidence
```
## 4. Runtime Guardrails
- **Default execution mode:** `ANALYZE_ONLY` until integration tests, agent evaluations, and approval controls pass.
- **Allowed modes:** `ANALYZE_ONLY`, `SUGGEST_ACTION`, `CREATE_DRAFT`, `SUBMIT_WITH_APPROVAL`, and `AUTO_EXECUTE_LOW_RISK`.
- **Human approval required:** customer merges, order creation, quote submission, entitlement overrides, billing-impacting subscription changes, partner conflict overrides, incentive adjustments, production retries with data mutation, and any action with low confidence.
- **Evidence required:** every agent response must include source records, integration IDs, confidence, policy decision, correlation ID, and the recommended next action.
- **No direct point-to-point expansion:** all CX cross-suite automation must go through governed OIC tools, canonical payloads, and reusable integration patterns.
## 5. Supervisor Workspace Agents
| Supervisor Workspace Agent | Scope | Decisions Owned |
|---|---|---|
| CX Automation Supervisor | Top-level routing across all CX agents and workflows | Selects agent/workflow, mode, approval policy, and escalation path. |
| Sales Workspace Supervisor | Leads, accounts, contacts, opportunities, customer 360, sales actions | Controls sales-facing draft actions and opportunity/lead recommendations. |
| Service Workspace Supervisor | Service requests, knowledge, entitlement, digital service, case resolution | Controls response drafting, case routing, entitlement checks, and customer communications. |
| CPQ Commerce Supervisor | CPQ quotes, approvals, commerce handoff, order conversion | Controls quote drafts, pricing/configuration validation, and quote-to-order handoff. |
| Field Service Supervisor | Dispatch, activities, technician context, parts dependencies | Controls work-order handoff, appointment updates, parts exceptions, and field resolution updates. |
| Data Governance Supervisor | Customer master, duplicates, survivorship, customer 360 quality | Controls stewarded merges, data corrections, lineage, and data-quality exception routing. |
| Integration Operations Supervisor | OIC health, fault handling, retry, replay, release readiness | Controls retry/reprocess policy, incident evidence, and operational remediation. |
| Executive CX Supervisor | Customer/account summaries, pipeline/service risk, adoption metrics | Controls executive summaries, risk briefs, and cross-suite CX insights. |

## 6. 20 OIC Integrations
| ID | OIC Integration | Systems and Objects | Main Outcome |
|---|---|---|---|
| CX-OIC-001 | Lead Capture and Enrichment | Marketing, web forms, partner leads, Oracle Sales leads | Normalize inbound leads, enrich account/contact data, score lead quality, and create/update Oracle Sales leads with replayable fault handling. |
| CX-OIC-002 | Account and Contact Master Sync | Oracle Sales, Fusion Service, CDM, ERP customer master | Maintain governed account/contact synchronization, duplicate prevention, survivorship rules, and customer identifier alignment. |
| CX-OIC-003 | Opportunity to CPQ Quote | Oracle Sales opportunities, products, price books, Oracle CPQ | Create CPQ quotes from qualified opportunities, preserve sales context, and return quote identifiers/status to Sales. |
| CX-OIC-004 | CPQ Approval and Document Generation | Oracle CPQ, approvals, document output, notifications | Route approval events, generate controlled quote documents, attach outputs, and expose approval status to Sales. |
| CX-OIC-005 | Quote to ERP Order | Oracle CPQ approved quote, ERP Order Management, customer/item/pricing data | Convert approved quotes to ERP sales orders using validated mappings, idempotency keys, and business error replay. |
| CX-OIC-006 | Order, Shipment, Invoice Visibility | ERP Order Management, SCM fulfillment, AR invoices, Oracle Sales/Service | Publish order status, shipment milestones, invoice summaries, and collections indicators back to CX workspaces. |
| CX-OIC-007 | Service Request Intake and Classification | Digital Customer Service, email, portal, Oracle Service requests | Create service requests, classify issue type/severity, assign queue, and attach AI-generated intake summaries. |
| CX-OIC-008 | Knowledge Recommendation and Response Drafting | Oracle Service requests, Knowledge Management, RAG corpus | Retrieve relevant articles, propose resolution steps, draft responses, and record evidence for human review. |
| CX-OIC-009 | Entitlement and Warranty Verification | Oracle Service, Subscription Management, ERP contracts, installed base/assets | Validate entitlements, warranty coverage, service-level commitments, and billable/non-billable routing. |
| CX-OIC-010 | Field Service Dispatch and Work Order Sync | Oracle Service, Oracle Fusion Field Service, technicians, activities | Create/update field activities, synchronize appointments, capture technician notes, and update service request resolution status. |
| CX-OIC-011 | Parts Availability and Reservation | Field Service, SCM Inventory, Order Management, service parts | Check parts availability, reserve or request parts, and update field dispatch plans with fulfillment exceptions. |
| CX-OIC-012 | Subscription Activation and Renewal | CPQ/ERP orders, Subscription Management, AR billing, CX account data | Activate subscriptions, synchronize renewals, expose renewal risk, and trigger service entitlement updates. |
| CX-OIC-013 | Digital Customer Service Deflection | Customer portal, chatbot/digital assistant, Knowledge, Oracle Service | Answer low-risk customer questions, deflect cases when confidence is high, and create SRs with context when escalation is needed. |
| CX-OIC-014 | Partner Deal Registration and PRM Sync | Partner portal/PRM, Oracle Sales opportunities, channel account data | Validate partner deal registration, prevent conflicts, and synchronize opportunity ownership/status. |
| CX-OIC-015 | Incentive Compensation Credit Feed | Oracle Sales, ERP bookings/invoices, Incentive Compensation | Feed attainment, bookings, revenue, and crediting data into compensation workflows with audit traceability. |
| CX-OIC-016 | Customer 360 Aggregation | Sales, Service, ERP, SCM, Commerce, subscriptions, knowledge interactions | Build a trusted customer 360 payload for agents and workspaces with role-aware data exposure. |
| CX-OIC-017 | CX Data Quality and Duplicate Resolution | CDM, Sales, Service, Marketing, ERP customer records | Detect duplicates, propose merges, route stewardship approvals, and publish corrected records. |
| CX-OIC-018 | Commerce Cart, Quote, and Order Handoff | Oracle Commerce, CPQ, ERP Order Management, customer profile | Convert commerce intent into CPQ quotes or ERP orders and return order/fulfillment status to commerce channels. |
| CX-OIC-019 | Marketing Nurture and Campaign Feedback | Marketing campaigns, Sales leads/opportunities, engagement events | Synchronize campaign responses, lead status, opportunity attribution, and AI lead-quality feedback. |
| CX-OIC-020 | CX OIC Fault Monitoring and Remediation | OIC instances, logs, connections, lookups, runbooks, approval queue | Classify CX integration faults, retrieve similar incidents, recommend remediation, and auto-retry approved low-risk failures. |

## 7. 20 AI Agents, Sub-Agents, and Assistants
| ID | AI Agent | Supervisor Workspace | Sub-Agents and Assistant | Purpose |
|---|---|---|---|---|
| CX-AGT-001 | Lead Qualification Agent | Sales Workspace Supervisor | Lead Enrichment Sub-Agent; Duplicate Check Sub-Agent; Sales Rep Assistant | Scores leads, checks duplicates, and proposes next-best action for sales users. |
| CX-AGT-002 | Account Contact Steward Agent | Data Governance Supervisor | Customer Match Sub-Agent; Survivorship Sub-Agent; Data Steward Assistant | Keeps account/contact records clean across Sales, Service, CDM, and ERP. |
| CX-AGT-003 | Opportunity Architect Agent | Sales Workspace Supervisor | Opportunity Health Sub-Agent; Product Fit Sub-Agent; Sales Manager Assistant | Summarizes opportunity state, risks, missing data, and quote readiness. |
| CX-AGT-004 | CPQ Quote Builder Agent | CPQ Commerce Supervisor | Configuration Sub-Agent; Pricing Sub-Agent; CPQ Specialist Assistant | Builds quote drafts, validates configuration/pricing, and prepares approval evidence. |
| CX-AGT-005 | Quote to Order Agent | CPQ Commerce Supervisor | Order Mapping Sub-Agent; ERP Validation Sub-Agent; Order Desk Assistant | Prepares approved quotes for ERP order creation and monitors order handoff. |
| CX-AGT-006 | Order Visibility Agent | CX Operations Supervisor | Order Status Sub-Agent; Invoice Summary Sub-Agent; Account Team Assistant | Explains order, shipment, invoice, and collections status inside CX. |
| CX-AGT-007 | Service Intake Agent | Service Workspace Supervisor | Case Classification Sub-Agent; Priority Routing Sub-Agent; Service Rep Assistant | Creates and routes service requests from portal, email, chat, and manual intake. |
| CX-AGT-008 | Knowledge Resolution Agent | Service Workspace Supervisor | Knowledge Retrieval Sub-Agent; Response Draft Sub-Agent; Service Rep Assistant | Finds articles, drafts responses, and recommends resolution actions with citations. |
| CX-AGT-009 | Entitlement Validation Agent | Service Workspace Supervisor | Contract Lookup Sub-Agent; Warranty Sub-Agent; Entitlement Assistant | Checks warranty, subscription, SLA, and billable-service eligibility. |
| CX-AGT-010 | Field Dispatch Agent | Field Service Supervisor | Scheduling Sub-Agent; Technician Context Sub-Agent; Dispatcher Assistant | Coordinates service requests, field appointments, technician notes, and dispatch exceptions. |
| CX-AGT-011 | Service Parts Agent | Field Service Supervisor | Inventory Check Sub-Agent; Reservation Sub-Agent; Parts Coordinator Assistant | Checks parts availability, reservations, substitutes, and parts-related dispatch blockers. |
| CX-AGT-012 | Subscription Renewal Agent | Subscription Supervisor | Renewal Risk Sub-Agent; Billing Readiness Sub-Agent; Renewal Assistant | Tracks activation, renewal readiness, churn risk, and service entitlement updates. |
| CX-AGT-013 | Digital Customer Service Agent | Service Workspace Supervisor | Deflection Sub-Agent; Escalation Sub-Agent; Customer Self-Service Assistant | Answers low-risk customer questions and escalates with context when needed. |
| CX-AGT-014 | Partner Deal Agent | Partner Workspace Supervisor | Deal Conflict Sub-Agent; Channel Routing Sub-Agent; Partner Manager Assistant | Validates partner registrations, conflict checks, and channel opportunity routing. |
| CX-AGT-015 | Incentive Credit Agent | Sales Performance Supervisor | Credit Rule Sub-Agent; Attainment Sub-Agent; Compensation Analyst Assistant | Validates sales credit feeds, attainment context, and exception explanations. |
| CX-AGT-016 | Customer 360 Agent | Executive CX Supervisor | Profile Assembly Sub-Agent; Risk Signal Sub-Agent; Account Executive Assistant | Builds role-aware customer summaries from sales, service, commerce, ERP, and SCM signals. |
| CX-AGT-017 | CX Data Quality Agent | Data Governance Supervisor | Duplicate Detection Sub-Agent; Merge Recommendation Sub-Agent; Data Steward Assistant | Finds duplicate and low-quality CX data and routes stewarded corrections. |
| CX-AGT-018 | Commerce Handoff Agent | CPQ Commerce Supervisor | Cart Context Sub-Agent; Order Handoff Sub-Agent; Commerce Ops Assistant | Moves commerce intent into CPQ/ERP and returns status to digital channels. |
| CX-AGT-019 | Marketing Lead Nurture Agent | Marketing Workspace Supervisor | Engagement Scoring Sub-Agent; Campaign Attribution Sub-Agent; Marketing Assistant | Synchronizes lead nurture signals and recommends campaign-to-sales actions. |
| CX-AGT-020 | CX Integration Reliability Agent | Integration Operations Supervisor | Fault Classifier Sub-Agent; Retry Policy Sub-Agent; Integration Ops Assistant | Monitors OIC faults, recommends fixes, and executes approved low-risk retries. |

## 8. 20 AI Workflows
| ID | AI Workflow | Primary OIC Tools | Automation Result |
|---|---|---|---|
| CX-WF-001 | Lead Intake to Qualified Opportunity | CX-OIC-001, CX-OIC-002 | Lead arrives, enriches, de-duplicates, scores, and converts to opportunity when thresholds are met. |
| CX-WF-002 | Customer Master Stewardship | CX-OIC-002, CX-OIC-017 | Detect duplicate/mismatched customer data, propose steward action, and publish approved corrections. |
| CX-WF-003 | Opportunity Health Review | CX-OIC-001, CX-OIC-016 | Summarize opportunity risks, missing stakeholders, next actions, and customer 360 context. |
| CX-WF-004 | Opportunity to CPQ Quote Draft | CX-OIC-003, CX-OIC-004 | Create a CPQ quote draft from opportunity context, validate configuration, and prepare quote approval evidence. |
| CX-WF-005 | Approved Quote to ERP Order | CX-OIC-005, CX-OIC-006 | Convert approved quote to order, monitor fulfillment, and update CX users with status. |
| CX-WF-006 | Order and Invoice Answering | CX-OIC-006, CX-OIC-016 | Answer account-team questions about order, shipment, invoice, and collections status with evidence. |
| CX-WF-007 | Omnichannel Service Intake | CX-OIC-007, CX-OIC-013 | Create service requests from digital channels, classify priority, and decide self-service deflection vs escalation. |
| CX-WF-008 | Knowledge-Assisted Resolution | CX-OIC-008, CX-OIC-007 | Retrieve knowledge, draft a service response, and recommend resolution steps for human review. |
| CX-WF-009 | Entitlement-Aware Case Routing | CX-OIC-009, CX-OIC-007 | Validate coverage and SLA, determine billable routing, and update service request instructions. |
| CX-WF-010 | Service to Field Dispatch | CX-OIC-010, CX-OIC-011 | Convert service request to field appointment, validate parts availability, and manage dispatch exceptions. |
| CX-WF-011 | Field Visit Completion to Resolution | CX-OIC-010, CX-OIC-008 | Capture technician notes, summarize work performed, and update SR resolution and knowledge candidates. |
| CX-WF-012 | Subscription Activation and Renewal | CX-OIC-012, CX-OIC-009 | Activate subscriptions, update entitlements, assess renewal readiness, and trigger renewal actions. |
| CX-WF-013 | Self-Service Case Deflection | CX-OIC-013, CX-OIC-008 | Answer portal/chat requests when confidence and policy allow; otherwise create SR with full context. |
| CX-WF-014 | Partner Deal Registration | CX-OIC-014, CX-OIC-001 | Check channel conflict, register partner deal, and synchronize opportunity ownership. |
| CX-WF-015 | Sales Credit and Incentive Exception Review | CX-OIC-015, CX-OIC-006 | Validate crediting records against bookings/invoices and route exceptions with explanation. |
| CX-WF-016 | Customer 360 Briefing | CX-OIC-016, CX-OIC-006 | Generate account, service, order, subscription, and risk summaries for sellers and executives. |
| CX-WF-017 | Data Quality Remediation | CX-OIC-017, CX-OIC-002 | Prioritize duplicates, propose merges, obtain approval, and synchronize golden records. |
| CX-WF-018 | Commerce to Quote or Order | CX-OIC-018, CX-OIC-003 | Handoff commerce cart/customer context to CPQ or ERP and return quote/order status. |
| CX-WF-019 | Campaign Response to Sales Action | CX-OIC-019, CX-OIC-001 | Move campaign responses into Sales, update attribution, and recommend rep follow-up. |
| CX-WF-020 | CX Integration Fault Recovery | CX-OIC-020 | Classify OIC failure, retrieve prior fixes, request approval when needed, and retry/reprocess safely. |

## 9. Implementation Phases
### Phase 0 - Mobilize and Confirm Scope
Confirm CX modules, integrations, environments, security model, owners, and success metrics. Finalize naming standards and delivery repository structure.
### Phase 1 - Discovery and Metadata Baseline
Extract current OIC integrations, Fusion REST/SOAP endpoints, CX objects, business events, mappings, error history, and runbooks. Build the first knowledge graph and RAG corpus.
### Phase 2 - Foundation Runtime
Implement the CX automation wrapper endpoint, request schema, correlation IDs, policy evaluation, approval queue, observability event model, and non-production OIC project/package.
### Phase 3 - Integration Build Wave 1
Build and test CX-OIC-001 through CX-OIC-006 for sales, account, CPQ, quote-to-order, and visibility capabilities.
### Phase 4 - Service and Field Build Wave 2
Build CX-OIC-007 through CX-OIC-013 for service intake, knowledge, entitlement, field dispatch, parts, subscription, and digital service flows.
### Phase 5 - Channel, Data, and Reliability Wave 3
Build CX-OIC-014 through CX-OIC-020 for PRM, incentives, customer 360, data quality, commerce, marketing, and fault remediation.
### Phase 6 - Agent and Assistant Enablement
Configure 20 agents, supervisor workspaces, sub-agents, assistants, prompts, tools, RAG bindings, guardrails, and approval policies.
### Phase 7 - Workflow Orchestration
Implement 20 AI workflows with dry-run, suggest-action, submit-with-approval, and low-risk auto-execution modes.
### Phase 8 - Test, Evaluation, and Release
Run contract tests, regression tests, agent evaluation sets, security review, performance tests, quarterly-update checks, and go-live readiness.
### Phase 9 - Operate and Optimize
Run weekly quality reviews, monthly governance boards, fault trend analysis, prompt/tool tuning, RAG refresh, and backlog grooming.
## 10. Repository Deliverables
- `docs/Oracle_CX_OIC_AI_Automation_Implementation_Plan.md` and `.docx` for stakeholder review.
- `config/cx_oic_ai_automation_catalog.json` for the 20 integrations, agents, workflows, assistants, risk levels, and routing metadata.
- `config/prompt_templates/CX_*` prompt templates for the 20 agents and supervisor routers.
- `integrations/exports/cx/` for OIC `.iar` and package exports after build.
- `tests/payloads/CX_*` request samples and expected-response fixtures.
- `rag/corpus/cx/` and `kg/data/cx/` for implementation notes, mappings, release notes, fault history, and service/sales runbooks.
- `reports/output/cx/` for release readiness, test evidence, and monthly governance reporting.
## 11. Testing and Acceptance Criteria
- Each OIC integration has a contract test, negative test, idempotency test, retry/replay test, and security test.
- Each AI agent has at least 20 evaluation cases: 10 normal, 5 exception, 3 security/authorization, and 2 low-confidence escalation cases.
- Each workflow supports dry-run evidence before write actions are enabled.
- All production-changing workflows require human approval unless explicitly categorized as pre-approved low-risk automation.
- Observability must show request ID, conversation ID, agent, tool calls, OIC instance ID, business object ID, policy decision, approval ID, latency, and final status.
- Quarterly update readiness must include CX REST/API regression, event contract checks, OIC adapter validation, prompt/RAG regression, and workflow smoke tests.
## 12. Security, Data, and Governance
- Use least-privilege service accounts, OAuth/OCI IAM where applicable, encrypted connections, and secret rotation.
- Prevent sensitive data leakage by masking PII in logs and limiting RAG retrieval by role and business context.
- Use canonical payloads for customer, lead, opportunity, quote, order, service request, asset, entitlement, subscription, and activity records.
- Maintain decision logs for architecture choices, mapping exceptions, prompt changes, policy overrides, and production remediations.
- Enforce approval workflows for destructive, financial, customer-master, or customer-communication actions.
## 13. Risks and Mitigations
| Risk | Mitigation |
|---|---|
| Over-automation of customer-facing decisions | Keep customer communications and billing-impacting changes in draft or submit-with-approval mode until evaluation proves stable. |
| Inconsistent customer data across Sales, Service, CDM, and ERP | Implement customer stewardship, duplicate detection, survivorship rules, and role-aware customer 360 payloads early. |
| Brittle integration mappings | Use canonical payloads, versioned schemas, idempotency keys, business identifiers, and mapping tests. |
| Quarterly Oracle update impact | Run release readiness checks against REST resources, adapters, business events, prompts, workflows, and test payloads. |
| Agent hallucination or unsupported action | Require evidence citations, confidence thresholds, tool-result grounding, and escalation for low-confidence outputs. |
| Production retry causing duplicate updates | Use idempotency controls, replay policies, approval gates, and correlation IDs before any retry/reprocess action. |

## 14. Initial Milestones
| Milestone | Target Output |
|---|---|
| M1 - CX automation blueprint approved | Approved 20 integration, 20 agent, and 20 workflow scope with owners and priority. |
| M2 - Foundation runtime live in non-production | Wrapper endpoint, governance, approvals, RAG/KG baseline, observability, and first supervisor router. |
| M3 - Sales/CPQ wave complete | CX-OIC-001 through CX-OIC-006 and CX-AGT-001 through CX-AGT-006 tested in dry-run/suggest mode. |
| M4 - Service/Field wave complete | CX-OIC-007 through CX-OIC-013 and related workflows tested with service and field scenarios. |
| M5 - Data/channel/reliability wave complete | CX-OIC-014 through CX-OIC-020 tested with stewardship, commerce, marketing, and OIC fault recovery scenarios. |
| M6 - Controlled pilot | Selected agents enabled for pilot users with approvals and daily quality review. |
| M7 - Production readiness | Go/no-go pack with test evidence, security review, runbooks, support model, rollback, and adoption metrics. |

## 15. Sources Reviewed
- Attached Word document: /Users/josekurian/AIJobsEngine/jobs/Oracle_Fusion_CX_Technical_Architect_Interview_Preparation.docx
- AIOICEngine Fusion Applications Expansion Plan: docs/AIOICEngine_Fusion_Applications_Expansion_Implementation_Plan.md
- AIOICEngine Fusion Frontend Module Agent Workflow Catalog: docs/Fusion_Applications_Frontend_Module_Agent_Workflow_Catalog.md
- Oracle Integration Agentic AI documentation: https://docs.oracle.com/en/cloud/paas/application-integration/aiagents/welcome-agentic-ai.html
- Oracle REST API for Sales and Fusion Service in Oracle Fusion Cloud CX: https://docs.oracle.com/en/cloud/saas/sales/faaps/index.html
- Oracle Fusion Field Service documentation: https://docs.oracle.com/en/cloud/saas/field-service/
- Oracle Commerce documentation: https://docs.oracle.com/en/cloud/saas/cx-commerce/
