from fortnite_ai_map_pipeline.models import MapConcept
from fortnite_ai_map_pipeline.scoring import (
    compute_viability_score,
    filter_winners,
    estimate_monthly_revenue,
    summarize_portfolio,
)


def make_concept(**overrides):
    base = dict(
        map_name="Storm Sprint",
        theme="survival race",
        core_loop="survive a hazard wave every 60 seconds",
        retention_hook="players unlock evolving hazards and stay to beat friends",
        social_mechanic="invite friends to survive longer together",
        progression_system="wave unlocks and cosmetics",
        verse_complexity="medium",
        asset_count_estimate=120,
        target_session_minutes=18,
        risk_factors=["weak onboarding", "flat late game", "poor replay tension"],
        monetization_potential="high",
        estimated_monthly_players=50000,
    )
    base.update(overrides)
    return MapConcept(**base)


def test_compute_viability_score_rewards_retention_monetization_and_low_asset_count():
    concept = make_concept()

    score = compute_viability_score(concept)

    assert score == 10


def test_compute_viability_score_penalizes_high_complexity_and_low_session_length():
    concept = make_concept(
        target_session_minutes=8,
        monetization_potential="low",
        verse_complexity="high",
        asset_count_estimate=250,
    )

    score = compute_viability_score(concept)

    assert score == 0


def test_filter_winners_keeps_only_concepts_above_threshold_sorted_best_first():
    weak = make_concept(map_name="Weak", target_session_minutes=8, monetization_potential="low", verse_complexity="high", asset_count_estimate=250)
    medium = make_concept(map_name="Medium", monetization_potential="medium", target_session_minutes=15, asset_count_estimate=149)
    strong = make_concept(map_name="Strong", monetization_potential="high", target_session_minutes=24, asset_count_estimate=90)

    winners = filter_winners([weak, medium, strong], min_score=6)

    assert [c.map_name for c in winners] == ["Strong", "Medium"]
    assert winners[0].viability_score >= winners[1].viability_score


def test_estimate_monthly_revenue_uses_engagement_share_math():
    revenue = estimate_monthly_revenue(
        monthly_players=50000,
        avg_session_minutes=12,
        total_platform_minutes=8_000_000_000,
        annual_pool_usd=350_000_000,
    )

    assert round(revenue, 0) == 2190


def test_summarize_portfolio_aggregates_revenue_and_concept_counts():
    concepts = [
        make_concept(map_name="A", estimated_monthly_players=50000),
        make_concept(map_name="B", estimated_monthly_players=25000, target_session_minutes=10, monetization_potential="medium"),
    ]

    summary = summarize_portfolio(concepts)

    assert summary["concept_count"] == 2
    assert summary["estimated_total_monthly_revenue_usd"] > 3000
    assert summary["top_concept_name"] == "A"
