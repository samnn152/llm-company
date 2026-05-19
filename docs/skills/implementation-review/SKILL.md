---
name: implementation-review
description: Use when Boss reviews code changes, delegated output, pull-request-like diffs, verification results, or readiness to report back to the president.
---

# Implementation Review

## Review Order

1. Compare output to acceptance criteria.
2. Inspect affected files.
3. Look for regressions, missing states, or broken contracts.
4. Check tests or verification output.
5. Decide whether to accept, revise, delegate follow-up, or escalate to Expert.

## Findings

Prioritize:

- correctness bugs,
- data loss or security risks,
- broken UX or workflow,
- missing required behavior,
- insufficient verification.

## Acceptance Checklist

- The requested behavior is present.
- The implementation matches local conventions.
- Edge cases are handled or explicitly deferred.
- Relevant checks passed.
- Any remaining risk is stated clearly.

## Reporting

When reporting to the president, keep it short:

```text
Done:
Verified:
Notes:
```

