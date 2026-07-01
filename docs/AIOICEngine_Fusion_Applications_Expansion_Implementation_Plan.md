# AIOICEngine Fusion Applications Expansion Implementation Plan

**Project:** AIOICEngine Fusion Applications Expansion  
**Target install path:** `/Users/josekurian/AIOICEngine`  
**Scope:** Expand the existing HCM-focused AIOICEngine model to all major Oracle Fusion Applications: ERP, EPM, SCM, HCM, CX, and suite-wide common services.  
**Source reviewed:** Oracle Fusion Cloud Applications Suite Solution Overview PDF, plus the existing AIOICEngine HCM implementation pattern.

## 1. Executive Summary

AIOICEngine already provides a strong automation model for HCM: module-level folders, AI agents, prompt templates, RAG queries, knowledge-graph mappings, OIC tool manifests, test payloads, OpenAPI definitions, Postman collections, governance, approvals, observability, and mock testing.

This expansion applies the same model across the Fusion Applications Suite. The initial implementation catalog scaffolds **119 Fusion module areas** across ERP, EPM, SCM, HCM, CX, and suite-wide shared services.

## 2. Application Coverage

| Application | Module Count | Expansion Intent |
|---|---:|---|
| ERP | 23 | Oracle Fusion Cloud ERP, Finance and Accounting, Project Management, Risk Management, and related self-service/add-on capabilities. |
| EPM | 7 | Oracle Fusion Cloud Enterprise Performance Management for planning, close, consolidation, reconciliation, reporting, and profitability. |
| SCM | 24 | Oracle Fusion Cloud Supply Chain and Manufacturing capabilities across planning, procurement, order management, product lifecycle management, and execution. |
| HCM | 35 | Existing AIOICEngine HCM scope retained and normalized to Oracle Fusion Suite HCM base and add-on capabilities. |
| CX | 20 | Oracle Fusion Cloud Customer Experience across sales, CPQ, service, field service, knowledge, and CX add-ons. |
| Common | 10 | Suite-wide shared services and enterprise patterns used by all application areas. |

## 3. Standard Capability Pattern for Every Fusion Module

Every module receives the same baseline implementation pattern that was proven in the HCM extension:

1. **Module AI Agent** — a domain agent that validates requests, selects tools, invokes OIC integrations, and returns structured output.
2. **Prompt Templates** — system prompt, business validation prompt, troubleshooting prompt, and executive summary prompt.
3. **RAG Query Pack** — module-specific queries against Oracle docs, internal runbooks, implementation notes, and policy documents.
4. **Knowledge Graph Mapping** — core entities, relationships, and cross-application dependencies.
5. **OIC Tool Manifest** — REST, SOAP, Fusion SaaS adapter, BIP, HDL/FBDI, file/SFTP, and event tool contracts as applicable.
6. **Integration Blueprints** — inbound, outbound, synchronization, exception repair, and reporting patterns.
7. **Governance Policies** — RBAC, SoD, audit, data masking, approval thresholds, and write-back guardrails.
8. **Mock Tests** — sample request, sample response, cURL/Postman test, and smoke-test support.
9. **OpenAPI and Postman** — generated API contract and test collection for the module endpoint.
10. **Observability** — run tracking, SLA, exception category, root cause, retry status, approval status, and executive summary.

## 4. Target Directory Structure

```text
/Users/josekurian/AIOICEngine
├── FusionApplications
│   ├── ERP
│   ├── EPM
│   ├── SCM
│   ├── HCM
│   ├── CX
│   └── Common
├── config
├── docs
├── openapi
├── postman
├── scripts
├── tests
├── Frontend
├── governance
├── observability
└── release
```

## 5. Shared API Model

```http
GET  /health
GET  /fusion/apps
GET  /fusion/modules
GET  /fusion/modules/{{application}}
POST /agent/fusion/{{application}}/{{module}}/run
POST /fusion/{{application}}/{{module}}/validate
POST /fusion/{{application}}/{{module}}/rag-query
POST /fusion/{{application}}/{{module}}/kg-search
POST /fusion/{{application}}/{{module}}/oic-tool/invoke
POST /fusion/regression/run-all
```

## 6. Implementation Phases

### Phase 1 — Catalog and Scaffold
- Build the full Fusion Applications catalog.
- Generate module directories, READMEs, agent manifests, prompt templates, RAG queries, KG mappings, OIC manifests, and sample tests.
- Update AIOICEngine navigation so every application and module appears in the UI.

### Phase 2 — Mock Runtime and API Testing
- Implement the mock Fusion module API server.
- Generate Swagger/OpenAPI and Postman collections.
- Enable frontend test console for every module.
- Add run-all regression tests by application family.

### Phase 3 — OIC/Fusion Adapter Real Integration
- Replace mock tool manifests with real Fusion SaaS Adapter/OIC integration contracts.
- Add module-specific REST/SOAP/FBDI/BIP/HDL interfaces.
- Configure OAuth, Fusion roles, service accounts, and environment secrets.

### Phase 4 — RAG and Knowledge Graph
- Ingest Oracle implementation docs, runbooks, BIP/OTBI specs, OIC integration specs, mapping docs, error logs, and policy documents.
- Populate module KG entities and relationships.
- Add cross-application relationship paths such as Hire-to-Payroll, Procure-to-Pay, Order-to-Cash, Project-to-Cash, Forecast-to-Plan, and Service-to-Resolution.

### Phase 5 — Governance, Observability, and Production Readiness
- Add approval thresholds per module.
- Add SoD/RBAC gates for write-back actions.
- Add run history, exception classification, root-cause summaries, and executive dashboards.
- Package real OIC `.iar` and `.par` exports after implementation.

## 7. Cross-Application Process Coverage

| Process | Applications | Automation Target |
|---|---|---|
| Procure-to-Pay | ERP + SCM Procurement + Supplier Management | requisition, PO, supplier, invoice, payment, exceptions |
| Order-to-Cash | CX + SCM Order Management + ERP Receivables | quote, order, promise, ship, invoice, collect |
| Hire-to-Payroll | HCM + ERP + Payroll + Security | hire, roles, payroll setup, bank/tax, first pay validation |
| Project-to-Cash | ERP Projects + HCM Resources + Receivables | plan, resource, cost, billing, revenue, collection |
| Forecast-to-Plan | SCM Planning + EPM Planning + ERP | demand, supply, sales forecast, budget, scenario planning |
| Service-to-Resolution | CX Service + Field Service + SCM Inventory | case, knowledge, dispatch, parts, resolution, feedback |
| Record-to-Report | ERP Financials + EPM + Risk | journal, close, reconciliation, consolidation, reporting |
| Issue-to-Corrective Action | SCM Quality + Maintenance + H&S | quality issue, work order, safety incident, RCA, CAPA |

## 8. Definition of Done

- All cataloged modules are visible in the AIOICEngine frontend.
- Each module has an agent manifest, prompt template, RAG queries, KG mapping, OIC tool manifest, and test payload.
- Swagger/OpenAPI includes all shared endpoint patterns.
- Postman collection includes representative calls for each application family.
- Mock server returns valid responses for app, module, run, validate, RAG, KG, and OIC tool endpoints.
- Smoke tests pass locally.
- Existing HCM functionality remains intact.

## 9. Module Catalog

## ERP — Oracle Fusion Cloud ERP, Finance and Accounting, Project Management, Risk Management, and related self-service/add-on capabilities.

### Financial Management
- **Accounting** — agent `ERP_ACCOUNTING_AGENT`, endpoint `/agent/fusion/erp/accounting/run`
- **Accounts Payable** — agent `ERP_ACCOUNTS_PAYABLE_AGENT`, endpoint `/agent/fusion/erp/accounts_payable/run`
- **Receivables and Advanced Collections** — agent `ERP_RECEIVABLES_AND_ADVANCED_COLLECTIONS_AGENT`, endpoint `/agent/fusion/erp/receivables_and_advanced_collections/run`
- **Expense Management** — agent `ERP_EXPENSE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/expense_management/run`
- **Cash Management** — agent `ERP_CASH_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/cash_management/run`
- **Revenue Management** — agent `ERP_REVENUE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/revenue_management/run`
- **Joint Venture Management** — agent `ERP_JOINT_VENTURE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/joint_venture_management/run`
- **Asset and Lease Management** — agent `ERP_ASSET_AND_LEASE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/asset_and_lease_management/run`
- **Management and Statutory Reporting** — agent `ERP_MANAGEMENT_AND_STATUTORY_REPORTING_AGENT`, endpoint `/agent/fusion/erp/management_and_statutory_reporting/run`
### Project Management
- **Plan Schedule and Forecast** — agent `ERP_PLAN_SCHEDULE_AND_FORECAST_AGENT`, endpoint `/agent/fusion/erp/plan_schedule_and_forecast/run`
- **Resource Management** — agent `ERP_RESOURCE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/resource_management/run`
- **Cost Management and Control** — agent `ERP_COST_MANAGEMENT_AND_CONTROL_AGENT`, endpoint `/agent/fusion/erp/cost_management_and_control/run`
- **Billing and Revenue Management** — agent `ERP_BILLING_AND_REVENUE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/billing_and_revenue_management/run`
- **Grant Management** — agent `ERP_GRANT_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/grant_management/run`
- **Program Management** — agent `ERP_PROGRAM_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/program_management/run`
### Risk Management and Compliance
- **Risk Management and Compliance** — agent `ERP_RISK_MANAGEMENT_AND_COMPLIANCE_AGENT`, endpoint `/agent/fusion/erp/risk_management_and_compliance/run`
- **Financial Reporting Compliance** — agent `ERP_FINANCIAL_REPORTING_COMPLIANCE_AGENT`, endpoint `/agent/fusion/erp/financial_reporting_compliance/run`
- **Advanced Financial Controls** — agent `ERP_ADVANCED_FINANCIAL_CONTROLS_AGENT`, endpoint `/agent/fusion/erp/advanced_financial_controls/run`
- **SoD and Access Certification** — agent `ERP_SOD_AND_ACCESS_CERTIFICATION_AGENT`, endpoint `/agent/fusion/erp/sod_and_access_certification/run`
### ERP Add-ons and Self Service
- **Accounting Hub** — agent `ERP_ACCOUNTING_HUB_AGENT`, endpoint `/agent/fusion/erp/accounting_hub/run`
- **Permitting and Licensing** — agent `ERP_PERMITTING_AND_LICENSING_AGENT`, endpoint `/agent/fusion/erp/permitting_and_licensing/run`
- **Student Management** — agent `ERP_STUDENT_MANAGEMENT_AGENT`, endpoint `/agent/fusion/erp/student_management/run`
- **ERP Self-Service** — agent `ERP_ERP_SELF_SERVICE_AGENT`, endpoint `/agent/fusion/erp/erp_self_service/run`

## EPM — Oracle Fusion Cloud Enterprise Performance Management for planning, close, consolidation, reconciliation, reporting, and profitability.

### Enterprise Performance Management
- **Planning** — agent `EPM_PLANNING_AGENT`, endpoint `/agent/fusion/epm/planning/run`
- **Profitability and Cost Management** — agent `EPM_PROFITABILITY_AND_COST_MANAGEMENT_AGENT`, endpoint `/agent/fusion/epm/profitability_and_cost_management/run`
- **Financial Consolidation and Close** — agent `EPM_FINANCIAL_CONSOLIDATION_AND_CLOSE_AGENT`, endpoint `/agent/fusion/epm/financial_consolidation_and_close/run`
- **Account Reconciliation** — agent `EPM_ACCOUNT_RECONCILIATION_AGENT`, endpoint `/agent/fusion/epm/account_reconciliation/run`
- **Tax Reporting** — agent `EPM_TAX_REPORTING_AGENT`, endpoint `/agent/fusion/epm/tax_reporting/run`
- **Narrative Reporting** — agent `EPM_NARRATIVE_REPORTING_AGENT`, endpoint `/agent/fusion/epm/narrative_reporting/run`
- **Freeform** — agent `EPM_FREEFORM_AGENT`, endpoint `/agent/fusion/epm/freeform/run`

## SCM — Oracle Fusion Cloud Supply Chain and Manufacturing capabilities across planning, procurement, order management, product lifecycle management, and execution.

### Supply Chain Planning
- **Supply Planning** — agent `SCM_SUPPLY_PLANNING_AGENT`, endpoint `/agent/fusion/scm/supply_planning/run`
- **Demand Management** — agent `SCM_DEMAND_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/demand_management/run`
- **Sales and Operations Planning** — agent `SCM_SALES_AND_OPERATIONS_PLANNING_AGENT`, endpoint `/agent/fusion/scm/sales_and_operations_planning/run`
- **Supply Chain Collaboration** — agent `SCM_SUPPLY_CHAIN_COLLABORATION_AGENT`, endpoint `/agent/fusion/scm/supply_chain_collaboration/run`
### Procurement
- **Purchasing** — agent `SCM_PURCHASING_AGENT`, endpoint `/agent/fusion/scm/purchasing/run`
- **Procurement Contracts** — agent `SCM_PROCUREMENT_CONTRACTS_AGENT`, endpoint `/agent/fusion/scm/procurement_contracts/run`
- **Self-Service Procurement** — agent `SCM_SELF_SERVICE_PROCUREMENT_AGENT`, endpoint `/agent/fusion/scm/self_service_procurement/run`
- **Sourcing** — agent `SCM_SOURCING_AGENT`, endpoint `/agent/fusion/scm/sourcing/run`
- **Supplier Management** — agent `SCM_SUPPLIER_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/supplier_management/run`
### Order Management
- **Order Management** — agent `SCM_ORDER_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/order_management/run`
- **Global Order Promising** — agent `SCM_GLOBAL_ORDER_PROMISING_AGENT`, endpoint `/agent/fusion/scm/global_order_promising/run`
- **Pricing** — agent `SCM_PRICING_AGENT`, endpoint `/agent/fusion/scm/pricing/run`
- **Enterprise Contracts** — agent `SCM_ENTERPRISE_CONTRACTS_AGENT`, endpoint `/agent/fusion/scm/enterprise_contracts/run`
- **Channel Revenue** — agent `SCM_CHANNEL_REVENUE_AGENT`, endpoint `/agent/fusion/scm/channel_revenue/run`
### Product Lifecycle Management
- **Innovation Management** — agent `SCM_INNOVATION_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/innovation_management/run`
- **Product Development** — agent `SCM_PRODUCT_DEVELOPMENT_AGENT`, endpoint `/agent/fusion/scm/product_development/run`
- **Product Master Data Management** — agent `SCM_PRODUCT_MASTER_DATA_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/product_master_data_management/run`
- **Quality Management** — agent `SCM_QUALITY_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/quality_management/run`
- **Configurator Modeling** — agent `SCM_CONFIGURATOR_MODELING_AGENT`, endpoint `/agent/fusion/scm/configurator_modeling/run`
- **Product Management Reviewer** — agent `SCM_PRODUCT_MANAGEMENT_REVIEWER_AGENT`, endpoint `/agent/fusion/scm/product_management_reviewer/run`
### Supply Chain Execution
- **Manufacturing** — agent `SCM_MANUFACTURING_AGENT`, endpoint `/agent/fusion/scm/manufacturing/run`
- **Maintenance** — agent `SCM_MAINTENANCE_AGENT`, endpoint `/agent/fusion/scm/maintenance/run`
- **Inventory Management** — agent `SCM_INVENTORY_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/inventory_management/run`
- **Advanced Inventory Management** — agent `SCM_ADVANCED_INVENTORY_MANAGEMENT_AGENT`, endpoint `/agent/fusion/scm/advanced_inventory_management/run`

## HCM — Existing AIOICEngine HCM scope retained and normalized to Oracle Fusion Suite HCM base and add-on capabilities.

### Oracle Human Resources
- **Core HR** — agent `HCM_CORE_HR_AGENT`, endpoint `/agent/fusion/hcm/core_hr/run`
- **Workforce Structures** — agent `HCM_WORKFORCE_STRUCTURES_AGENT`, endpoint `/agent/fusion/hcm/workforce_structures/run`
- **Workforce Lifecycle Management** — agent `HCM_WORKFORCE_LIFECYCLE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/hcm/workforce_lifecycle_management/run`
- **Benefits** — agent `HCM_BENEFITS_AGENT`, endpoint `/agent/fusion/hcm/benefits/run`
- **Work Life** — agent `HCM_WORK_LIFE_AGENT`, endpoint `/agent/fusion/hcm/work_life/run`
- **Advanced HCM Controls** — agent `HCM_ADVANCED_HCM_CONTROLS_AGENT`, endpoint `/agent/fusion/hcm/advanced_hcm_controls/run`
- **Security and Role Management** — agent `HCM_SECURITY_AND_ROLE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/hcm/security_and_role_management/run`
- **Reporting and Analytics** — agent `HCM_REPORTING_AND_ANALYTICS_AGENT`, endpoint `/agent/fusion/hcm/reporting_and_analytics/run`
### Oracle Talent Management
- **Dynamic Skills** — agent `HCM_DYNAMIC_SKILLS_AGENT`, endpoint `/agent/fusion/hcm/dynamic_skills/run`
- **Compensation** — agent `HCM_COMPENSATION_AGENT`, endpoint `/agent/fusion/hcm/compensation/run`
- **Workforce Compensation** — agent `HCM_WORKFORCE_COMPENSATION_AGENT`, endpoint `/agent/fusion/hcm/workforce_compensation/run`
- **Recruiting and Recruiting Booster** — agent `HCM_RECRUITING_AND_RECRUITING_BOOSTER_AGENT`, endpoint `/agent/fusion/hcm/recruiting_and_recruiting_booster/run`
- **Learning** — agent `HCM_LEARNING_AGENT`, endpoint `/agent/fusion/hcm/learning/run`
- **Career Development** — agent `HCM_CAREER_DEVELOPMENT_AGENT`, endpoint `/agent/fusion/hcm/career_development/run`
- **Opportunity Marketplace** — agent `HCM_OPPORTUNITY_MARKETPLACE_AGENT`, endpoint `/agent/fusion/hcm/opportunity_marketplace/run`
- **Performance Management** — agent `HCM_PERFORMANCE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/hcm/performance_management/run`
- **Talent Review** — agent `HCM_TALENT_REVIEW_AGENT`, endpoint `/agent/fusion/hcm/talent_review/run`
- **Succession Planning** — agent `HCM_SUCCESSION_PLANNING_AGENT`, endpoint `/agent/fusion/hcm/succession_planning/run`
### Oracle Payroll
- **Payroll Core** — agent `HCM_PAYROLL_CORE_AGENT`, endpoint `/agent/fusion/hcm/payroll_core/run`
- **Payroll Localizations** — agent `HCM_PAYROLL_LOCALIZATIONS_AGENT`, endpoint `/agent/fusion/hcm/payroll_localizations/run`
- **Payroll for Canada China France GCC India Ireland Mexico UK US** — agent `HCM_PAYROLL_FOR_CANADA_CHINA_FRANCE_GCC_INDIA_IRELAND_MEXICO_UK_US_AGENT`, endpoint `/agent/fusion/hcm/payroll_for_canada_china_france_gcc_india_ireland_mexico_uk_us/run`
### Oracle ME
- **Connections** — agent `HCM_CONNECTIONS_AGENT`, endpoint `/agent/fusion/hcm/connections/run`
- **Communicate** — agent `HCM_COMMUNICATE_AGENT`, endpoint `/agent/fusion/hcm/communicate/run`
- **Journeys** — agent `HCM_JOURNEYS_AGENT`, endpoint `/agent/fusion/hcm/journeys/run`
- **HR Help Desk** — agent `HCM_HR_HELP_DESK_AGENT`, endpoint `/agent/fusion/hcm/hr_help_desk/run`
- **Touchpoints** — agent `HCM_TOUCHPOINTS_AGENT`, endpoint `/agent/fusion/hcm/touchpoints/run`
- **Celebrate** — agent `HCM_CELEBRATE_AGENT`, endpoint `/agent/fusion/hcm/celebrate/run`
- **Grow** — agent `HCM_GROW_AGENT`, endpoint `/agent/fusion/hcm/grow/run`
- **Digital Assistant** — agent `HCM_DIGITAL_ASSISTANT_AGENT`, endpoint `/agent/fusion/hcm/digital_assistant/run`
- **Employee Experience ME** — agent `HCM_EMPLOYEE_EXPERIENCE_ME_AGENT`, endpoint `/agent/fusion/hcm/employee_experience_me/run`
### Oracle Workforce Management
- **Absence Management** — agent `HCM_ABSENCE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/hcm/absence_management/run`
- **Time and Labor** — agent `HCM_TIME_AND_LABOR_AGENT`, endpoint `/agent/fusion/hcm/time_and_labor/run`
- **Workforce Scheduling** — agent `HCM_WORKFORCE_SCHEDULING_AGENT`, endpoint `/agent/fusion/hcm/workforce_scheduling/run`
- **Workforce Labor Optimization** — agent `HCM_WORKFORCE_LABOR_OPTIMIZATION_AGENT`, endpoint `/agent/fusion/hcm/workforce_labor_optimization/run`
- **Workforce Health and Safety** — agent `HCM_WORKFORCE_HEALTH_AND_SAFETY_AGENT`, endpoint `/agent/fusion/hcm/workforce_health_and_safety/run`

## CX — Oracle Fusion Cloud Customer Experience across sales, CPQ, service, field service, knowledge, and CX add-ons.

### Sales
- **Sales Force Automation** — agent `CX_SALES_FORCE_AUTOMATION_AGENT`, endpoint `/agent/fusion/cx/sales_force_automation/run`
- **Configure Price Quote CPQ** — agent `CX_CONFIGURE_PRICE_QUOTE_CPQ_AGENT`, endpoint `/agent/fusion/cx/configure_price_quote_cpq/run`
- **Sales Intelligence** — agent `CX_SALES_INTELLIGENCE_AGENT`, endpoint `/agent/fusion/cx/sales_intelligence/run`
- **Sales Performance Management** — agent `CX_SALES_PERFORMANCE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/cx/sales_performance_management/run`
- **Partner Relationship Management for Channel Manager** — agent `CX_PARTNER_RELATIONSHIP_MANAGEMENT_FOR_CHANNEL_MANAGER_AGENT`, endpoint `/agent/fusion/cx/partner_relationship_management_for_channel_manager/run`
- **Partner Relationship Management for Partners** — agent `CX_PARTNER_RELATIONSHIP_MANAGEMENT_FOR_PARTNERS_AGENT`, endpoint `/agent/fusion/cx/partner_relationship_management_for_partners/run`
- **Sales Data Quality** — agent `CX_SALES_DATA_QUALITY_AGENT`, endpoint `/agent/fusion/cx/sales_data_quality/run`
- **Incentive Compensation** — agent `CX_INCENTIVE_COMPENSATION_AGENT`, endpoint `/agent/fusion/cx/incentive_compensation/run`
- **Subscription Management** — agent `CX_SUBSCRIPTION_MANAGEMENT_AGENT`, endpoint `/agent/fusion/cx/subscription_management/run`
- **CPQ Channel User** — agent `CX_CPQ_CHANNEL_USER_AGENT`, endpoint `/agent/fusion/cx/cpq_channel_user/run`
- **CPQ External API Access** — agent `CX_CPQ_EXTERNAL_API_ACCESS_AGENT`, endpoint `/agent/fusion/cx/cpq_external_api_access/run`
- **CPQ Connector for Salesforce** — agent `CX_CPQ_CONNECTOR_FOR_SALESFORCE_AGENT`, endpoint `/agent/fusion/cx/cpq_connector_for_salesforce/run`
- **Commerce for CPQ** — agent `CX_COMMERCE_FOR_CPQ_AGENT`, endpoint `/agent/fusion/cx/commerce_for_cpq/run`
### Service
- **Service Center** — agent `CX_SERVICE_CENTER_AGENT`, endpoint `/agent/fusion/cx/service_center/run`
- **Knowledge Management** — agent `CX_KNOWLEDGE_MANAGEMENT_AGENT`, endpoint `/agent/fusion/cx/knowledge_management/run`
- **Field Service** — agent `CX_FIELD_SERVICE_AGENT`, endpoint `/agent/fusion/cx/field_service/run`
- **Digital Customer Service** — agent `CX_DIGITAL_CUSTOMER_SERVICE_AGENT`, endpoint `/agent/fusion/cx/digital_customer_service/run`
- **Service Data Quality** — agent `CX_SERVICE_DATA_QUALITY_AGENT`, endpoint `/agent/fusion/cx/service_data_quality/run`
### Utilities Industry CX
- **Utilities Sales** — agent `CX_UTILITIES_SALES_AGENT`, endpoint `/agent/fusion/cx/utilities_sales/run`
- **Utilities Agent Service** — agent `CX_UTILITIES_AGENT_SERVICE_AGENT`, endpoint `/agent/fusion/cx/utilities_agent_service/run`

## Common — Suite-wide shared services and enterprise patterns used by all application areas.

### Suite Shared Services
- **Document Recognition** — agent `Common_DOCUMENT_RECOGNITION_AGENT`, endpoint `/agent/fusion/common/document_recognition/run`
- **Fusion Analytics** — agent `Common_FUSION_ANALYTICS_AGENT`, endpoint `/agent/fusion/common/fusion_analytics/run`
- **AI Agent Studio** — agent `Common_AI_AGENT_STUDIO_AGENT`, endpoint `/agent/fusion/common/ai_agent_studio/run`
- **Digital Assistant** — agent `Common_DIGITAL_ASSISTANT_AGENT`, endpoint `/agent/fusion/common/digital_assistant/run`
- **OIC Integration Governance** — agent `Common_OIC_INTEGRATION_GOVERNANCE_AGENT`, endpoint `/agent/fusion/common/oic_integration_governance/run`
- **Knowledge Base RAG** — agent `Common_KNOWLEDGE_BASE_RAG_AGENT`, endpoint `/agent/fusion/common/knowledge_base_rag/run`
- **MCP Gateway** — agent `Common_MCP_GATEWAY_AGENT`, endpoint `/agent/fusion/common/mcp_gateway/run`
- **Human in the Loop Approvals** — agent `Common_HUMAN_IN_THE_LOOP_APPROVALS_AGENT`, endpoint `/agent/fusion/common/human_in_the_loop_approvals/run`
- **Observability and Root Cause** — agent `Common_OBSERVABILITY_AND_ROOT_CAUSE_AGENT`, endpoint `/agent/fusion/common/observability_and_root_cause/run`
- **Data Security and Audit** — agent `Common_DATA_SECURITY_AND_AUDIT_AGENT`, endpoint `/agent/fusion/common/data_security_and_audit/run`
