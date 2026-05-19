---
name: litellm-routing
description: Use when Boss needs to route Employee, Expert, or Intern work through the private LiteLLM server and handle Intern best-effort availability.
---

# LiteLLM Routing

## Goal

Route internal roles through the private LiteLLM server while treating Intern as optional capacity.

## Config

Runtime config lives in:

```text
config/litellm.example.json
```

MCP env:

```text
LLM_COMPANY_LITELLM_CONFIG=config/litellm.example.json
```

## Role Runtime

- Boss: Claude Sonnet in the IDE, direct interaction with the president.
- Expert: Claude Opus through LiteLLM, expensive, enabled when configured.
- Employee: Claude Haiku through LiteLLM, normal implementation worker.
- Intern: local LLM route through LiteLLM/Ollama when enabled; availability is best-effort.

## Steps

1. Call `department_runtime_status`.
2. Confirm the target role is enabled.
3. Delegate through `department-mcp`; the MCP dispatches to LiteLLM `/chat/completions`.
4. For Intern, treat disabled or unavailable as normal.
5. If Intern is unavailable, route work to Employee or shrink the task for Boss.
6. Record usage with `record_usage` when LiteLLM returns token usage.

## Output

```text
Role:
Runtime:
Model:
Available:
Fallback:
```
