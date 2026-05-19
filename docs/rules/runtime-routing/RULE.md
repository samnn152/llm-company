# Runtime Routing Rule

- Employee and Expert are called through the user's private LiteLLM server.
- Default routing is Boss = Claude Sonnet, Expert = Claude Opus, Employee = Claude Haiku.
- Intern uses a local LLM route when available.
- Boss does not assume direct provider access for Employee or Expert.
- Department MCP must dispatch internal role work through LiteLLM, not through direct provider SDKs.
- Intern is best-effort and may be unavailable.
- Boss must check `department_runtime_status` before assigning work to Intern when availability matters.
- If Intern is unavailable, Boss should either keep the work with Employee or assign a smaller Employee task. Boss may do the tiny task directly only when delegation overhead is higher than the work.
- Intern unavailability is not a blocker unless the president explicitly requires Intern execution.
