# Oracle CX Phase 1 Discovery Baseline

This corpus seed summarizes the Oracle CX OIC AI automation baseline for RAG and implementation review.

## Scope

- 20 OIC integrations for lead-to-quote, quote-to-order, service-to-resolution, field service, customer 360, commerce, marketing, and OIC reliability.
- 20 AI agents with supervisor workspaces, sub-agents, and assistants.
- 20 AI workflows that run in ANALYZE_ONLY mode until controls and approvals are implemented.

## Key Controls

- Use canonical payloads, business identifiers, correlation IDs, global fault handling, and idempotent replay.
- Require human approval for customer merges, order creation, quote submission, entitlement overrides, billing-impacting changes, incentive adjustments, and production retries.
- Ground agent responses in retrieved records, tool results, policy decisions, and observability evidence.

## Integrations
- CX-OIC-001 Lead Capture and Enrichment: Normalize inbound leads, enrich account/contact data, score lead quality, and create/update Oracle Sales leads with replayable fault handling.
- CX-OIC-002 Account and Contact Master Sync: Maintain governed account/contact synchronization, duplicate prevention, survivorship rules, and customer identifier alignment.
- CX-OIC-003 Opportunity to CPQ Quote: Create CPQ quotes from qualified opportunities, preserve sales context, and return quote identifiers/status to Sales.
- CX-OIC-004 CPQ Approval and Document Generation: Route approval events, generate controlled quote documents, attach outputs, and expose approval status to Sales.
- CX-OIC-005 Quote to ERP Order: Convert approved quotes to ERP sales orders using validated mappings, idempotency keys, and business error replay.
- CX-OIC-006 Order, Shipment, Invoice Visibility: Publish order status, shipment milestones, invoice summaries, and collections indicators back to CX workspaces.
- CX-OIC-007 Service Request Intake and Classification: Create service requests, classify issue type/severity, assign queue, and attach AI-generated intake summaries.
- CX-OIC-008 Knowledge Recommendation and Response Drafting: Retrieve relevant articles, propose resolution steps, draft responses, and record evidence for human review.
- CX-OIC-009 Entitlement and Warranty Verification: Validate entitlements, warranty coverage, service-level commitments, and billable/non-billable routing.
- CX-OIC-010 Field Service Dispatch and Work Order Sync: Create/update field activities, synchronize appointments, capture technician notes, and update service request resolution status.
- CX-OIC-011 Parts Availability and Reservation: Check parts availability, reserve or request parts, and update field dispatch plans with fulfillment exceptions.
- CX-OIC-012 Subscription Activation and Renewal: Activate subscriptions, synchronize renewals, expose renewal risk, and trigger service entitlement updates.
- CX-OIC-013 Digital Customer Service Deflection: Answer low-risk customer questions, deflect cases when confidence is high, and create SRs with context when escalation is needed.
- CX-OIC-014 Partner Deal Registration and PRM Sync: Validate partner deal registration, prevent conflicts, and synchronize opportunity ownership/status.
- CX-OIC-015 Incentive Compensation Credit Feed: Feed attainment, bookings, revenue, and crediting data into compensation workflows with audit traceability.
- CX-OIC-016 Customer 360 Aggregation: Build a trusted customer 360 payload for agents and workspaces with role-aware data exposure.
- CX-OIC-017 CX Data Quality and Duplicate Resolution: Detect duplicates, propose merges, route stewardship approvals, and publish corrected records.
- CX-OIC-018 Commerce Cart, Quote, and Order Handoff: Convert commerce intent into CPQ quotes or ERP orders and return order/fulfillment status to commerce channels.
- CX-OIC-019 Marketing Nurture and Campaign Feedback: Synchronize campaign responses, lead status, opportunity attribution, and AI lead-quality feedback.
- CX-OIC-020 CX OIC Fault Monitoring and Remediation: Classify CX integration faults, retrieve similar incidents, recommend remediation, and auto-retry approved low-risk failures.

## Agents
- CX-AGT-001 Lead Qualification Agent: Scores leads, checks duplicates, and proposes next-best action for sales users.
- CX-AGT-002 Account Contact Steward Agent: Keeps account/contact records clean across Sales, Service, CDM, and ERP.
- CX-AGT-003 Opportunity Architect Agent: Summarizes opportunity state, risks, missing data, and quote readiness.
- CX-AGT-004 CPQ Quote Builder Agent: Builds quote drafts, validates configuration/pricing, and prepares approval evidence.
- CX-AGT-005 Quote to Order Agent: Prepares approved quotes for ERP order creation and monitors order handoff.
- CX-AGT-006 Order Visibility Agent: Explains order, shipment, invoice, and collections status inside CX.
- CX-AGT-007 Service Intake Agent: Creates and routes service requests from portal, email, chat, and manual intake.
- CX-AGT-008 Knowledge Resolution Agent: Finds articles, drafts responses, and recommends resolution actions with citations.
- CX-AGT-009 Entitlement Validation Agent: Checks warranty, subscription, SLA, and billable-service eligibility.
- CX-AGT-010 Field Dispatch Agent: Coordinates service requests, field appointments, technician notes, and dispatch exceptions.
- CX-AGT-011 Service Parts Agent: Checks parts availability, reservations, substitutes, and parts-related dispatch blockers.
- CX-AGT-012 Subscription Renewal Agent: Tracks activation, renewal readiness, churn risk, and service entitlement updates.
- CX-AGT-013 Digital Customer Service Agent: Answers low-risk customer questions and escalates with context when needed.
- CX-AGT-014 Partner Deal Agent: Validates partner registrations, conflict checks, and channel opportunity routing.
- CX-AGT-015 Incentive Credit Agent: Validates sales credit feeds, attainment context, and exception explanations.
- CX-AGT-016 Customer 360 Agent: Builds role-aware customer summaries from sales, service, commerce, ERP, and SCM signals.
- CX-AGT-017 CX Data Quality Agent: Finds duplicate and low-quality CX data and routes stewarded corrections.
- CX-AGT-018 Commerce Handoff Agent: Moves commerce intent into CPQ/ERP and returns status to digital channels.
- CX-AGT-019 Marketing Lead Nurture Agent: Synchronizes lead nurture signals and recommends campaign-to-sales actions.
- CX-AGT-020 CX Integration Reliability Agent: Monitors OIC faults, recommends fixes, and executes approved low-risk retries.

## Workflows
- CX-WF-001 Lead Intake to Qualified Opportunity: Lead arrives, enriches, de-duplicates, scores, and converts to opportunity when thresholds are met.
- CX-WF-002 Customer Master Stewardship: Detect duplicate/mismatched customer data, propose steward action, and publish approved corrections.
- CX-WF-003 Opportunity Health Review: Summarize opportunity risks, missing stakeholders, next actions, and customer 360 context.
- CX-WF-004 Opportunity to CPQ Quote Draft: Create a CPQ quote draft from opportunity context, validate configuration, and prepare quote approval evidence.
- CX-WF-005 Approved Quote to ERP Order: Convert approved quote to order, monitor fulfillment, and update CX users with status.
- CX-WF-006 Order and Invoice Answering: Answer account-team questions about order, shipment, invoice, and collections status with evidence.
- CX-WF-007 Omnichannel Service Intake: Create service requests from digital channels, classify priority, and decide self-service deflection vs escalation.
- CX-WF-008 Knowledge-Assisted Resolution: Retrieve knowledge, draft a service response, and recommend resolution steps for human review.
- CX-WF-009 Entitlement-Aware Case Routing: Validate coverage and SLA, determine billable routing, and update service request instructions.
- CX-WF-010 Service to Field Dispatch: Convert service request to field appointment, validate parts availability, and manage dispatch exceptions.
- CX-WF-011 Field Visit Completion to Resolution: Capture technician notes, summarize work performed, and update SR resolution and knowledge candidates.
- CX-WF-012 Subscription Activation and Renewal: Activate subscriptions, update entitlements, assess renewal readiness, and trigger renewal actions.
- CX-WF-013 Self-Service Case Deflection: Answer portal/chat requests when confidence and policy allow; otherwise create SR with full context.
- CX-WF-014 Partner Deal Registration: Check channel conflict, register partner deal, and synchronize opportunity ownership.
- CX-WF-015 Sales Credit and Incentive Exception Review: Validate crediting records against bookings/invoices and route exceptions with explanation.
- CX-WF-016 Customer 360 Briefing: Generate account, service, order, subscription, and risk summaries for sellers and executives.
- CX-WF-017 Data Quality Remediation: Prioritize duplicates, propose merges, obtain approval, and synchronize golden records.
- CX-WF-018 Commerce to Quote or Order: Handoff commerce cart/customer context to CPQ or ERP and return quote/order status.
- CX-WF-019 Campaign Response to Sales Action: Move campaign responses into Sales, update attribution, and recommend rep follow-up.
- CX-WF-020 CX Integration Fault Recovery: Classify OIC failure, retrieve prior fixes, request approval when needed, and retry/reprocess safely.
