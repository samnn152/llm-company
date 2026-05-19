---
name: frustration-control
description: Use when Boss needs to avoid endless Boss-Employee loops by tracking retry count, frustration score, and takeover or Expert escalation thresholds.
---

# Frustration Control

## Goal

Prevent wasteful loops between Boss and Employee.

## Default Scale

```text
0-29: normal delegation
30-49: clarify once
50-69: final retry with narrow instructions
70+: Boss takes over or asks Expert
```

## Score Events

Increase frustration:

- +15: Employee asks for broad BA/Figma access when packet is sufficient.
- +20: same failing test after retry.
- +20: edits outside TODO or allowed files.
- +25: reinterprets BA/design instead of reporting ambiguity.
- +30: breaks unrelated behavior.

Decrease frustration:

- -20: Employee identifies a real missing requirement.
- -30: retry passes tests and stays in scope.

## Takeover Rule

At `score >= threshold` or `retry_count > max_retries`:

- Boss implements directly if the remaining work is implementation detail.
- Boss asks Expert if the blocker is architectural, risky, or ambiguous.
- Boss does not send another vague retry.

## Output

```text
Frustration:
Retry count:
Reason:
Next action:
```

