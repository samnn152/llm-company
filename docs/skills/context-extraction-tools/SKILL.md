---
name: context-extraction-tools
description: Use when Boss can save tokens, latency, or repeated MCP calls by writing local tools that extract, normalize, cache, or summarize Jira, Figma, Confluence, GitLab, or codebase context before delegation.
---

# Context Extraction Tools

## Goal

Avoid repeatedly calling documentation MCPs for the same raw context. Build small local tools that extract the exact context Boss needs, then feed the result into tests, UI briefs, TODO maps, and department assignments.

## When To Use

Use this skill when:

- the same Jira/Figma/Confluence/GitLab source will be read multiple times,
- Boss needs to compare BA docs with design or code,
- a large document must be filtered into acceptance criteria,
- a Figma file has many frames but only a few named states matter,
- codebase style needs to be indexed before generator work,
- repeated context reads are increasing token cost or latency.

## Tool Shape

Prefer repo-local scripts or generators stored centrally:

```text
tools/
├── registry.json
└── extractors/
    └── <source>-<purpose>/
        ├── README.md
        └── <tool-file>
```

Before creating a new tool, inspect `tools/registry.json`. If a similar tool exists, extend or merge it.

Output should be structured:

```text
source:
source_id:
retrieved_at:
summary:
acceptance_criteria:
ui_brief:
allowed_design_refs:
affected_files:
open_questions:
```

## Rules

- Keep tools deterministic.
- Keep outputs small and scoped.
- Include source references.
- Cache outputs only when source version is known.
- Refresh when source version changes.
- Register reusable tools in `tools/registry.json`.
- Feed extracted packets into department MCP; do not let Employee/Intern reread broad sources.

## Output

Report:

```text
Extractor:
Inputs:
Output packet:
Refresh rule:
Saved repeated reads:
```
