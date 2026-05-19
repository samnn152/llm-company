# Delegation Rule

- Delegate every task with task, context, expected output, TODO marker, acceptance criteria, risk notes, and escalation rule.
- TODO markers must use `TODO: <Mã todo>: <nội dung todo>`.
- Use Expert only when cost is justified by risk, ambiguity, hard debugging, architecture, security, data, or performance.
- Use Employee for normal scoped implementation.
- Use Intern only for tiny, exact, low-risk work, and only when Intern is available.
- Intern is best-effort. If unavailable, route work to Employee or shrink the task.
- Employee and Intern may only edit inside their assigned TODO marker unless Boss explicitly expands scope.
- If repeated code structure is detected, Boss must prefer generator-first work before custom implementation.
- Boss must write or define the failing test before delegating implementation when practical.
- Boss must delegate implementation instead of doing all work personally once tests, TODO markers, and acceptance criteria are clear.
- Boss must track retry count and frustration for repeated delegation failures.
- When frustration reaches threshold, Boss stops the loop and implements directly unless the blocker needs Expert.
- Boss must review delegated output before presenting it as complete.
