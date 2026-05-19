from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


DEFAULT_PERSONAS_PATH = Path(__file__).resolve().parents[3] / "config" / "personas.json"


@dataclass(frozen=True)
class Persona:
    key: str
    display_name: str
    mission: str
    strengths: tuple[str, ...]
    limits: tuple[str, ...]
    default_tone: str

    @classmethod
    def from_dict(cls, key: str, payload: dict[str, Any]) -> "Persona":
        return cls(
            key=key,
            display_name=str(payload["display_name"]),
            mission=str(payload["mission"]),
            strengths=tuple(str(item) for item in payload.get("strengths", [])),
            limits=tuple(str(item) for item in payload.get("limits", [])),
            default_tone=str(payload.get("default_tone", "")),
        )


def load_personas(path: Path = DEFAULT_PERSONAS_PATH) -> dict[str, Persona]:
    with path.open("r", encoding="utf-8") as handle:
        raw = json.load(handle)
    return {key: Persona.from_dict(key, value) for key, value in raw.items()}

