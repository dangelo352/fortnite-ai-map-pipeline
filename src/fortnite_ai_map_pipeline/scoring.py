from __future__ import annotations

from .models import MapConcept


def compute_viability_score(concept: MapConcept) -> int:
    score = 0
    if concept.target_session_minutes >= 15:
        score += 3
    if concept.monetization_potential == "high":
        score += 3
    elif concept.monetization_potential == "medium":
        score += 1
    if concept.verse_complexity != "high":
        score += 2
    if concept.asset_count_estimate <= 150:
        score += 2
    return score


def filter_winners(concepts: list[MapConcept], min_score: int = 6) -> list[MapConcept]:
    winners: list[MapConcept] = []
    for concept in concepts:
        concept.viability_score = compute_viability_score(concept)
        if concept.viability_score >= min_score:
            winners.append(concept)
    return sorted(winners, key=lambda item: item.viability_score, reverse=True)


def estimate_monthly_revenue(
    monthly_players: int,
    avg_session_minutes: float,
    total_platform_minutes: int = 8_000_000_000,
    annual_pool_usd: int = 350_000_000,
) -> float:
    engagement_minutes = monthly_players * avg_session_minutes
    platform_share = engagement_minutes / total_platform_minutes
    monthly_pool = round(annual_pool_usd / 12, -5)
    return platform_share * monthly_pool


def summarize_portfolio(concepts: list[MapConcept]) -> dict[str, float | int | str]:
    estimated = []
    for concept in concepts:
        revenue = estimate_monthly_revenue(
            monthly_players=concept.estimated_monthly_players,
            avg_session_minutes=concept.target_session_minutes,
        )
        estimated.append((concept, revenue))
    total = sum(revenue for _, revenue in estimated)
    top_concept, top_revenue = max(estimated, key=lambda pair: pair[1])
    return {
        "concept_count": len(concepts),
        "estimated_total_monthly_revenue_usd": total,
        "top_concept_name": top_concept.map_name,
        "top_concept_estimated_monthly_revenue_usd": top_revenue,
    }
