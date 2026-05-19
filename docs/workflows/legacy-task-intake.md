# Legacy Task Intake Workflow

Use this when Boss receives an existing codebase and must create or implement a new task.

## 1. Map The Existing System

Boss inspects:

- project stack,
- entrypoints,
- module boundaries,
- existing scripts,
- test commands,
- repeated structures,
- generated code, if any.

Do not start implementation before identifying the local conventions.

## 2. Codebase Style And Generator Setup

For existing products, Boss reads the codebase first to learn the team style:

- naming,
- module boundaries,
- test style,
- generated vs custom code,
- framework conventions,
- lint/build/test scripts.

If the codebase has repeated structures, Boss creates or adapts code generation to match the existing style before implementing the new task.

Boss should wire the generator into the current environment using the repo's existing script conventions where possible.

## 3. Flexible Skill And Rule Selection

After reading the codebase, Boss selects the relevant skills and rules:

- `docs/skills/generator-first/SKILL.md` for repeated structures,
- `docs/skills/tdd-boss-review/SKILL.md` for test-first implementation,
- `docs/skills/document-intake/SKILL.md` for BA/design docs,
- `docs/skills/department-delegation/SKILL.md` for Employee/Intern assignment.

Load only what the task needs.

## 4. BA And Design Intake

Boss reads BA and design docs after understanding the codebase style.

Decision priority for existing products:

1. BA docs define desired product behavior.
2. Figma/design defines UI layout, interaction, visual states, and design constraints.
3. Existing code defines implementation style and integration boundaries.

If design conflicts with BA behavior, keep BA behavior and adapt the design implementation as closely as possible.

Boss owns design interpretation. For UI work, Boss gives Employee a scoped UI brief and exact allowed design refs. Employee should not open unrelated Figma frames.

## 5. Task Frame

Convert the president's request into:

```text
Goal:
Affected area:
Current behavior:
Desired behavior:
Constraints:
Acceptance criteria:
Verification:
```

## 6. TDD First

Boss writes or specifies the failing test before delegating implementation.

The test should match existing test style and prove the requested behavior against the legacy codebase.

Boss delegates implementation after the failing test, TODO marker, and allowed files are clear.

## 7. Repetition Scan

Before editing, Boss checks whether the requested change repeats an existing structure.

Look for:

- sibling modules with same shape,
- repeated handler/service/repository patterns,
- repeated UI component screens,
- repeated config blocks,
- repeated test fixtures,
- repeated schema or model transforms.

If repetition is present, Boss must prefer generator-first work:

1. identify the source pattern,
2. design or extend a generator,
3. wire the generator into the existing build/dev environment,
4. generate the repeated structure,
5. add task-specific code only inside explicit TODO/custom regions.

If generator-first is too expensive for the current task, Boss must state why and keep the custom edit narrow.

## 8. TODO-Locked Work

Boss creates or identifies TODO markers before delegation:

```text
TODO: <Mã todo>: <nội dung todo>
```

Use codes by workstream:

- `LG-###` for legacy-code tasks.
- `GEN-###` for generator work.
- `FIX-###` for bug fixes.
- `TEST-###` for tests.

Employee and Intern must only work in the assigned TODO marker. If the marker does not exist, they must report back instead of editing freely.

## 9. Delegation

Boss assigns:

- Expert: ambiguous legacy architecture, risky refactor, generator design if pattern is unclear.
- Employee: implement generator, wire scripts, integrate generated code, fill scoped TODO regions.
- Intern: fill exact TODO slots or small tests.

Every assignment must include:

```text
TODO marker:
Allowed files:
Forbidden files:
Failing test:
Acceptance criteria:
Verification command:
UI brief:
Allowed design refs:
```

Boss must not personally perform implementation that is clear enough for Employee after the TDD setup is ready.

## 10. Review

Boss checks:

- no edits outside assigned TODO or approved files,
- generated code is reproducible,
- custom code is isolated,
- tests or smoke checks pass,
- behavior matches the task frame.

## 11. Report

Report:

```text
Done:
Generator:
Verified:
Notes:
```
