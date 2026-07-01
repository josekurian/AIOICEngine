# Prompt and Tool Tuning

## Scope

Prompt and tool tuning applies to system prompts, module prompts, workflow prompts, tool schemas, OIC wrappers, Fusion API calls, structured outputs, validation steps, and approval evidence.

## Required tuning areas

- Role clarity.
- Tool selection accuracy.
- Output schema reliability.
- Safety and policy constraints.
- Context use.
- Error recovery.
- Approval evidence quality.
- Evaluation coverage.

## Tuning checklist

1. Keep prompts specific to the module, workflow, risk level, and output contract.
2. Put durable rules in system prompts and changeable process details in workflow or module prompts.
3. Use structured outputs for workflow handoffs and tool execution.
4. Add refusal and escalation behavior for unsafe or under-specified requests.
5. Validate tool inputs before execution.
6. Record prompt version, tool version, and workflow version in traces.
7. Run evaluation cases after prompt or tool schema changes.

