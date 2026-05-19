---
name: generator-first
description: Use when a task shows repeated code structure, repeated files, repeated screens, repeated tool wrappers, repeated tests, or legacy patterns that should be generated before custom code is added.
---

# Generator First

## Goal

Avoid hand-writing repeated structure. Build or extend a generator, wire it into the environment, then put custom behavior into explicit TODO or custom regions.

## When To Use

Use this skill when Boss sees:

- two or more similar files or modules,
- repeated CRUD or API patterns,
- repeated UI screens, forms, or routes,
- repeated MCP tools,
- repeated schema/model transforms,
- repeated tests or fixtures,
- a legacy codebase where new work mirrors existing structure.

## Steps

1. Identify the repeated pattern and its canonical example.
2. Decide generator input shape: config, schema, manifest, CLI args, or template variables.
3. Create or extend the generator.
4. Add a script or documented command so the generator is part of the local workflow.
5. Generate the repeated scaffold.
6. Add custom behavior only inside `TODO: <Mã todo>: <nội dung todo>` regions or explicit custom slots.
7. Verify the generator can be rerun without destroying custom work.

## Delegation

Boss may assign:

- Expert: generator design when the pattern is architectural or risky.
- Employee: implement and wire the generator.
- Intern: fill tiny generated TODO regions.

## Output

```text
Pattern:
Generator:
Command:
Generated files:
Custom TODO slots:
Verification:
```

