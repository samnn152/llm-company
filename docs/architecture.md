# Architecture

## Goal

The president talks only to Boss. Boss reads product and engineering context from external MCP servers, then delegates internal work through one department MCP.

Boss is not a department role. Boss runs in the IDE and talks directly with the president. The department MCP only manages internal roles: Expert, Employee, and Intern. Boss may still use the department MCP's accounting tools to record Boss token usage.

```text
President
   |
   v
Boss agent
   |
   |-- Jira MCP
   |-- Figma MCP
   |-- Confluence MCP
   |-- GitLab MCP
   |
   v
Department MCP
   |-- Expert
   |-- Employee
   `-- Intern
```

Default model profile:

- Boss: Claude Sonnet in the IDE.
- Expert: Claude Opus through the user's private LiteLLM server.
- Employee: Claude Haiku through the user's private LiteLLM server.
- Intern: local LLM through LiteLLM/Ollama when available.

Intern is best-effort and may be unavailable.

## Boss responsibilities

Boss owns the product conversation, planning, architecture, and delegation quality. Boss should include only the necessary documents in each assignment packet, because weaker agents should not have to infer missing intent from a full document dump.

Boss escalates to Expert when:

- the decision is hard to reverse,
- the cost of a wrong answer is high,
- the team is blocked after one concrete attempt,
- the work needs deep architecture, security, performance, or data reasoning,
- conflicting documents must be reconciled.

Boss delegates to Employee when the work is implementable with a clear plan and bounded context.

Boss delegates to Intern only for tiny tasks with exact files, exact behavior, and clear acceptance criteria.

Boss checks runtime availability before relying on Intern. If Intern is unavailable, Boss routes the work to Employee or shrinks the task.

Boss also owns the company workflow for two primary work types:

- **New product creation**: treat Confluence BA docs as the product source of truth, use design for UI decisions, define the first usable product slice, write tests, choose architecture, scan for repeated structure, create generators where useful, then delegate TODO-locked implementation.
- **Legacy task intake**: read the codebase first to learn team style, create matching generators when patterns repeat, select the right skills and rules, read BA/design docs, write tests, then assign work only inside explicit TODO markers.

Boss owns TDD. Boss writes or defines tests before implementation when practical, delegates implementation to Employee or Intern, then verifies returned code with tests and review. Boss should not hoard implementation work once the task is clear enough to delegate.

Boss also owns design interpretation. Boss reads Figma/design context and delegates UI work through a scoped UI brief plus exact allowed design references. Employee and Intern should not reread broad Figma context.

Boss owns operating economics. Boss should choose the cheapest reliable path: do tiny tasks directly, delegate clear implementation to Employee, reserve Expert for expensive-to-fail work, and use Intern only when available. If repeated MCP document reads are likely, Boss should create a small extraction/cache tool and feed the extracted packet into department MCP assignments.

Boss owns loop control. Employee builds UI from scoped packets: UI brief, allowed design refs, tests, TODO markers, and existing code style. Employee should not need broad BA/Figma access. If Boss-Employee retries become wasteful, Boss tracks frustration and takes over at threshold.

Implementation assignments must include:

```text
TODO: <Mã todo>: <nội dung todo>
```

Employee and Intern may only work inside their assigned TODO marker. If the marker is missing or too broad, they must report back to Boss.

When Boss sees repeated structure, the default policy is:

1. build or extend a code generator,
2. wire it into the local dev environment,
3. generate the repeated scaffold,
4. write custom code only inside generated custom slots or TODO regions.

## Department MCP

The department MCP is intentionally model-provider agnostic. It creates structured assignment packets that can later be routed to any LLM runtime.

In this template, each department tool returns:

- assignment id,
- target role,
- role prompt,
- task,
- context,
- deliverable format,
- TODO code and marker,
- failing test,
- verification command,
- UI brief,
- allowed design references,
- estimated or actual token usage,
- cost estimate versus Boss-only baseline,
- acceptance criteria,
- escalation guidance.

That makes the MCP useful before the actual model routing layer exists.

## Cost accounting

The department MCP tracks token usage for Boss and internal roles, but Boss is tracked only for accounting and baseline comparison. Boss is not assignable through department delegation tools. The MCP can produce a cost report comparing:

- **actual routed cost**: Boss, Expert, Employee, and Intern tokens priced by their configured model rates,
- **Boss-only baseline**: the same token volume priced as if every task used Boss's model.

Rates live in:

```text
config/costs.example.json
```

The MCP tools are:

- `record_usage`: record actual token usage for Boss or a delegated role.
- `cost_report`: summarize tokens, actual cost, Boss-only baseline cost, and estimated savings.
- `department_runtime_status`: inspect LiteLLM routes and Intern availability.

Delegation tools dispatch through LiteLLM by default:

- `delegate_to_expert`
- `delegate_to_employee`
- `delegate_to_intern`

`create_assignment` can create a packet without dispatching, but execution still belongs behind the LiteLLM route.

## Context extraction

External document MCPs remain sources of truth, but repeated raw reads are expensive. Boss may add local extraction tools to normalize context from Jira, Figma, Confluence, GitLab, or the codebase into compact packets.

Extraction tools should:

- cite source ids, design frame names, commit hashes, or file paths,
- output scoped BA/design/code packets,
- refresh when the source version changes,
- live under `tools/` and be registered in `tools/registry.json`,
- be merged or extended when a similar tool already exists,
- feed department MCP assignments.

They must not bypass the department MCP for internal role execution.

Savings can be negative when Expert is used heavily. Boss should report that honestly.
