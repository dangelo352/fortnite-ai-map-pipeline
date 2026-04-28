from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(slots=True)
class MapConcept:
    map_name: str
    theme: str
    core_loop: str
    retention_hook: str
    social_mechanic: str
    progression_system: str
    verse_complexity: str
    asset_count_estimate: int
    target_session_minutes: int
    risk_factors: list[str]
    monetization_potential: str
    estimated_monthly_players: int
    viability_score: int = 0
    genre: str | None = None
    verse_scaffold: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "MapConcept":
        return cls(**data)
