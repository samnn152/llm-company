---
name: tdd-boss-review
description: Use when Boss must define tests before implementation, delegate implementation, and verify Employee or Intern code through a TDD loop.
---

# TDD Boss Review

## Goal

Boss controls behavior through tests, not by personally implementing everything.

## Loop

1. Read BA/design/code context.
2. Define expected behavior.
3. Write or specify the failing test.
4. Add TODO markers for implementation slots.
5. Delegate implementation to Employee or Intern.
6. Run tests and inspect changes.
7. Accept, revise, or escalate.

## Test Ownership

Boss should write:

- acceptance tests for product behavior,
- integration tests for cross-module behavior,
- regression tests for legacy bugs,
- generator snapshot or stability tests when code generation is involved.

Employee may write supporting unit tests only when Boss assigns it explicitly.

## Delegation Packet Additions

Include:

```text
Failing test:
Verification command:
TODO marker:
Allowed implementation area:
Do not change:
```

## Review Criteria

- The assigned test passes.
- No unrelated tests regress.
- Changes stay inside the assigned TODO or approved files.
- Implementation follows team structure.
- No product behavior is invented beyond BA/design docs.

