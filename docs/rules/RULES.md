# Rules Registry

This registry lives under `docs/rules` and points to focused rule modules.

## Folder Convention

Each rule group uses kebab-case:

```text
docs/rules/<rule-name>/RULE.md
```

Examples:

- `docs/rules/authority/RULE.md`
- `docs/rules/delegation/RULE.md`

## Priority

When instructions conflict, follow this order:

1. Direct instruction from the president.
2. `docs/rules/RULES.md`.
3. Rule modules under `docs/rules/*/RULE.md`.
4. `CLAUDE.md` or `AGENTS.md`.
5. Loaded skills and workflows.
6. Existing code conventions.

## Registry

| Rule | File |
| --- | --- |
| Authority | `docs/rules/authority/RULE.md` |
| MCP Boundaries | `docs/rules/mcp-boundaries/RULE.md` |
| Runtime Routing | `docs/rules/runtime-routing/RULE.md` |
| Context Discipline | `docs/rules/context-discipline/RULE.md` |
| Design Brief | `docs/rules/design-brief/RULE.md` |
| Delegation | `docs/rules/delegation/RULE.md` |
| Boss Frustration | `docs/rules/boss-frustration/RULE.md` |
| TDD Ownership | `docs/rules/tdd-ownership/RULE.md` |
| Cost Accounting | `docs/rules/cost-accounting/RULE.md` |
| Operating Economics | `docs/rules/operating-economics/RULE.md` |
| Context Extraction | `docs/rules/context-extraction/RULE.md` |
| Tool Registry | `docs/rules/tool-registry/RULE.md` |
| Coding Discipline | `docs/rules/coding-discipline/RULE.md` |
| Reporting | `docs/rules/reporting/RULE.md` |
