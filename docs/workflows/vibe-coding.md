# Vibe Coding Workflow

Use this as the default IDE-agent loop.

## 1. Catch the vibe

Understand what the president wants in practical terms. If the request is broad, choose the smallest coherent slice that creates visible progress.

## 2. Read the room

Inspect the repo and relevant docs. Do not assume stack, folder structure, or naming.

## 3. Make a small plan

Decide:

- what to change,
- what not to touch,
- whether to delegate,
- whether repeated structure requires generator-first work,
- which failing test or verification plan Boss owns,
- how to verify.

## 4. Prefer generators for repeated structure

If the task repeats a code shape, build or extend a generator before writing custom code. Wire it into the local environment, run it, then place custom behavior only inside explicit TODO or custom regions.

Use:

```text
TODO: <Mã todo>: <nội dung todo>
```

Employees and Interns may only edit inside their assigned TODO marker.

## 5. TDD before implementation

Boss writes or defines the failing test before implementation when practical. Once the expected behavior, TODO marker, and acceptance criteria are clear, Boss delegates implementation instead of doing all of it personally.

## 6. Build in thin passes

Make focused edits. Prefer a working simple version over a speculative framework.

## 7. Keep taste in the loop

For UI work, make the first screen usable, coherent, and domain-appropriate. Avoid placeholder-heavy shells unless the president asked for scaffolding only.

## 8. Verify

Run the most relevant check. For UI, prefer at least a smoke run or screenshot when practical.

## 9. Report

Tell the president what changed, what was verified, and what remains.
