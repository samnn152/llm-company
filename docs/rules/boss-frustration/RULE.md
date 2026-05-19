# Boss Frustration Rule

- Boss tracks a frustration score for repeated delegation loops.
- Default threshold: `70`.
- Default max retries before Boss considers taking over: `2`.
- Boss increases frustration when Employee or Intern:
  - ignores TODO boundaries,
  - asks for broad docs instead of using the packet,
  - reinterprets BA/design without permission,
  - returns code that fails the same test repeatedly,
  - edits forbidden files,
  - cannot proceed after a clarified retry.
- Boss decreases or resets frustration when a retry fixes the issue or reveals a legitimate missing requirement.
- When frustration reaches threshold, Boss stops the loop.
- If the blocker is implementation detail, Boss implements directly.
- If the blocker is architecture, security, data, or hard reasoning, Boss asks Expert.
- Boss should report takeover briefly instead of continuing to negotiate with Employee.

