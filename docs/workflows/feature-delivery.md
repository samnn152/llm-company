# Feature Delivery Workflow

## 1. Intake

Collect product intent, ticket criteria, design states, and affected modules.

## 2. Shape

Write a compact feature slice:

```text
User outcome:
In scope:
Out of scope:
Acceptance criteria:
Verification:
```

## 3. Architecture

Choose the smallest design that fits current conventions. Escalate to Expert if the feature changes core architecture, data model, security boundary, or performance profile.

## 4. Implementation

Implement in this order:

1. data/contracts,
2. core behavior,
3. UI or integration,
4. tests,
5. polish.

## 5. Review

Use `docs/skills/implementation-review/SKILL.md`.

## 6. Report

Summarize done work and verification.
