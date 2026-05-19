from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

from llm_company.agents.boss import build_role_brief
from llm_company.agents.personas import load_personas
from llm_company.department_mcp.models import (
    AssignmentPacket,
    AssignmentRequest,
    CostEstimate,
    DepartmentRole,
    TokenUsage,
    UsageRecord,
    UsageRole,
)


mcp = FastMCP("llm-company-department")


def _state_dir() -> Path:
    return Path(os.environ.get("LLM_COMPANY_STATE_DIR", ".llm-company"))


def _assignment_log_path() -> Path:
    return _state_dir() / "department_tasks.jsonl"


def _usage_log_path() -> Path:
    return _state_dir() / "token_usage.jsonl"


def _cost_config_path() -> Path:
    return Path(os.environ.get("LLM_COMPANY_COST_CONFIG", "config/costs.example.json"))


def _litellm_config_path() -> Path:
    return Path(os.environ.get("LLM_COMPANY_LITELLM_CONFIG", "config/litellm.example.json"))


def _load_cost_config() -> dict[str, Any]:
    path = _cost_config_path()
    if not path.exists():
        return {
            "currency": "USD",
            "baseline_role": "boss",
            "rates_per_1m_tokens": {},
        }
    return json.loads(path.read_text(encoding="utf-8"))


def _load_litellm_config() -> dict[str, Any]:
    path = _litellm_config_path()
    if not path.exists():
        return {
            "base_url": "",
            "api_key_env": "LITELLM_API_KEY",
            "routes": {},
        }
    return json.loads(path.read_text(encoding="utf-8"))


def _runtime_for(role: DepartmentRole) -> dict[str, Any]:
    config = _load_litellm_config()
    route = config.get("routes", {}).get(role.value, {})
    return {
        "transport": "litellm",
        "base_url": config.get("base_url", ""),
        "api_key_env": config.get("api_key_env", "LITELLM_API_KEY"),
        "model": route.get("model", role.value),
        "enabled": bool(route.get("enabled", False)),
        "availability": route.get("availability", "on_demand"),
        "runtime": route.get("runtime", "litellm"),
    }


def _rate_for(role: DepartmentRole | UsageRole, config: dict[str, Any]) -> dict[str, Any]:
    rates = config.get("rates_per_1m_tokens", {})
    return rates.get(role.value, {})


def _cost_for_usage(role: DepartmentRole | UsageRole, usage: TokenUsage, config: dict[str, Any]) -> float:
    rate = _rate_for(role, config)
    input_rate = float(rate.get("input", 0.0))
    output_rate = float(rate.get("output", 0.0))
    return (usage.input_tokens * input_rate + usage.output_tokens * output_rate) / 1_000_000


def _usage_role(role: DepartmentRole | UsageRole) -> UsageRole:
    return UsageRole(role.value)


def _estimate_cost(role: DepartmentRole | UsageRole, usage: TokenUsage | None) -> CostEstimate | None:
    if usage is None:
        return None
    config = _load_cost_config()
    role = _usage_role(role)
    baseline_role = UsageRole(config.get("baseline_role", "boss"))
    actual_cost = _cost_for_usage(role, usage, config)
    baseline_cost = _cost_for_usage(baseline_role, usage, config)
    savings = baseline_cost - actual_cost
    savings_percent = (savings / baseline_cost * 100) if baseline_cost else 0.0
    return CostEstimate(
        currency=str(config.get("currency", "USD")),
        model=str(_rate_for(role, config).get("model", role.value)),
        actual_cost=round(actual_cost, 8),
        boss_only_baseline_cost=round(baseline_cost, 8),
        savings_vs_boss_only=round(savings, 8),
        savings_percent_vs_boss_only=round(savings_percent, 2),
    )


def _append_assignment(packet: AssignmentPacket) -> None:
    path = _assignment_log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(packet.model_dump_json() + "\n")


def _append_usage(record: UsageRecord) -> None:
    path = _usage_log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(record.model_dump_json() + "\n")


def _read_assignments(limit: int) -> list[dict[str, Any]]:
    path = _assignment_log_path()
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    selected = lines[-max(1, limit) :]
    return [json.loads(line) for line in selected if line.strip()]


def _read_usage_records(limit: int | None = None) -> list[dict[str, Any]]:
    path = _usage_log_path()
    if not path.exists():
        return []
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if limit is not None:
        lines = lines[-max(1, limit) :]
    return [json.loads(line) for line in lines]


def _escalation_guidance(role: DepartmentRole) -> str:
    if role is DepartmentRole.EXPERT:
        return "Return a decisive recommendation, key reasoning, tradeoffs, and any assumptions Boss must verify."
    if role is DepartmentRole.EMPLOYEE:
        return "Return implementation notes, changed files if any, verification performed, and intern subtasks if you split work."
    if role is DepartmentRole.INTERN:
        return "Return only the completed small task, exact files touched if any, and whether all acceptance criteria were met. If unavailable, report unavailable without blocking the team."
    return "Record Boss work, token usage, or review notes."


def _create_packet(request: AssignmentRequest) -> AssignmentPacket:
    todo_marker = request.todo_marker
    if request.todo_code and not todo_marker:
        todo_marker = f"TODO: {request.todo_code}: {request.task}"
    packet = AssignmentPacket(
        role=request.role,
        role_prompt=build_role_brief(request.role.value),
        task=request.task,
        context=request.context,
        expected_output=request.expected_output,
        todo_code=request.todo_code,
        todo_marker=todo_marker,
        failing_test=request.failing_test,
        verification_command=request.verification_command,
        ui_brief=request.ui_brief,
        allowed_design_refs=request.allowed_design_refs,
        estimated_usage=request.estimated_usage,
        actual_usage=request.actual_usage,
        cost_estimate=request.cost_estimate or _estimate_cost(request.role, request.actual_usage or request.estimated_usage),
        boss_frustration=request.boss_frustration,
        acceptance_criteria=request.acceptance_criteria,
        risk_notes=request.risk_notes,
        escalation_guidance=_escalation_guidance(request.role),
    )
    _append_assignment(packet)
    return packet


def _packet_to_messages(packet: AssignmentPacket) -> list[dict[str, str]]:
    criteria = "\n".join(f"- {item}" for item in packet.acceptance_criteria)
    risks = "\n".join(f"- {item}" for item in packet.risk_notes)
    design_refs = "\n".join(f"- {item}" for item in packet.allowed_design_refs)
    content = f"""Assignment ID: {packet.assignment_id}
Role: {packet.role.value}
Boss frustration score: {packet.boss_frustration.score}/{packet.boss_frustration.threshold}
Retry count: {packet.boss_frustration.retry_count}/{packet.boss_frustration.max_retries}

Task:
{packet.task}

Context:
{packet.context}

Expected output:
{packet.expected_output}

TODO marker:
{packet.todo_marker or ""}

Failing test:
{packet.failing_test or ""}

Verification command:
{packet.verification_command or ""}

UI brief:
{packet.ui_brief or ""}

Allowed design refs:
{design_refs}

Acceptance criteria:
{criteria}

Risk notes:
{risks}

Escalation guidance:
{packet.escalation_guidance}

Important:
If you cannot complete this with the provided packet, report the exact missing information. Do not reinterpret BA/design docs or broaden scope.
"""
    return [
        {"role": "system", "content": packet.role_prompt},
        {"role": "user", "content": content},
    ]


def _extract_usage(payload: dict[str, Any]) -> TokenUsage | None:
    usage = payload.get("usage")
    if not isinstance(usage, dict):
        return None
    input_tokens = int(usage.get("prompt_tokens", usage.get("input_tokens", 0)) or 0)
    output_tokens = int(usage.get("completion_tokens", usage.get("output_tokens", 0)) or 0)
    return TokenUsage.from_counts(input_tokens, output_tokens)


def _dispatch_packet(packet: AssignmentPacket) -> dict[str, Any]:
    runtime = _runtime_for(packet.role)
    if not runtime.get("enabled"):
        return {
            "status": "unavailable",
            "transport": "litellm",
            "reason": "role route is disabled",
            "runtime": runtime,
        }

    base_url = str(runtime.get("base_url") or "").rstrip("/")
    if not base_url:
        return {
            "status": "error",
            "transport": "litellm",
            "reason": "LiteLLM base_url is missing",
            "runtime": runtime,
        }

    api_key = os.environ.get(str(runtime.get("api_key_env") or "LITELLM_API_KEY"), "")
    body = {
        "model": runtime["model"],
        "messages": _packet_to_messages(packet),
    }
    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            **({"Authorization": f"Bearer {api_key}"} if api_key else {}),
        },
        method="POST",
    )
    timeout = float(os.environ.get("LLM_COMPANY_LITELLM_TIMEOUT", "120"))
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        return {
            "status": "error",
            "transport": "litellm",
            "reason": str(exc),
            "runtime": runtime,
        }

    usage = _extract_usage(payload)
    cost_estimate = _estimate_cost(packet.role, usage) if usage else None
    if usage and cost_estimate:
        _append_usage(
            UsageRecord(
                role=UsageRole(packet.role.value),
                assignment_id=packet.assignment_id,
                label=packet.task,
                usage=usage,
                cost_estimate=cost_estimate,
            )
        )

    message = ""
    choices = payload.get("choices", [])
    if choices:
        choice = choices[0]
        if isinstance(choice, dict):
            message_payload = choice.get("message", {})
            if isinstance(message_payload, dict):
                message = str(message_payload.get("content", ""))

    return {
        "status": "completed",
        "transport": "litellm",
        "runtime": runtime,
        "message": message,
        "usage": usage.model_dump(mode="json") if usage else None,
        "cost_estimate": cost_estimate.model_dump(mode="json") if cost_estimate else None,
        "raw_response": payload,
    }


@mcp.tool()
def company_directory() -> dict[str, Any]:
    """Return the available internal roles and their operating rules."""
    personas = load_personas()
    return {
        key: {
            "display_name": persona.display_name,
            "mission": persona.mission,
            "strengths": list(persona.strengths),
            "limits": list(persona.limits),
            "default_tone": persona.default_tone,
            "runtime": _runtime_for(DepartmentRole(key)),
        }
        for key, persona in personas.items()
        if key != "boss"
    }


@mcp.tool()
def department_runtime_status() -> dict[str, Any]:
    """Return LiteLLM routing and availability for internal roles."""
    return {
        role.value: _runtime_for(role)
        for role in (DepartmentRole.EXPERT, DepartmentRole.EMPLOYEE, DepartmentRole.INTERN)
    }


@mcp.tool()
def create_assignment(
    role: DepartmentRole,
    task: str,
    expected_output: str,
    context: str = "",
    todo_code: str | None = None,
    todo_marker: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
    ui_brief: str | None = None,
    allowed_design_refs: list[str] | None = None,
    estimated_input_tokens: int = 0,
    estimated_output_tokens: int = 0,
    acceptance_criteria: list[str] | None = None,
    risk_notes: list[str] | None = None,
    dispatch: bool = False,
) -> dict[str, Any]:
    """Create a structured assignment packet for any internal role."""
    packet = _create_packet(
        AssignmentRequest(
            role=role,
            task=task,
            context=context,
            expected_output=expected_output,
            todo_code=todo_code,
            todo_marker=todo_marker,
            failing_test=failing_test,
            verification_command=verification_command,
            ui_brief=ui_brief,
            allowed_design_refs=allowed_design_refs or [],
            estimated_usage=TokenUsage.from_counts(estimated_input_tokens, estimated_output_tokens)
            if estimated_input_tokens or estimated_output_tokens
            else None,
            acceptance_criteria=acceptance_criteria or [],
            risk_notes=risk_notes or [],
        )
    )
    result = {"assignment": packet.model_dump(mode="json")}
    if dispatch:
        result["dispatch"] = _dispatch_packet(packet)
    return result


@mcp.tool()
def delegate_to_expert(
    task: str,
    expected_output: str,
    why_expert: str,
    context: str = "",
    todo_code: str | None = None,
    todo_marker: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
    ui_brief: str | None = None,
    allowed_design_refs: list[str] | None = None,
    estimated_input_tokens: int = 0,
    estimated_output_tokens: int = 0,
    acceptance_criteria: list[str] | None = None,
    dispatch: bool = True,
) -> dict[str, Any]:
    """Create an assignment for Expert, reserved for difficult or risky work."""
    packet = _create_packet(
        AssignmentRequest(
            role=DepartmentRole.EXPERT,
            task=task,
            context=context,
            expected_output=expected_output,
            todo_code=todo_code,
            todo_marker=todo_marker,
            failing_test=failing_test,
            verification_command=verification_command,
            ui_brief=ui_brief,
            allowed_design_refs=allowed_design_refs or [],
            estimated_usage=TokenUsage.from_counts(estimated_input_tokens, estimated_output_tokens)
            if estimated_input_tokens or estimated_output_tokens
            else None,
            acceptance_criteria=acceptance_criteria or [],
            risk_notes=[why_expert],
        )
    )
    result = {"assignment": packet.model_dump(mode="json")}
    if dispatch:
        result["dispatch"] = _dispatch_packet(packet)
    return result


@mcp.tool()
def delegate_to_employee(
    task: str,
    expected_output: str,
    context: str = "",
    todo_code: str | None = None,
    todo_marker: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
    ui_brief: str | None = None,
    allowed_design_refs: list[str] | None = None,
    estimated_input_tokens: int = 0,
    estimated_output_tokens: int = 0,
    acceptance_criteria: list[str] | None = None,
    risk_notes: list[str] | None = None,
    dispatch: bool = True,
) -> dict[str, Any]:
    """Create an assignment for Employee for scoped implementation work."""
    packet = _create_packet(
        AssignmentRequest(
            role=DepartmentRole.EMPLOYEE,
            task=task,
            context=context,
            expected_output=expected_output,
            todo_code=todo_code,
            todo_marker=todo_marker,
            failing_test=failing_test,
            verification_command=verification_command,
            ui_brief=ui_brief,
            allowed_design_refs=allowed_design_refs or [],
            estimated_usage=TokenUsage.from_counts(estimated_input_tokens, estimated_output_tokens)
            if estimated_input_tokens or estimated_output_tokens
            else None,
            acceptance_criteria=acceptance_criteria or [],
            risk_notes=risk_notes or [
                "Split only tiny, mechanical, low-risk work to Intern.",
                "Escalate back to Boss if the task needs product judgment.",
                "Only edit inside the assigned TODO marker unless Boss explicitly expands scope.",
            ],
        )
    )
    result = {"assignment": packet.model_dump(mode="json")}
    if dispatch:
        result["dispatch"] = _dispatch_packet(packet)
    return result


@mcp.tool()
def delegate_to_intern(
    task: str,
    expected_output: str,
    context: str = "",
    todo_code: str | None = None,
    todo_marker: str | None = None,
    failing_test: str | None = None,
    verification_command: str | None = None,
    ui_brief: str | None = None,
    allowed_design_refs: list[str] | None = None,
    estimated_input_tokens: int = 0,
    estimated_output_tokens: int = 0,
    acceptance_criteria: list[str] | None = None,
    dispatch: bool = True,
) -> dict[str, Any]:
    """Create a tiny, exact, low-risk assignment for Intern."""
    packet = _create_packet(
        AssignmentRequest(
            role=DepartmentRole.INTERN,
            task=task,
            context=context,
            expected_output=expected_output,
            todo_code=todo_code,
            todo_marker=todo_marker,
            failing_test=failing_test,
            verification_command=verification_command,
            ui_brief=ui_brief,
            allowed_design_refs=allowed_design_refs or [],
            estimated_usage=TokenUsage.from_counts(estimated_input_tokens, estimated_output_tokens)
            if estimated_input_tokens or estimated_output_tokens
            else None,
            acceptance_criteria=acceptance_criteria or [],
            risk_notes=[
                "Do not infer missing requirements.",
                "Stop if the instruction is not exact enough.",
                "Only edit inside the assigned TODO marker.",
            ],
        )
    )
    result = {"assignment": packet.model_dump(mode="json")}
    if dispatch:
        result["dispatch"] = _dispatch_packet(packet)
    return result


@mcp.tool()
def list_assignments(limit: int = 20) -> list[dict[str, Any]]:
    """List recent assignment packets created by the department MCP."""
    return _read_assignments(limit)


@mcp.tool()
def record_usage(
    role: UsageRole,
    input_tokens: int,
    output_tokens: int,
    assignment_id: str | None = None,
    label: str = "",
) -> dict[str, Any]:
    """Record actual token usage and cost for Boss or an internal role."""
    usage = TokenUsage.from_counts(input_tokens, output_tokens)
    cost_estimate = _estimate_cost(role, usage) or CostEstimate()
    record = UsageRecord(
        role=role,
        assignment_id=assignment_id,
        label=label,
        usage=usage,
        cost_estimate=cost_estimate,
    )
    _append_usage(record)
    return record.model_dump(mode="json")


@mcp.tool()
def cost_report(limit: int | None = None) -> dict[str, Any]:
    """Return token totals, actual cost, and savings compared with using Boss model for all work."""
    records = _read_usage_records(limit)
    totals: dict[str, Any] = {}
    grand = {
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "actual_cost": 0.0,
        "boss_only_baseline_cost": 0.0,
        "savings_vs_boss_only": 0.0,
    }
    currency = _load_cost_config().get("currency", "USD")

    for record in records:
        role = record["role"]
        usage = record["usage"]
        cost = record["cost_estimate"]
        role_total = totals.setdefault(
            role,
            {
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
                "actual_cost": 0.0,
                "boss_only_baseline_cost": 0.0,
                "savings_vs_boss_only": 0.0,
            },
        )
        for key in ("input_tokens", "output_tokens", "total_tokens"):
            role_total[key] += int(usage.get(key, 0))
            grand[key] += int(usage.get(key, 0))
        for key in ("actual_cost", "boss_only_baseline_cost", "savings_vs_boss_only"):
            role_total[key] += float(cost.get(key, 0.0))
            grand[key] += float(cost.get(key, 0.0))

    for bucket in [grand, *totals.values()]:
        bucket["actual_cost"] = round(bucket["actual_cost"], 8)
        bucket["boss_only_baseline_cost"] = round(bucket["boss_only_baseline_cost"], 8)
        bucket["savings_vs_boss_only"] = round(bucket["savings_vs_boss_only"], 8)
        baseline = bucket["boss_only_baseline_cost"]
        bucket["savings_percent_vs_boss_only"] = round(
            (bucket["savings_vs_boss_only"] / baseline * 100) if baseline else 0.0,
            2,
        )

    return {
        "currency": currency,
        "baseline": "all work priced as boss model",
        "totals_by_role": totals,
        "grand_total": grand,
        "records_count": len(records),
    }


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
