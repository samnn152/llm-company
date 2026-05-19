# Skills Registry

This registry lives under `docs/skills` so IDE agents can discover skills as documentation, not as source code.

## Folder Convention

Each skill uses kebab-case:

```text
docs/skills/<skill-name>/SKILL.md
```

Examples:

- `docs/skills/boss-operating-loop/SKILL.md`
- `docs/skills/document-intake/SKILL.md`

## Registry

| Skill | Load When | File |
| --- | --- | --- |
| Boss Operating Loop | Starting any non-trivial IDE coding session as Boss | `docs/skills/boss-operating-loop/SKILL.md` |
| Document Intake | Reading Jira, Figma, Confluence, GitLab, specs, designs, or local docs | `docs/skills/document-intake/SKILL.md` |
| Department Delegation | Assigning work to Expert, Employee, or Intern through MCP | `docs/skills/department-delegation/SKILL.md` |
| LiteLLM Routing | Routing Employee, Expert, or Intern through a private LiteLLM server and handling Intern availability | `docs/skills/litellm-routing/SKILL.md` |
| Scoped UI Brief | Delegating UI work without double-reading Figma or creating conflicting design interpretations | `docs/skills/scoped-ui-brief/SKILL.md` |
| Generator First | Detecting repeated code structure and building or extending a generator before custom code | `docs/skills/generator-first/SKILL.md` |
| Context Extraction Tools | Writing local extraction/cache tools to reduce repeated documentation MCP calls | `docs/skills/context-extraction-tools/SKILL.md` |
| TDD Boss Review | Writing tests before delegation and verifying Employee or Intern code through TDD | `docs/skills/tdd-boss-review/SKILL.md` |
| Frustration Control | Avoiding endless Boss-Employee loops with retry and takeover thresholds | `docs/skills/frustration-control/SKILL.md` |
| Cost Accounting | Recording token usage and estimating savings compared with using Boss for all work | `docs/skills/cost-accounting/SKILL.md` |
| Implementation Review | Reviewing code, delegated output, diffs, tests, or readiness | `docs/skills/implementation-review/SKILL.md` |

## Skill Shape

Every skill folder should contain:

```text
docs/skills/<skill-name>/
├── SKILL.md
└── references/        # optional
```

Use this `SKILL.md` shape:

```markdown
---
name: skill-name
description: Use when ...
---

# Skill Name

## Goal

## When To Use

## Steps

## Output
```
