---
name: scoped-ui-brief
description: Use when Boss delegates UI work and must prevent double-reading Figma by converting design context into a scoped implementation brief.
---

# Scoped UI Brief

## Goal

Boss reads design once, decides the interpretation, then hands Employee a narrow UI brief.

## Steps

1. Read BA docs for feature behavior.
2. Read the relevant Figma frame, component, state, or asset.
3. Resolve BA vs design priority:
   - BA wins for behavior.
   - Design wins for layout, visual hierarchy, states, spacing, and interaction details.
4. Write a scoped UI brief.
5. List exact allowed design references.
6. Delegate implementation with `ui_brief` and `allowed_design_refs`.

## UI Brief Shape

```text
UI brief:
Layout:
Components:
States:
Copy:
Assets:
Responsive behavior:
Do not implement:
```

## Allowed Design Refs

Use exact names:

```text
Figma file:
Frame:
Component:
State:
Asset:
```

Employee may inspect only these refs. If more design context is needed, Employee reports back to Boss.

