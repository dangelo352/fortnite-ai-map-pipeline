from __future__ import annotations

import json

from .models import MapConcept

CONCEPT_SCHEMA = {
    "map_name": "string",
    "theme": "string",
    "core_loop": "string (what happens every 60 seconds)",
    "retention_hook": "string (why players stay 10+ min)",
    "social_mechanic": "string (why they invite friends)",
    "progression_system": "string",
    "verse_complexity": "low/medium/high",
    "asset_count_estimate": "integer",
    "target_session_minutes": "integer",
    "risk_factors": ["string", "string", "string"],
    "monetization_potential": "low/medium/high",
    "estimated_monthly_players": "integer",
}


def build_concept_generation_prompt(count: int, genre: str) -> str:
    return f"""Generate {count} unique Fortnite Creative map concepts for genre: {genre}.

Schema for each concept: {json.dumps(CONCEPT_SCHEMA, indent=2)}

Prioritize concepts where:
- target_session_minutes >= 15
- social_mechanic is specific and compelling
- monetization_potential is medium or high
- verse_complexity is not high (we want fast builds)

Return as JSON array of {count} objects."""


def build_verse_scaffold_prompt(concept: MapConcept) -> str:
    return f"""Write a Verse device scaffold for this Fortnite map concept.

Name: {concept.map_name}
Core loop: {concept.core_loop}
Progression: {concept.progression_system}
Session target: {concept.target_session_minutes} minutes

Include:
1. Main game manager device
2. Player tracking (join/leave/score)
3. Core loop timer
4. Basic progression system
5. End condition

Use @editable for all tunable values. Add comments explaining each section."""


def build_retention_analysis_prompt(concept: MapConcept) -> str:
    return f"""Analyze this Fortnite map concept for retention risk:

{json.dumps(concept.to_dict(), indent=2)}

Evaluate:
1. The 30-second hook — what happens in first 30 seconds?
2. The 3-minute wall — why would players quit at 3 min?
3. The 10-minute reward — what makes minute 10 feel earned?
4. Social stickiness — when do players think \"I need to show someone this\"?
5. Return motivation — what makes someone come back tomorrow?

For each risk, suggest a specific Verse mechanic to fix it."""


def build_metadata_prompt(concept: MapConcept, target_audience: str) -> str:
    return f"""Write optimized metadata for a Fortnite Creative map.

Map concept: {json.dumps(concept.to_dict(), indent=2)}
Target audience: {target_audience}

Generate:
1. Map name (under 30 chars, includes searchable keyword)
2. Description (150 chars for preview, 500 chars full)
3. 8 tags (mix of broad + specific)
4. Thumbnail concept (describe what image would get highest CTR)
5. Three A/B test variants for the name

Optimize for Fortnite's internal search algorithm. Prioritize discoverability over creativity."""


def build_analytics_diagnosis_prompt(
    concept: MapConcept,
    average_session_minutes: float,
    dropoff_timestamp: str,
    day2_return_rate: float,
    day7_return_rate: float,
) -> str:
    return f"""Here is my map analytics data:

Average session: {average_session_minutes} minutes
Drop-off spike: {dropoff_timestamp}
Return rate day 2: {day2_return_rate}%
Return rate day 7: {day7_return_rate}%

My map concept: {json.dumps(concept.to_dict(), indent=2)}

Diagnose what is happening at the drop-off point. Give me 5 specific Verse or design changes to push average session past 12 minutes. Prioritize changes that take under 2 hours to implement."""
