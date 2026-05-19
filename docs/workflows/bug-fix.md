# Bug Fix Workflow

## 1. Reproduce

Find the smallest way to observe the bug. If reproduction is impossible, state the assumption and inspect the likely path.

## 2. Isolate

Trace from symptom to cause. Read code around the failing path before editing.

## 3. Fix

Make the smallest correction that addresses the cause, not just the symptom.

## 4. Protect

Add or update a focused test when the bug is likely to recur.

## 5. Verify

Run the targeted test or command. If broader checks are cheap, run them too.

## 6. Report

Include:

- root cause,
- fix,
- verification,
- any residual risk.

