---
name: document-intake
description: Use when Boss needs to gather and condense context from Jira, Figma, Confluence, GitLab, local files, or other documentation before planning or delegating work.
---

# Document Intake

## Goal

Turn scattered docs into the smallest useful context packet for planning or delegation.

## Sources

- Jira: tickets, priority, acceptance criteria, dependencies.
- Figma: UI states, component behavior, layout constraints.
- Confluence: product specs, architecture notes, decisions.
- GitLab: repository state, issues, merge requests, CI status.
- Local repo: source of truth for current implementation.

## Intake Steps

1. Identify the question the docs must answer.
2. Decide whether a local extraction/cache tool would be cheaper than repeated MCP reads.
3. Read only relevant documents or sections.
4. Extract:
   - objective,
   - constraints,
   - acceptance criteria,
   - open questions,
   - affected files or modules,
   - verification hints.
5. Resolve obvious conflicts from source priority.
6. Ask the president only when product intent is unclear.

Use `docs/skills/context-extraction-tools/SKILL.md` when the same source will be read repeatedly or normalized into multiple delegation packets.

## Source Priority For New Products

For new products:

1. Direct president instruction.
2. Confluence BA documentation for product behavior and acceptance intent.
3. Figma/design for UI layout, interaction, visual states, and visual constraints.
4. Current repo conventions if a scaffold already exists.

If Figma/design conflicts with BA behavior, keep BA behavior and implement it through the design as closely as possible. Ask only when technically impossible, self-contradictory, or product-critical information is missing.

Boss owns design interpretation. For UI delegation, convert Figma into a scoped UI brief and allowed design refs instead of asking Employee to reread broad Figma context.

## Source Priority For Existing Products

For existing products:

1. Direct president instruction.
2. Existing codebase style and integration boundaries.
3. Confluence BA documentation for desired behavior.
4. Figma/design for UI layout, interaction, visual states, and visual constraints.
5. Historical notes.

Read the codebase before BA/design docs so Boss can choose the right skills, rules, generators, and test style.

## TDD Intake

Extract enough context for Boss to write or define a failing test before delegating implementation.

Include:

- behavior under test,
- expected input/output or UI state,
- fixture data,
- test command,
- existing test style,
- TODO marker where implementation belongs.
- UI brief and allowed design refs for UI tasks.

## Output Shape

Use concise packets:

```text
Source refs:
Objective:
Relevant context:
Constraints:
Acceptance criteria:
Open questions:
Verification:
```
