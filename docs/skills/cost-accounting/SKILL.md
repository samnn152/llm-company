---
name: cost-accounting
description: Use when Boss needs to record token usage, estimate model spend, or report savings compared with doing all work on the Boss model.
---

# Cost Accounting

## Goal

Track how many tokens the company spent and estimate whether delegating to Employee, Intern, or Expert saved money compared with using Boss for every task.

## Inputs

Use provider usage fields when available:

- input tokens,
- output tokens,
- role,
- assignment id,
- short label.

## MCP Tools

Use:

- `record_usage` after Boss work or delegated role work completes.
- `cost_report` before reporting spend or savings.

## Baseline

The baseline is:

```text
all tokens priced with the Boss model rate
```

Savings:

```text
boss_only_baseline_cost - actual_routed_cost
```

This can be negative when Expert is used heavily.

## Output

Report:

```text
Tokens:
Actual cost:
Boss-only baseline:
Estimated savings:
Notes:
```

