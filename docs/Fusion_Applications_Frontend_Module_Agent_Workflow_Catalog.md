# Fusion Applications Module, Agent, and Workflow Catalog

## Cross-Module Optimization and Tuning Agents

These agents and workflows apply across ERP, EPM, HCM, SCM, CX, and Common shared services. They enforce the project requirement to continuously add and tune AI Agents, AI Workflows, required Sub-Agents, and AI assistants for every new module, process, exception pattern, integration, approval path, and operational control.

### Agent and Workflow Optimization

- Module ID: `common-agent-workflow-optimization`
- Agent: `COMMON-OPT-AGT-001`
- Workflow: `COMMON-OPT-WF-001`
- API Test: `/api/fusion/modules/common-agent-workflow-optimization/test`
- Required Sub-Agents: Retrieval Sub-Agent, Validation Sub-Agent, Test Sub-Agent, Observability Sub-Agent, Release Sub-Agent
- AI Assistants: Developer Assistant, Operations Assistant, Release Assistant
- Purpose: Reviews new and changed modules to determine required AI Agents, AI Workflows, Sub-Agents, AI assistants, tests, approvals, and observability updates.

### Performance, Cost, and Reliability Optimization

- Module ID: `common-runtime-optimization`
- Agent: `COMMON-OPT-AGT-002`
- Workflow: `COMMON-OPT-WF-002`
- API Test: `/api/fusion/modules/common-runtime-optimization/test`
- Required Sub-Agents: Cost Sub-Agent, Observability Sub-Agent, Test Sub-Agent, Tool Execution Sub-Agent
- AI Assistants: Operations Assistant, Executive Assistant, Developer Assistant
- Purpose: Tunes agent latency, workflow throughput, tool usage, model cost, retry behavior, and reliability across AIOICEngine runtime paths.

### RAG, Prompt, and Knowledge Optimization

- Module ID: `common-knowledge-prompt-optimization`
- Agent: `COMMON-OPT-AGT-003`
- Workflow: `COMMON-OPT-WF-003`
- API Test: `/api/fusion/modules/common-knowledge-prompt-optimization/test`
- Required Sub-Agents: Retrieval Sub-Agent, Validation Sub-Agent, Test Sub-Agent, Security Sub-Agent
- AI Assistants: Developer Assistant, Tester Assistant, Security Assistant
- Purpose: Tunes prompts, RAG queries, knowledge graph metadata, evidence quality, source freshness, and hallucination controls.

### Security, Governance, and Approval Optimization

- Module ID: `common-governance-optimization`
- Agent: `COMMON-OPT-AGT-004`
- Workflow: `COMMON-OPT-WF-004`
- API Test: `/api/fusion/modules/common-governance-optimization/test`
- Required Sub-Agents: Approval Sub-Agent, Security Sub-Agent, Validation Sub-Agent, Observability Sub-Agent
- AI Assistants: Security Assistant, Operations Assistant, Executive Assistant
- Purpose: Tunes role access, SoD controls, approval paths, sensitive data handling, audit evidence, and autonomous remediation governance.

## ERP — Enterprise Resource Planning

Finance, project, risk, procurement-adjacent financial operations, accounting, compliance, and enterprise controls.

### Financials

- Module ID: `erp-financials`
- Agent: `ERP-AGT-001`
- Workflow: `ERP-WF-001`
- API Test: `/api/fusion/modules/erp-financials/test`
- Purpose: Automates Financials operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### General Ledger

- Module ID: `erp-general-ledger`
- Agent: `ERP-AGT-002`
- Workflow: `ERP-WF-002`
- API Test: `/api/fusion/modules/erp-general-ledger/test`
- Purpose: Automates General Ledger operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Payables

- Module ID: `erp-payables`
- Agent: `ERP-AGT-003`
- Workflow: `ERP-WF-003`
- API Test: `/api/fusion/modules/erp-payables/test`
- Purpose: Automates Payables operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Receivables

- Module ID: `erp-receivables`
- Agent: `ERP-AGT-004`
- Workflow: `ERP-WF-004`
- API Test: `/api/fusion/modules/erp-receivables/test`
- Purpose: Automates Receivables operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Assets

- Module ID: `erp-assets`
- Agent: `ERP-AGT-005`
- Workflow: `ERP-WF-005`
- API Test: `/api/fusion/modules/erp-assets/test`
- Purpose: Automates Assets operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Cash Management

- Module ID: `erp-cash-management`
- Agent: `ERP-AGT-006`
- Workflow: `ERP-WF-006`
- API Test: `/api/fusion/modules/erp-cash-management/test`
- Purpose: Automates Cash Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Expenses

- Module ID: `erp-expenses`
- Agent: `ERP-AGT-007`
- Workflow: `ERP-WF-007`
- API Test: `/api/fusion/modules/erp-expenses/test`
- Purpose: Automates Expenses operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Revenue Management

- Module ID: `erp-revenue-management`
- Agent: `ERP-AGT-008`
- Workflow: `ERP-WF-008`
- API Test: `/api/fusion/modules/erp-revenue-management/test`
- Purpose: Automates Revenue Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Collections

- Module ID: `erp-collections`
- Agent: `ERP-AGT-009`
- Workflow: `ERP-WF-009`
- API Test: `/api/fusion/modules/erp-collections/test`
- Purpose: Automates Collections operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Joint Venture Management

- Module ID: `erp-joint-venture-management`
- Agent: `ERP-AGT-010`
- Workflow: `ERP-WF-010`
- API Test: `/api/fusion/modules/erp-joint-venture-management/test`
- Purpose: Automates Joint Venture Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Project Management

- Module ID: `erp-project-management`
- Agent: `ERP-AGT-011`
- Workflow: `ERP-WF-011`
- API Test: `/api/fusion/modules/erp-project-management/test`
- Purpose: Automates Project Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Project Financial Management

- Module ID: `erp-project-financial-management`
- Agent: `ERP-AGT-012`
- Workflow: `ERP-WF-012`
- API Test: `/api/fusion/modules/erp-project-financial-management/test`
- Purpose: Automates Project Financial Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Project Execution Management

- Module ID: `erp-project-execution-management`
- Agent: `ERP-AGT-013`
- Workflow: `ERP-WF-013`
- API Test: `/api/fusion/modules/erp-project-execution-management/test`
- Purpose: Automates Project Execution Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Project Resource Management

- Module ID: `erp-project-resource-management`
- Agent: `ERP-AGT-014`
- Workflow: `ERP-WF-014`
- API Test: `/api/fusion/modules/erp-project-resource-management/test`
- Purpose: Automates Project Resource Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Grants Management

- Module ID: `erp-grants-management`
- Agent: `ERP-AGT-015`
- Workflow: `ERP-WF-015`
- API Test: `/api/fusion/modules/erp-grants-management/test`
- Purpose: Automates Grants Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Budgetary Control

- Module ID: `erp-budgetary-control`
- Agent: `ERP-AGT-016`
- Workflow: `ERP-WF-016`
- API Test: `/api/fusion/modules/erp-budgetary-control/test`
- Purpose: Automates Budgetary Control operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Tax

- Module ID: `erp-tax`
- Agent: `ERP-AGT-017`
- Workflow: `ERP-WF-017`
- API Test: `/api/fusion/modules/erp-tax/test`
- Purpose: Automates Tax operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Accounting Hub

- Module ID: `erp-accounting-hub`
- Agent: `ERP-AGT-018`
- Workflow: `ERP-WF-018`
- API Test: `/api/fusion/modules/erp-accounting-hub/test`
- Purpose: Automates Accounting Hub operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Risk Management

- Module ID: `erp-risk-management`
- Agent: `ERP-AGT-019`
- Workflow: `ERP-WF-019`
- API Test: `/api/fusion/modules/erp-risk-management/test`
- Purpose: Automates Risk Management operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Advanced Financial Controls

- Module ID: `erp-advanced-financial-controls`
- Agent: `ERP-AGT-020`
- Workflow: `ERP-WF-020`
- API Test: `/api/fusion/modules/erp-advanced-financial-controls/test`
- Purpose: Automates Advanced Financial Controls operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Enterprise Contracts

- Module ID: `erp-enterprise-contracts`
- Agent: `ERP-AGT-021`
- Workflow: `ERP-WF-021`
- API Test: `/api/fusion/modules/erp-enterprise-contracts/test`
- Purpose: Automates Enterprise Contracts operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Financial Reporting

- Module ID: `erp-financial-reporting`
- Agent: `ERP-AGT-022`
- Workflow: `ERP-WF-022`
- API Test: `/api/fusion/modules/erp-financial-reporting/test`
- Purpose: Automates Financial Reporting operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### ERP Analytics

- Module ID: `erp-erp-analytics`
- Agent: `ERP-AGT-023`
- Workflow: `ERP-WF-023`
- API Test: `/api/fusion/modules/erp-erp-analytics/test`
- Purpose: Automates ERP Analytics operations in Oracle Fusion Enterprise Resource Planning using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

## EPM — Enterprise Performance Management

Planning, budgeting, consolidation, reconciliation, profitability, narrative reporting, tax reporting, and enterprise data governance.

### Planning

- Module ID: `epm-planning`
- Agent: `EPM-AGT-024`
- Workflow: `EPM-WF-024`
- API Test: `/api/fusion/modules/epm-planning/test`
- Purpose: Automates Planning operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Financial Consolidation and Close

- Module ID: `epm-financial-consolidation-and-close`
- Agent: `EPM-AGT-025`
- Workflow: `EPM-WF-025`
- API Test: `/api/fusion/modules/epm-financial-consolidation-and-close/test`
- Purpose: Automates Financial Consolidation and Close operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Account Reconciliation

- Module ID: `epm-account-reconciliation`
- Agent: `EPM-AGT-026`
- Workflow: `EPM-WF-026`
- API Test: `/api/fusion/modules/epm-account-reconciliation/test`
- Purpose: Automates Account Reconciliation operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Profitability and Cost Management

- Module ID: `epm-profitability-and-cost-management`
- Agent: `EPM-AGT-027`
- Workflow: `EPM-WF-027`
- API Test: `/api/fusion/modules/epm-profitability-and-cost-management/test`
- Purpose: Automates Profitability and Cost Management operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Enterprise Data Management

- Module ID: `epm-enterprise-data-management`
- Agent: `EPM-AGT-028`
- Workflow: `EPM-WF-028`
- API Test: `/api/fusion/modules/epm-enterprise-data-management/test`
- Purpose: Automates Enterprise Data Management operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Narrative Reporting

- Module ID: `epm-narrative-reporting`
- Agent: `EPM-AGT-029`
- Workflow: `EPM-WF-029`
- API Test: `/api/fusion/modules/epm-narrative-reporting/test`
- Purpose: Automates Narrative Reporting operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Tax Reporting

- Module ID: `epm-tax-reporting`
- Agent: `EPM-AGT-030`
- Workflow: `EPM-WF-030`
- API Test: `/api/fusion/modules/epm-tax-reporting/test`
- Purpose: Automates Tax Reporting operations in Oracle Fusion Enterprise Performance Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

## SCM — Supply Chain Management

Planning, procurement, product lifecycle, inventory, manufacturing, order management, logistics, quality, and maintenance.

### Supply Chain Planning

- Module ID: `scm-supply-chain-planning`
- Agent: `SCM-AGT-031`
- Workflow: `SCM-WF-031`
- API Test: `/api/fusion/modules/scm-supply-chain-planning/test`
- Purpose: Automates Supply Chain Planning operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Demand Management

- Module ID: `scm-demand-management`
- Agent: `SCM-AGT-032`
- Workflow: `SCM-WF-032`
- API Test: `/api/fusion/modules/scm-demand-management/test`
- Purpose: Automates Demand Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Supply Planning

- Module ID: `scm-supply-planning`
- Agent: `SCM-AGT-033`
- Workflow: `SCM-WF-033`
- API Test: `/api/fusion/modules/scm-supply-planning/test`
- Purpose: Automates Supply Planning operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Sales and Operations Planning

- Module ID: `scm-sales-and-operations-planning`
- Agent: `SCM-AGT-034`
- Workflow: `SCM-WF-034`
- API Test: `/api/fusion/modules/scm-sales-and-operations-planning/test`
- Purpose: Automates Sales and Operations Planning operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Inventory Management

- Module ID: `scm-inventory-management`
- Agent: `SCM-AGT-035`
- Workflow: `SCM-WF-035`
- API Test: `/api/fusion/modules/scm-inventory-management/test`
- Purpose: Automates Inventory Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Order Management

- Module ID: `scm-order-management`
- Agent: `SCM-AGT-036`
- Workflow: `SCM-WF-036`
- API Test: `/api/fusion/modules/scm-order-management/test`
- Purpose: Automates Order Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Global Order Promising

- Module ID: `scm-global-order-promising`
- Agent: `SCM-AGT-037`
- Workflow: `SCM-WF-037`
- API Test: `/api/fusion/modules/scm-global-order-promising/test`
- Purpose: Automates Global Order Promising operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Manufacturing

- Module ID: `scm-manufacturing`
- Agent: `SCM-AGT-038`
- Workflow: `SCM-WF-038`
- API Test: `/api/fusion/modules/scm-manufacturing/test`
- Purpose: Automates Manufacturing operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Maintenance

- Module ID: `scm-maintenance`
- Agent: `SCM-AGT-039`
- Workflow: `SCM-WF-039`
- API Test: `/api/fusion/modules/scm-maintenance/test`
- Purpose: Automates Maintenance operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Quality Management

- Module ID: `scm-quality-management`
- Agent: `SCM-AGT-040`
- Workflow: `SCM-WF-040`
- API Test: `/api/fusion/modules/scm-quality-management/test`
- Purpose: Automates Quality Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Product Lifecycle Management

- Module ID: `scm-product-lifecycle-management`
- Agent: `SCM-AGT-041`
- Workflow: `SCM-WF-041`
- API Test: `/api/fusion/modules/scm-product-lifecycle-management/test`
- Purpose: Automates Product Lifecycle Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Product Development

- Module ID: `scm-product-development`
- Agent: `SCM-AGT-042`
- Workflow: `SCM-WF-042`
- API Test: `/api/fusion/modules/scm-product-development/test`
- Purpose: Automates Product Development operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Innovation Management

- Module ID: `scm-innovation-management`
- Agent: `SCM-AGT-043`
- Workflow: `SCM-WF-043`
- API Test: `/api/fusion/modules/scm-innovation-management/test`
- Purpose: Automates Innovation Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Cost Management

- Module ID: `scm-cost-management`
- Agent: `SCM-AGT-044`
- Workflow: `SCM-WF-044`
- API Test: `/api/fusion/modules/scm-cost-management/test`
- Purpose: Automates Cost Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Procurement

- Module ID: `scm-procurement`
- Agent: `SCM-AGT-045`
- Workflow: `SCM-WF-045`
- API Test: `/api/fusion/modules/scm-procurement/test`
- Purpose: Automates Procurement operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Purchasing

- Module ID: `scm-purchasing`
- Agent: `SCM-AGT-046`
- Workflow: `SCM-WF-046`
- API Test: `/api/fusion/modules/scm-purchasing/test`
- Purpose: Automates Purchasing operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Self Service Procurement

- Module ID: `scm-self-service-procurement`
- Agent: `SCM-AGT-047`
- Workflow: `SCM-WF-047`
- API Test: `/api/fusion/modules/scm-self-service-procurement/test`
- Purpose: Automates Self Service Procurement operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Sourcing

- Module ID: `scm-sourcing`
- Agent: `SCM-AGT-048`
- Workflow: `SCM-WF-048`
- API Test: `/api/fusion/modules/scm-sourcing/test`
- Purpose: Automates Sourcing operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Supplier Qualification

- Module ID: `scm-supplier-qualification`
- Agent: `SCM-AGT-049`
- Workflow: `SCM-WF-049`
- API Test: `/api/fusion/modules/scm-supplier-qualification/test`
- Purpose: Automates Supplier Qualification operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Supplier Portal

- Module ID: `scm-supplier-portal`
- Agent: `SCM-AGT-050`
- Workflow: `SCM-WF-050`
- API Test: `/api/fusion/modules/scm-supplier-portal/test`
- Purpose: Automates Supplier Portal operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Procurement Contracts

- Module ID: `scm-procurement-contracts`
- Agent: `SCM-AGT-051`
- Workflow: `SCM-WF-051`
- API Test: `/api/fusion/modules/scm-procurement-contracts/test`
- Purpose: Automates Procurement Contracts operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Logistics

- Module ID: `scm-logistics`
- Agent: `SCM-AGT-052`
- Workflow: `SCM-WF-052`
- API Test: `/api/fusion/modules/scm-logistics/test`
- Purpose: Automates Logistics operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Transportation Management

- Module ID: `scm-transportation-management`
- Agent: `SCM-AGT-053`
- Workflow: `SCM-WF-053`
- API Test: `/api/fusion/modules/scm-transportation-management/test`
- Purpose: Automates Transportation Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Warehouse Management

- Module ID: `scm-warehouse-management`
- Agent: `SCM-AGT-054`
- Workflow: `SCM-WF-054`
- API Test: `/api/fusion/modules/scm-warehouse-management/test`
- Purpose: Automates Warehouse Management operations in Oracle Fusion Supply Chain Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

## HCM — Human Capital Management

Core HR, payroll, benefits, talent, recruiting, learning, time, absence, workforce structures, employee experience, and HCM analytics.

### Core HR

- Module ID: `hcm-core-hr`
- Agent: `HCM-AGT-055`
- Workflow: `HCM-WF-055`
- API Test: `/api/fusion/modules/hcm-core-hr/test`
- Purpose: Automates Core HR operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Workforce Structures

- Module ID: `hcm-workforce-structures`
- Agent: `HCM-AGT-056`
- Workflow: `HCM-WF-056`
- API Test: `/api/fusion/modules/hcm-workforce-structures/test`
- Purpose: Automates Workforce Structures operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Workforce Lifecycle Management

- Module ID: `hcm-workforce-lifecycle-management`
- Agent: `HCM-AGT-057`
- Workflow: `HCM-WF-057`
- API Test: `/api/fusion/modules/hcm-workforce-lifecycle-management/test`
- Purpose: Automates Workforce Lifecycle Management operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Absence Management

- Module ID: `hcm-absence-management`
- Agent: `HCM-AGT-058`
- Workflow: `HCM-WF-058`
- API Test: `/api/fusion/modules/hcm-absence-management/test`
- Purpose: Automates Absence Management operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Payroll

- Module ID: `hcm-payroll`
- Agent: `HCM-AGT-059`
- Workflow: `HCM-WF-059`
- API Test: `/api/fusion/modules/hcm-payroll/test`
- Purpose: Automates Payroll operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Benefits

- Module ID: `hcm-benefits`
- Agent: `HCM-AGT-060`
- Workflow: `HCM-WF-060`
- API Test: `/api/fusion/modules/hcm-benefits/test`
- Purpose: Automates Benefits operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Compensation Management

- Module ID: `hcm-compensation-management`
- Agent: `HCM-AGT-061`
- Workflow: `HCM-WF-061`
- API Test: `/api/fusion/modules/hcm-compensation-management/test`
- Purpose: Automates Compensation Management operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Performance Management

- Module ID: `hcm-performance-management`
- Agent: `HCM-AGT-062`
- Workflow: `HCM-WF-062`
- API Test: `/api/fusion/modules/hcm-performance-management/test`
- Purpose: Automates Performance Management operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Talent Review

- Module ID: `hcm-talent-review`
- Agent: `HCM-AGT-063`
- Workflow: `HCM-WF-063`
- API Test: `/api/fusion/modules/hcm-talent-review/test`
- Purpose: Automates Talent Review operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Career Development

- Module ID: `hcm-career-development`
- Agent: `HCM-AGT-064`
- Workflow: `HCM-WF-064`
- API Test: `/api/fusion/modules/hcm-career-development/test`
- Purpose: Automates Career Development operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Recruiting Cloud

- Module ID: `hcm-recruiting-cloud`
- Agent: `HCM-AGT-065`
- Workflow: `HCM-WF-065`
- API Test: `/api/fusion/modules/hcm-recruiting-cloud/test`
- Purpose: Automates Recruiting Cloud operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Learning Cloud

- Module ID: `hcm-learning-cloud`
- Agent: `HCM-AGT-066`
- Workflow: `HCM-WF-066`
- API Test: `/api/fusion/modules/hcm-learning-cloud/test`
- Purpose: Automates Learning Cloud operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Time and Labor

- Module ID: `hcm-time-and-labor`
- Agent: `HCM-AGT-067`
- Workflow: `HCM-WF-067`
- API Test: `/api/fusion/modules/hcm-time-and-labor/test`
- Purpose: Automates Time and Labor operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Workforce Health and Safety

- Module ID: `hcm-workforce-health-and-safety`
- Agent: `HCM-AGT-068`
- Workflow: `HCM-WF-068`
- API Test: `/api/fusion/modules/hcm-workforce-health-and-safety/test`
- Purpose: Automates Workforce Health and Safety operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Employee Experience / Journeys / ME

- Module ID: `hcm-employee-experience-journeys-me`
- Agent: `HCM-AGT-069`
- Workflow: `HCM-WF-069`
- API Test: `/api/fusion/modules/hcm-employee-experience-journeys-me/test`
- Purpose: Automates Employee Experience / Journeys / ME operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### HR Help Desk

- Module ID: `hcm-hr-help-desk`
- Agent: `HCM-AGT-070`
- Workflow: `HCM-WF-070`
- API Test: `/api/fusion/modules/hcm-hr-help-desk/test`
- Purpose: Automates HR Help Desk operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Security and Role Management

- Module ID: `hcm-security-and-role-management`
- Agent: `HCM-AGT-071`
- Workflow: `HCM-WF-071`
- API Test: `/api/fusion/modules/hcm-security-and-role-management/test`
- Purpose: Automates Security and Role Management operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Reporting and Analytics

- Module ID: `hcm-reporting-and-analytics`
- Agent: `HCM-AGT-072`
- Workflow: `HCM-WF-072`
- API Test: `/api/fusion/modules/hcm-reporting-and-analytics/test`
- Purpose: Automates Reporting and Analytics operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Talent Acquisition

- Module ID: `hcm-talent-acquisition`
- Agent: `HCM-AGT-073`
- Workflow: `HCM-WF-073`
- API Test: `/api/fusion/modules/hcm-talent-acquisition/test`
- Purpose: Automates Talent Acquisition operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Succession Planning

- Module ID: `hcm-succession-planning`
- Agent: `HCM-AGT-074`
- Workflow: `HCM-WF-074`
- API Test: `/api/fusion/modules/hcm-succession-planning/test`
- Purpose: Automates Succession Planning operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Workforce Modeling

- Module ID: `hcm-workforce-modeling`
- Agent: `HCM-AGT-075`
- Workflow: `HCM-WF-075`
- API Test: `/api/fusion/modules/hcm-workforce-modeling/test`
- Purpose: Automates Workforce Modeling operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Workforce Predictions

- Module ID: `hcm-workforce-predictions`
- Agent: `HCM-AGT-076`
- Workflow: `HCM-WF-076`
- API Test: `/api/fusion/modules/hcm-workforce-predictions/test`
- Purpose: Automates Workforce Predictions operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Workforce Rewards

- Module ID: `hcm-workforce-rewards`
- Agent: `HCM-AGT-077`
- Workflow: `HCM-WF-077`
- API Test: `/api/fusion/modules/hcm-workforce-rewards/test`
- Purpose: Automates Workforce Rewards operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Payroll Interface

- Module ID: `hcm-payroll-interface`
- Agent: `HCM-AGT-078`
- Workflow: `HCM-WF-078`
- API Test: `/api/fusion/modules/hcm-payroll-interface/test`
- Purpose: Automates Payroll Interface operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Global Payroll Localizations

- Module ID: `hcm-global-payroll-localizations`
- Agent: `HCM-AGT-079`
- Workflow: `HCM-WF-079`
- API Test: `/api/fusion/modules/hcm-global-payroll-localizations/test`
- Purpose: Automates Global Payroll Localizations operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Tax Withholding

- Module ID: `hcm-tax-withholding`
- Agent: `HCM-AGT-080`
- Workflow: `HCM-WF-080`
- API Test: `/api/fusion/modules/hcm-tax-withholding/test`
- Purpose: Automates Tax Withholding operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Elements and Fast Formulas

- Module ID: `hcm-elements-and-fast-formulas`
- Agent: `HCM-AGT-081`
- Workflow: `HCM-WF-081`
- API Test: `/api/fusion/modules/hcm-elements-and-fast-formulas/test`
- Purpose: Automates Elements and Fast Formulas operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### HCM Extracts

- Module ID: `hcm-hcm-extracts`
- Agent: `HCM-AGT-082`
- Workflow: `HCM-WF-082`
- API Test: `/api/fusion/modules/hcm-hcm-extracts/test`
- Purpose: Automates HCM Extracts operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Document Records

- Module ID: `hcm-document-records`
- Agent: `HCM-AGT-083`
- Workflow: `HCM-WF-083`
- API Test: `/api/fusion/modules/hcm-document-records/test`
- Purpose: Automates Document Records operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Person Management

- Module ID: `hcm-person-management`
- Agent: `HCM-AGT-084`
- Workflow: `HCM-WF-084`
- API Test: `/api/fusion/modules/hcm-person-management/test`
- Purpose: Automates Person Management operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Employment Contracts

- Module ID: `hcm-employment-contracts`
- Agent: `HCM-AGT-085`
- Workflow: `HCM-WF-085`
- API Test: `/api/fusion/modules/hcm-employment-contracts/test`
- Purpose: Automates Employment Contracts operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### HR Compliance

- Module ID: `hcm-hr-compliance`
- Agent: `HCM-AGT-086`
- Workflow: `HCM-WF-086`
- API Test: `/api/fusion/modules/hcm-hr-compliance/test`
- Purpose: Automates HR Compliance operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Labor Relations

- Module ID: `hcm-labor-relations`
- Agent: `HCM-AGT-087`
- Workflow: `HCM-WF-087`
- API Test: `/api/fusion/modules/hcm-labor-relations/test`
- Purpose: Automates Labor Relations operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Skills Center

- Module ID: `hcm-skills-center`
- Agent: `HCM-AGT-088`
- Workflow: `HCM-WF-088`
- API Test: `/api/fusion/modules/hcm-skills-center/test`
- Purpose: Automates Skills Center operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Dynamic Skills

- Module ID: `hcm-dynamic-skills`
- Agent: `HCM-AGT-089`
- Workflow: `HCM-WF-089`
- API Test: `/api/fusion/modules/hcm-dynamic-skills/test`
- Purpose: Automates Dynamic Skills operations in Oracle Fusion Human Capital Management using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

## CX — Customer Experience

Sales, service, marketing, commerce, CPQ, customer data, loyalty, and customer 360 automation.

### Sales

- Module ID: `cx-sales`
- Agent: `CX-AGT-090`
- Workflow: `CX-WF-090`
- API Test: `/api/fusion/modules/cx-sales/test`
- Purpose: Automates Sales operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Sales Force Automation

- Module ID: `cx-sales-force-automation`
- Agent: `CX-AGT-091`
- Workflow: `CX-WF-091`
- API Test: `/api/fusion/modules/cx-sales-force-automation/test`
- Purpose: Automates Sales Force Automation operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Sales Planning

- Module ID: `cx-sales-planning`
- Agent: `CX-AGT-092`
- Workflow: `CX-WF-092`
- API Test: `/api/fusion/modules/cx-sales-planning/test`
- Purpose: Automates Sales Planning operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Configure Price Quote

- Module ID: `cx-configure-price-quote`
- Agent: `CX-AGT-093`
- Workflow: `CX-WF-093`
- API Test: `/api/fusion/modules/cx-configure-price-quote/test`
- Purpose: Automates Configure Price Quote operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Commerce

- Module ID: `cx-commerce`
- Agent: `CX-AGT-094`
- Workflow: `CX-WF-094`
- API Test: `/api/fusion/modules/cx-commerce/test`
- Purpose: Automates Commerce operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Service

- Module ID: `cx-service`
- Agent: `CX-AGT-095`
- Workflow: `CX-WF-095`
- API Test: `/api/fusion/modules/cx-service/test`
- Purpose: Automates Service operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### B2B Service

- Module ID: `cx-b2b-service`
- Agent: `CX-AGT-096`
- Workflow: `CX-WF-096`
- API Test: `/api/fusion/modules/cx-b2b-service/test`
- Purpose: Automates B2B Service operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Field Service

- Module ID: `cx-field-service`
- Agent: `CX-AGT-097`
- Workflow: `CX-WF-097`
- API Test: `/api/fusion/modules/cx-field-service/test`
- Purpose: Automates Field Service operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Digital Customer Service

- Module ID: `cx-digital-customer-service`
- Agent: `CX-AGT-098`
- Workflow: `CX-WF-098`
- API Test: `/api/fusion/modules/cx-digital-customer-service/test`
- Purpose: Automates Digital Customer Service operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Marketing

- Module ID: `cx-marketing`
- Agent: `CX-AGT-099`
- Workflow: `CX-WF-099`
- API Test: `/api/fusion/modules/cx-marketing/test`
- Purpose: Automates Marketing operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Loyalty

- Module ID: `cx-loyalty`
- Agent: `CX-AGT-100`
- Workflow: `CX-WF-100`
- API Test: `/api/fusion/modules/cx-loyalty/test`
- Purpose: Automates Loyalty operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Customer Data Management

- Module ID: `cx-customer-data-management`
- Agent: `CX-AGT-101`
- Workflow: `CX-WF-101`
- API Test: `/api/fusion/modules/cx-customer-data-management/test`
- Purpose: Automates Customer Data Management operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Customer 360

- Module ID: `cx-customer-360`
- Agent: `CX-AGT-102`
- Workflow: `CX-WF-102`
- API Test: `/api/fusion/modules/cx-customer-360/test`
- Purpose: Automates Customer 360 operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Subscription Management

- Module ID: `cx-subscription-management`
- Agent: `CX-AGT-103`
- Workflow: `CX-WF-103`
- API Test: `/api/fusion/modules/cx-subscription-management/test`
- Purpose: Automates Subscription Management operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Unity Customer Data Platform

- Module ID: `cx-unity-customer-data-platform`
- Agent: `CX-AGT-104`
- Workflow: `CX-WF-104`
- API Test: `/api/fusion/modules/cx-unity-customer-data-platform/test`
- Purpose: Automates Unity Customer Data Platform operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Partner Relationship Management

- Module ID: `cx-partner-relationship-management`
- Agent: `CX-AGT-105`
- Workflow: `CX-WF-105`
- API Test: `/api/fusion/modules/cx-partner-relationship-management/test`
- Purpose: Automates Partner Relationship Management operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Incentive Compensation

- Module ID: `cx-incentive-compensation`
- Agent: `CX-AGT-106`
- Workflow: `CX-WF-106`
- API Test: `/api/fusion/modules/cx-incentive-compensation/test`
- Purpose: Automates Incentive Compensation operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Sales Performance Management

- Module ID: `cx-sales-performance-management`
- Agent: `CX-AGT-107`
- Workflow: `CX-WF-107`
- API Test: `/api/fusion/modules/cx-sales-performance-management/test`
- Purpose: Automates Sales Performance Management operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Consumer Goods

- Module ID: `cx-consumer-goods`
- Agent: `CX-AGT-108`
- Workflow: `CX-WF-108`
- API Test: `/api/fusion/modules/cx-consumer-goods/test`
- Purpose: Automates Consumer Goods operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Knowledge Management

- Module ID: `cx-knowledge-management`
- Agent: `CX-AGT-109`
- Workflow: `CX-WF-109`
- API Test: `/api/fusion/modules/cx-knowledge-management/test`
- Purpose: Automates Knowledge Management operations in Oracle Fusion Customer Experience using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

## Common — Common Fusion Platform Services

Shared security, analytics, integrations, reporting, approvals, scheduled processes, agent studio, and observability foundation.

### Fusion Analytics

- Module ID: `common-fusion-analytics`
- Agent: `Common-AGT-110`
- Workflow: `Common-WF-110`
- API Test: `/api/fusion/modules/common-fusion-analytics/test`
- Purpose: Automates Fusion Analytics operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### OTBI

- Module ID: `common-otbi`
- Agent: `Common-AGT-111`
- Workflow: `Common-WF-111`
- API Test: `/api/fusion/modules/common-otbi/test`
- Purpose: Automates OTBI operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### BI Publisher

- Module ID: `common-bi-publisher`
- Agent: `Common-AGT-112`
- Workflow: `Common-WF-112`
- API Test: `/api/fusion/modules/common-bi-publisher/test`
- Purpose: Automates BI Publisher operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Security Console

- Module ID: `common-security-console`
- Agent: `Common-AGT-113`
- Workflow: `Common-WF-113`
- API Test: `/api/fusion/modules/common-security-console/test`
- Purpose: Automates Security Console operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Roles and Access

- Module ID: `common-roles-and-access`
- Agent: `Common-AGT-114`
- Workflow: `Common-WF-114`
- API Test: `/api/fusion/modules/common-roles-and-access/test`
- Purpose: Automates Roles and Access operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Approvals and BPM

- Module ID: `common-approvals-and-bpm`
- Agent: `Common-AGT-115`
- Workflow: `Common-WF-115`
- API Test: `/api/fusion/modules/common-approvals-and-bpm/test`
- Purpose: Automates Approvals and BPM operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Scheduled Processes

- Module ID: `common-scheduled-processes`
- Agent: `Common-AGT-116`
- Workflow: `Common-WF-116`
- API Test: `/api/fusion/modules/common-scheduled-processes/test`
- Purpose: Automates Scheduled Processes operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Enterprise Scheduler Jobs

- Module ID: `common-enterprise-scheduler-jobs`
- Agent: `Common-AGT-117`
- Workflow: `Common-WF-117`
- API Test: `/api/fusion/modules/common-enterprise-scheduler-jobs/test`
- Purpose: Automates Enterprise Scheduler Jobs operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### Integration Cloud Adapters

- Module ID: `common-integration-cloud-adapters`
- Agent: `Common-AGT-118`
- Workflow: `Common-WF-118`
- API Test: `/api/fusion/modules/common-integration-cloud-adapters/test`
- Purpose: Automates Integration Cloud Adapters operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.

### AI Agent Studio

- Module ID: `common-ai-agent-studio`
- Agent: `Common-AGT-119`
- Workflow: `Common-WF-119`
- API Test: `/api/fusion/modules/common-ai-agent-studio/test`
- Purpose: Automates AI Agent Studio operations in Oracle Fusion Common Fusion Platform Services using AIOICEngine, OIC governed tools, RAG, knowledge graph context, approvals, and observability.
