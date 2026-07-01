# Testing and Evaluation Tuning

## Scope

Testing and evaluation tuning applies to smoke tests, regression tests, workflow tests, prompt evaluations, RAG evaluations, security tests, performance tests, frontend tests, and release readiness checks.

## Required tuning areas

- Agent evaluation cases.
- Workflow path coverage.
- Tool input validation.
- Approval and denial paths.
- RAG expected-answer tests.
- OIC integration smoke tests.
- API contract tests.
- Frontend workflow tests.
- Production readiness checks.

## Tuning checklist

1. Add tests when adding agents, workflows, Sub-Agents, assistants, prompts, RAG sources, tools, APIs, or UI routes.
2. Include positive, negative, ambiguous, missing-data, unsafe, retry, approval, denial, and rollback cases.
3. Test every write-risk workflow in dry-run mode before production enablement.
4. Record evaluation results by agent, workflow, prompt version, and release.
5. Block release when critical evaluations fail.
6. Feed failed evaluations back into prompt, workflow, tool, RAG, and runbook tuning.
7. Keep test evidence available for audit and release review.

