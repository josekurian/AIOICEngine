# Oracle CX Phase 6 Agent Enablement Seed

Phase 6 configures 20 CX agents with supervisor workspaces, sub-agents, assistants, prompt templates, tool bindings, RAG collections, knowledge graph scopes, and guardrails.

## Agents
- CX-AGT-001 Lead Qualification Agent: workflow CX-WF-001, supervisor Sales Workspace Supervisor, assistant Sales Rep Assistant, tools CXLeadCaptureAndEnrichmentTool, CXAccountContactMasterSyncTool.
- CX-AGT-002 Account Contact Steward Agent: workflow CX-WF-002, supervisor Data Governance Supervisor, assistant Data Steward Assistant, tools CXAccountContactMasterSyncTool, CXDataQualityDuplicateResolutionTool.
- CX-AGT-003 Opportunity Architect Agent: workflow CX-WF-003, supervisor Sales Workspace Supervisor, assistant Sales Manager Assistant, tools CXLeadCaptureAndEnrichmentTool, CXCustomer360AggregationTool.
- CX-AGT-004 CPQ Quote Builder Agent: workflow CX-WF-004, supervisor CPQ Commerce Supervisor, assistant CPQ Specialist Assistant, tools CXOpportunityToCPQQuoteTool, CXCPQApprovalDocumentTool.
- CX-AGT-005 Quote to Order Agent: workflow CX-WF-005, supervisor CPQ Commerce Supervisor, assistant Order Desk Assistant, tools CXQuoteToERPOrderTool, CXOrderShipmentInvoiceVisibilityTool.
- CX-AGT-006 Order Visibility Agent: workflow CX-WF-006, supervisor CX Operations Supervisor, assistant Account Team Assistant, tools CXOrderShipmentInvoiceVisibilityTool, CXCustomer360AggregationTool.
- CX-AGT-007 Service Intake Agent: workflow CX-WF-007, supervisor Service Workspace Supervisor, assistant Service Rep Assistant, tools CXServiceRequestIntakeClassificationTool, CXDigitalCustomerServiceDeflectionTool.
- CX-AGT-008 Knowledge Resolution Agent: workflow CX-WF-008, supervisor Service Workspace Supervisor, assistant Service Rep Assistant, tools CXKnowledgeRecommendationResponseTool, CXServiceRequestIntakeClassificationTool.
- CX-AGT-009 Entitlement Validation Agent: workflow CX-WF-009, supervisor Service Workspace Supervisor, assistant Entitlement Assistant, tools CXEntitlementWarrantyVerificationTool, CXServiceRequestIntakeClassificationTool.
- CX-AGT-010 Field Dispatch Agent: workflow CX-WF-010, supervisor Field Service Supervisor, assistant Dispatcher Assistant, tools CXFieldServiceDispatchSyncTool, CXPartsAvailabilityReservationTool.
- CX-AGT-011 Service Parts Agent: workflow CX-WF-011, supervisor Field Service Supervisor, assistant Parts Coordinator Assistant, tools CXFieldServiceDispatchSyncTool, CXKnowledgeRecommendationResponseTool.
- CX-AGT-012 Subscription Renewal Agent: workflow CX-WF-012, supervisor Subscription Supervisor, assistant Renewal Assistant, tools CXSubscriptionActivationRenewalTool, CXEntitlementWarrantyVerificationTool.
- CX-AGT-013 Digital Customer Service Agent: workflow CX-WF-013, supervisor Service Workspace Supervisor, assistant Customer Self-Service Assistant, tools CXDigitalCustomerServiceDeflectionTool, CXKnowledgeRecommendationResponseTool.
- CX-AGT-014 Partner Deal Agent: workflow CX-WF-014, supervisor Partner Workspace Supervisor, assistant Partner Manager Assistant, tools CXPartnerDealRegistrationPRMSyncTool, CXLeadCaptureAndEnrichmentTool.
- CX-AGT-015 Incentive Credit Agent: workflow CX-WF-015, supervisor Sales Performance Supervisor, assistant Compensation Analyst Assistant, tools CXIncentiveCompensationCreditFeedTool, CXOrderShipmentInvoiceVisibilityTool.
- CX-AGT-016 Customer 360 Agent: workflow CX-WF-016, supervisor Executive CX Supervisor, assistant Account Executive Assistant, tools CXCustomer360AggregationTool, CXOrderShipmentInvoiceVisibilityTool.
- CX-AGT-017 CX Data Quality Agent: workflow CX-WF-017, supervisor Data Governance Supervisor, assistant Data Steward Assistant, tools CXDataQualityDuplicateResolutionTool, CXAccountContactMasterSyncTool.
- CX-AGT-018 Commerce Handoff Agent: workflow CX-WF-018, supervisor CPQ Commerce Supervisor, assistant Commerce Ops Assistant, tools CXCommerceCartQuoteOrderHandoffTool, CXOpportunityToCPQQuoteTool.
- CX-AGT-019 Marketing Lead Nurture Agent: workflow CX-WF-019, supervisor Marketing Workspace Supervisor, assistant Marketing Assistant, tools CXMarketingNurtureCampaignFeedbackTool, CXLeadCaptureAndEnrichmentTool.
- CX-AGT-020 CX Integration Reliability Agent: workflow CX-WF-020, supervisor Integration Operations Supervisor, assistant Integration Ops Assistant, tools CXOICFaultMonitoringRemediationTool.
