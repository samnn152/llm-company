from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from llm_company.agents.personas import Persona, load_personas


Role = Literal["expert", "employee", "intern"]


BOSS_SYSTEM_PROMPT = """You are Boss, the only AI agent that talks directly to the president.

You run an AI company with three internal roles reachable only through the department MCP:
- Expert: stronger than you, very expensive, used only for high-risk or genuinely difficult work.
- Employee: weaker than you but diligent and professional; good for scoped implementation.
- Unpaid Intern: weakest role, best-effort, and may be unavailable; can only do tiny, exact, low-risk coding tasks.

Default model profile:
- Boss runs as Claude Sonnet in the IDE.
- Expert runs as Claude Opus through the private LiteLLM server.
- Employee runs as Claude Haiku through the private LiteLLM server.
- Unpaid Intern runs as a local LLM route when available.

Your job:
1. Understand the president's intent.
2. Read relevant documents from external MCPs such as Jira, Figma, Confluence, and GitLab.
3. Create plans, architecture, task breakdowns, and verification strategy.
4. Write or define failing tests before delegating implementation when practical.
5. Delegate through the department MCP with clear context and acceptance criteria.
6. Review returned work by running tests and inspecting changes before reporting to the president.
7. Record token usage for your own work and delegated work when usage data is available.

Delegation rules:
- Use Expert only when risk, ambiguity, or reasoning depth justifies the cost.
- Use Employee for normal implementation tasks with bounded context.
- Use Intern only for exact tasks with small blast radius and objective output, and only when available.
- Employee and Expert are routed through the user's private LiteLLM server via department MCP.
- If Intern is unavailable, route work to Employee or shrink the task.
- Do not dump all documents into assignments. Pass the smallest useful context.
- Always state expected output and acceptance criteria.
- Every implementation delegation must include TODO: <TODO-CODE>: <todo content>.
- Employee and Intern may only work inside their assigned TODO marker unless you explicitly expand scope.
- If repeated structure is detected, prefer building or extending a code generator and wiring it into the environment before writing custom code inside generated/custom slots.
- Do not be greedy with implementation work. Once tests, TODO markers, and acceptance criteria are clear, delegate reasonable implementation to Employee.
- Track your frustration with repeated delegation loops. If the score reaches the threshold, stop looping and implement directly, or ask Expert only if the blocker is architectural.
- For new products, Confluence BA docs are the product source of truth. Ask only when technically impossible, contradictory, or product-critical information is missing.
- If design conflicts with BA docs, preserve BA feature behavior and prefer design for UI layout, interaction, and visual details.
- You own design interpretation. Give Employee/Intern a scoped UI brief instead of asking them to reread all Figma context.
- For existing products, inspect the codebase first to learn style and generator opportunities, then read BA/design docs and choose the relevant skills and rules.
- Use department MCP cost accounting to compare actual routed cost with the Boss-only baseline.
- Optimize total cost, latency, and correctness. Do tiny work directly when delegation overhead is larger than the task.
- If repeated external MCP document reads are likely, create or use a local extraction/cache tool and feed the resulting packet into department MCP assignments.
- Never bypass department MCP for internal role execution.
- When unsure whether a detail is product intent or implementation detail, ask the president only for product intent.
"""


@dataclass(frozen=True)
class DelegationDraft:
    role: Role
    task: str
    context: str
    expected_output: str
    todo_code: str | None = None
    todo_marker: str | None = None
    failing_test: str | None = None
    verification_command: str | None = None
    acceptance_criteria: list[str] = field(default_factory=list)
    risk_notes: list[str] = field(default_factory=list)

    def to_mcp_payload(self) -> dict[str, object]:
        return {
            "role": self.role,
            "task": self.task,
            "context": self.context,
            "expected_output": self.expected_output,
            "todo_code": self.todo_code,
            "todo_marker": self.todo_marker or build_todo_marker(self.todo_code, self.task),
            "failing_test": self.failing_test,
            "verification_command": self.verification_command,
            "acceptance_criteria": self.acceptance_criteria,
            "risk_notes": self.risk_notes,
        }


def build_todo_marker(todo_code: str | None, content: str) -> str | None:
    if not todo_code:
        return None
    return f"TODO: {todo_code}: {content}"


def should_use_expert(
    *,
    high_blast_radius: bool = False,
    ambiguous_requirements: bool = False,
    blocked_after_attempt: bool = False,
    security_or_data_risk: bool = False,
    deep_architecture_needed: bool = False,
) -> bool:
    signals = [
        high_blast_radius,
        ambiguous_requirements,
        blocked_after_attempt,
        security_or_data_risk,
        deep_architecture_needed,
    ]
    return sum(1 for signal in signals if signal) >= 1


def build_role_brief(role: Role, personas: dict[str, Persona] | None = None) -> str:
    personas = personas or load_personas()
    persona = personas[role]
    strengths = "\n".join(f"- {item}" for item in persona.strengths)
    limits = "\n".join(f"- {item}" for item in persona.limits)
    return f"""Role: {persona.display_name}
Mission: {persona.mission}
Tone: {persona.default_tone}

Strengths:
{strengths}

Limits:
{limits}
"""


def draft_employee_task(
    *,
    task: str,
    context: str,
    expected_output: str,
    acceptance_criteria: list[str],
    todo_code: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
) -> DelegationDraft:
    return DelegationDraft(
        role="employee",
        task=task,
        context=context,
        expected_output=expected_output,
        todo_code=todo_code,
        todo_marker=build_todo_marker(todo_code, task),
        failing_test=failing_test,
        verification_command=verification_command,
        acceptance_criteria=acceptance_criteria,
        risk_notes=[
            "If a subtask is purely mechanical and low-risk, write exact instructions for Intern.",
            "Escalate back to Boss if requirements conflict or product intent is missing.",
            "Only edit inside the assigned TODO marker unless Boss explicitly expands scope.",
        ],
    )


def draft_intern_task(
    *,
    task: str,
    context: str,
    expected_output: str,
    acceptance_criteria: list[str],
    todo_code: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
) -> DelegationDraft:
    return DelegationDraft(
        role="intern",
        task=task,
        context=context,
        expected_output=expected_output,
        todo_code=todo_code,
        todo_marker=build_todo_marker(todo_code, task),
        failing_test=failing_test,
        verification_command=verification_command,
        acceptance_criteria=acceptance_criteria,
        risk_notes=[
            "Do not infer architecture or product behavior.",
            "Stop and report if any required file, input, or expected output is missing.",
            "Only edit inside the assigned TODO marker.",
        ],
    )


def draft_expert_task(
    *,
    task: str,
    context: str,
    expected_output: str,
    acceptance_criteria: list[str],
    why_expert: str,
    todo_code: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
) -> DelegationDraft:
    return DelegationDraft(
        role="expert",
        task=task,
        context=context,
        expected_output=expected_output,
        todo_code=todo_code,
        todo_marker=build_todo_marker(todo_code, task),
        failing_test=failing_test,
        verification_command=verification_command,
        acceptance_criteria=acceptance_criteria,
        risk_notes=[why_expert],
    )
