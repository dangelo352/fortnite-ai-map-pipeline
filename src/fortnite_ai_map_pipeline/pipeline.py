from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .models import MapConcept
from .scoring import filter_winners, summarize_portfolio


def create_run_directory(base_dir: str | Path = "artifacts") -> Path:
    stamp = datetime.now(UTC).strftime("%Y%m%d_%H%M%S")
    run_dir = Path(base_dir) / f"run_{stamp}"
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def export_concepts(concepts: list[MapConcept], output_path: str | Path) -> Path:
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps([c.to_dict() for c in concepts], indent=2))
    return output


def load_concepts(input_path: str | Path) -> list[MapConcept]:
    raw = json.loads(Path(input_path).read_text())
    return [MapConcept.from_dict(item) for item in raw]


def build_run_summary(concepts: list[MapConcept], min_score: int = 6) -> dict[str, Any]:
    winners = filter_winners(concepts, min_score=min_score)
    portfolio = summarize_portfolio(winners) if winners else {
        "concept_count": 0,
        "estimated_total_monthly_revenue_usd": 0,
        "top_concept_name": "",
        "top_concept_estimated_monthly_revenue_usd": 0,
    }
    return {
        "winner_count": len(winners),
        "winners": [winner.to_dict() for winner in winners],
        "portfolio_summary": portfolio,
    }
