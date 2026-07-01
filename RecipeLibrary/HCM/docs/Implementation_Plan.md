# AIOICEngine RecipeLibrary/HCM Implementation Plan

## Objective

Create a single-script automation layer for 10 Oracle HCM Payroll recipes and 5 Oracle HCM Benefits recipes using OIC AI Agents, OIC integrations as tools, RAG/Knowledge Base, optional OpenAI sidecar evaluation, and human-in-the-loop approval controls.

## Target Directory

```bash
/Users/josekurian/AIOICEngine/RecipeLibrary/HCM
```

## Core Architecture

```text
Postman / Scheduler / Script / OCI GenAI Agent / OpenAI Agent / Business App
        |
        v
OIC REST Wrapper Integration
        |
        v
OIC AI Agent Action
        |
        v
Payroll or Benefits Recipe Agent
        |
        +--> HCM Cloud Adapter Tools
        +--> REST Adapter Tools
        +--> HDL / HCM Extract Tools
        +--> RAG Knowledge Base
        +--> Optional OpenAI Sidecar
        +--> Human Approval
        |
        v
Structured Result + Audit Evidence + Reports
```

## Commands

```bash
./HCMRecipeAutomation.sh check
./HCMRecipeAutomation.sh list
./HCMRecipeAutomation.sh show PAYROLL_PRE_RUN_VALIDATION_RECIPE
./HCMRecipeAutomation.sh generate-postman
./HCMRecipeAutomation.sh mock-server
./HCMRecipeAutomation.sh run-tests
./HCMRecipeAutomation.sh import-packages
./HCMRecipeAutomation.sh activate-integrations
./HCMRecipeAutomation.sh create-prompt-templates
./HCMRecipeAutomation.sh run-all
```

## Safety Controls

- `ANALYZE_ONLY` is the default mode.
- High-risk recipes require approval.
- Write-risk test execution requires `RUN_WRITE_RISK_TESTS=true`.
- Sensitive payroll and benefits data must be masked in summaries.
- All agent tool calls and RAG references should be logged.
