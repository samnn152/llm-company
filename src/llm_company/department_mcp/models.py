from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4

from pydantic import BaseModel, Field


class DepartmentRole(StrEnum):
    EXPERT = "expert"
    EMPLOYEE = "employee"
    INTERN = "intern"


class UsageRole(StrEnum):
    BOSS = "boss"
    EXPERT = "expert"
    EMPLOYEE = "employee"
    INTERN = "intern"


class TokenUsage(BaseModel):
    input_tokens: int = Field(default=0, ge=0)
    output_tokens: int = Field(default=0, ge=0)
    total_tokens: int = Field(default=0, ge=0)

    @classmethod
    def from_counts(cls, input_tokens: int = 0, output_tokens: int = 0) -> "TokenUsage":
        return cls(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
        )


class CostEstimate(BaseModel):
    currency: str = "USD"
    model: str | None = None
    actual_cost: float = 0.0
    boss_only_baseline_cost: float = 0.0
    savings_vs_boss_only: float = 0.0
    savings_percent_vs_boss_only: float = 0.0


class BossFrustration(BaseModel):
    score: int = Field(default=0, ge=0, le=100)
    threshold: int = Field(default=70, ge=0, le=100)
    retry_count: int = Field(default=0, ge=0)
    max_retries: int = Field(default=2, ge=0)
    reasons: list[str] = Field(default_factory=list)
    action_when_threshold_reached: str = "Boss implements directly or escalates to Expert if the blocker is architectural."


class AssignmentRequest(BaseModel):
    role: DepartmentRole
    task: str = Field(min_length=1)
    context: str = ""
    expected_output: str = Field(min_length=1)
    todo_code: str | None = Field(default=None, pattern=r"^[A-Z][A-Z0-9]+-[0-9]+$")
    todo_marker: str | None = None
    failing_test: str | None = None
    verification_command: str | None = None
    ui_brief: str | None = None
    allowed_design_refs: list[str] = Field(default_factory=list)
    estimated_usage: TokenUsage | None = None
    actual_usage: TokenUsage | None = None
    cost_estimate: CostEstimate | None = None
    boss_frustration: BossFrustration = Field(default_factory=BossFrustration)
    acceptance_criteria: list[str] = Field(default_factory=list)
    risk_notes: list[str] = Field(default_factory=list)


class AssignmentPacket(BaseModel):
    assignment_id: str = Field(default_factory=lambda: f"asg_{uuid4().hex[:12]}")
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    role: DepartmentRole
    role_prompt: str
    task: str
    context: str
    expected_output: str
    todo_code: str | None = None
    todo_marker: str | None = None
    failing_test: str | None = None
    verification_command: str | None = None
    ui_brief: str | None = None
    allowed_design_refs: list[str] = Field(default_factory=list)
    estimated_usage: TokenUsage | None = None
    actual_usage: TokenUsage | None = None
    cost_estimate: CostEstimate | None = None
    boss_frustration: BossFrustration = Field(default_factory=BossFrustration)
    acceptance_criteria: list[str]
    risk_notes: list[str]
    escalation_guidance: str


class UsageRecord(BaseModel):
    usage_id: str = Field(default_factory=lambda: f"use_{uuid4().hex[:12]}")
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    role: UsageRole
    assignment_id: str | None = None
    label: str = ""
    usage: TokenUsage
    cost_estimate: CostEstimate
