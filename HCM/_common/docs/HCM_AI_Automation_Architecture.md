# HCM AI Automation Architecture

## Logical architecture

```text
Oracle Fusion Cloud HCM
  |  REST / HCM Adapter / Atom Feeds / HDL / HCM Extracts
  v
OIC Integration Layer
  |  REST wrapper integrations + module tool integrations
  v
AIOICEngine HCM AI Automation Engine
  |  Router Agent + module agents
  v
Knowledge Graph + RAG + Observability + Human Approval
```

## Module agents

- HCM Router Agent
- Core HR Agent
- Workforce Structures Agent
- Workforce Lifecycle Agent
- Absence Agent
- Payroll Agent
- Benefits Agent
- Compensation Agent
- Performance Agent
- Talent Review Agent
- Career Development Agent
- Recruiting Agent
- Learning Agent
- Time and Labor Agent
- Health and Safety Agent
- Employee Experience Agent
- HR Help Desk Agent
- Security Agent
- Reporting Agent

## Tool patterns

1. REST wrapper trigger receives the prompt or structured payload.
2. HCM Router Agent selects the module agent.
3. Module agent chooses OIC tools and RAG queries.
4. Tool integrations invoke HCM REST resources, HCM Adapter operations, HDL, HCM Extracts, external services, or knowledge-base search.
5. Response is normalized into an auditable answer with actions, risks, and next steps.

## Event-driven patterns

- Atom feed change -> OIC scheduled integration -> HCM event processing -> module agent.
- Business app request -> OIC REST trigger -> module agent.
- Scheduler -> control report -> executive copilot.
- Integration fault -> monitoring agent -> exception agent -> knowledge graph search -> remediation workflow.

## Human approval gates

Human approval is mandatory for payroll flow submission, payroll/benefits/compensation data updates, terminations, role assignment changes, employee-sensitive communications, and outbound carrier or bank files.
