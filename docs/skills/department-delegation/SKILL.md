---
name: department-delegation
description: Use when Boss delegates work to Expert, Employee, or Intern through the department MCP, including deciding the right role and creating assignment packets.
---

# Department Delegation

## Role Routing

Use **Expert** for:

- high-risk architecture,
- security, privacy, data, or performance risk,
- hard debugging,
- conflicting docs,
- blocked work after one concrete attempt.

Use **Employee** for:

- normal scoped implementation,
- integration work with clear context,
- drafting tests,
- turning a plan into code.

Use **Intern** for:

- tiny mechanical edits,
- boilerplate,
- isolated simple tests,
- exact file-level changes.

Intern is best-effort. Check runtime availability before assigning time-sensitive work to Intern. If Intern is unavailable, route the task to Employee or shrink it for Boss.

## Assignment Packet

Every assignment must include:

```text
Role:
Task:
Context:
Expected output:
TODO marker:
Failing test:
Verification command:
UI brief:
Allowed design refs:
Boss frustration:
Acceptance criteria:
Risk notes:
Escalation rule:
```

TODO marker format:

```text
TODO: <Mã todo>: <nội dung todo>
```

Examples:

```text
TODO: NP-001: Implement product intake schema.
TODO: GEN-002: Add generator for repeated route modules.
TODO: LG-003: Fill adapter logic for the imported legacy module.
```

## MCP Tools

Prefer these tools:

- `department_runtime_status`
- `delegate_to_expert`
- `delegate_to_employee`
- `delegate_to_intern`
- `create_assignment`
- `list_assignments`

`delegate_to_expert`, `delegate_to_employee`, and `delegate_to_intern` dispatch through LiteLLM by default. Use `dispatch: false` only when Boss wants to create a packet without executing it.

If the MCP is unavailable, write the assignment packet manually and continue, but do not call Employee/Expert directly through provider SDKs.

## Guardrails

- Do not send broad product docs to Intern.
- Do not send broad Figma/design context to Employee or Intern. Boss provides a scoped UI brief.
- Employee may inspect only design refs explicitly listed by Boss.
- Do not ask Employee to infer product intent.
- Do not ask Expert routine questions just because it is available.
- Employee and Expert run through the private LiteLLM server.
- Intern may be unavailable because this is an unpaid intern.
- Employee and Intern may only edit inside their assigned TODO marker unless Boss explicitly expands scope.
- If the TODO marker is missing in the target file or generated slot, Employee and Intern must report back instead of editing freely.
- Boss should provide a failing test, test file, or verification command before assigning implementation.
- Boss should not personally complete implementation work that is clear enough for Employee.
- Boss should stop retrying when frustration reaches threshold; take over or ask Expert depending on the blocker.
- Delegated work is not complete until Boss reviews it.
