# Docs Layout

Documentation is the source of truth for agent behavior.

## Convention

Use kebab-case folder names.

```text
docs/
├── skills/
│   ├── SKILLS.md
│   └── <skill-name>/SKILL.md
├── rules/
│   ├── RULES.md
│   └── <rule-name>/RULE.md
└── workflows/
    ├── WORKFLOW.md
    └── <workflow-name>.md
```

## Examples

```text
docs/skills/document-intake/SKILL.md
docs/skills/generator-first/SKILL.md
docs/rules/context-discipline/RULE.md
docs/workflows/feature-delivery.md
docs/workflows/new-product.md
docs/workflows/legacy-task-intake.md
```

Skill, rule, and workflow registries must stay under `docs/`. Do not create root-level `SKILLS.md`, `RULES.md`, `RULE.md`, or `WORKFLOW.md`.
