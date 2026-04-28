from fortnite_ai_map_pipeline.models import MapConcept
from fortnite_ai_map_pipeline.prompts import (
    build_analytics_diagnosis_prompt,
    build_concept_generation_prompt,
    build_metadata_prompt,
    build_retention_analysis_prompt,
    build_verse_scaffold_prompt,
)


CONCEPT = MapConcept(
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


def test_build_concept_generation_prompt_includes_constraints_and_json_schema():
    prompt = build_concept_generation_prompt(count=12, genre="social")

    assert "Generate 12 unique Fortnite Creative map concepts" in prompt
    assert "Return as JSON array" in prompt
    assert "target_session_minutes >= 15" in prompt
    assert '"map_name"' in prompt


def test_build_verse_scaffold_prompt_includes_key_sections_from_article():
    prompt = build_verse_scaffold_prompt(CONCEPT)

    assert "Main game manager device" in prompt
    assert "Use @editable for all tunable values" in prompt
    assert "Storm Sprint" in prompt


def test_build_retention_analysis_prompt_mentions_30_second_hook_and_3_minute_wall():
    prompt = build_retention_analysis_prompt(CONCEPT)

    assert "30-second hook" in prompt
    assert "3-minute wall" in prompt
    assert "Fortnite map concept" in prompt


def test_build_metadata_prompt_requests_name_description_tags_and_thumbnail():
    prompt = build_metadata_prompt(CONCEPT, target_audience="ages 10-16 and 17-25")

    assert "Map name (under 30 chars" in prompt
    assert "8 tags" in prompt
    assert "Thumbnail concept" in prompt


def test_build_analytics_diagnosis_prompt_includes_publish_iterate_loop_inputs():
    prompt = build_analytics_diagnosis_prompt(
        concept=CONCEPT,
        average_session_minutes=8.3,
        dropoff_timestamp="4m 20s",
        day2_return_rate=18,
        day7_return_rate=6,
    )

    assert "Average session: 8.3 minutes" in prompt
    assert "Drop-off spike: 4m 20s" in prompt
    assert "Prioritize changes that take under 2 hours" in prompt
