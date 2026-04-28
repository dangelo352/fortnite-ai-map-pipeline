export function computeViabilityScore(concept) {
  let score = 0;
  if ((concept.target_session_minutes || 0) >= 15) score += 3;
  if (concept.monetization_potential === "high") score += 3;
  else if (concept.monetization_potential === "medium") score += 1;
  if (concept.verse_complexity !== "high") score += 2;
  if ((concept.asset_count_estimate || 999) <= 150) score += 2;
  return score;
}

export function estimateMonthlyRevenue({ monthlyPlayers, avgSessionMinutes, totalPlatformMinutes = 8_000_000_000, annualPoolUsd = 350_000_000 }) {
  const engagementMinutes = monthlyPlayers * avgSessionMinutes;
  const platformShare = engagementMinutes / totalPlatformMinutes;
  const monthlyPool = Math.round(annualPoolUsd / 12 / 100000) * 100000;
  return platformShare * monthlyPool;
}

export function enrichConcept(concept) {
  const viability_score = computeViabilityScore(concept);
  const estimated_monthly_revenue_usd = estimateMonthlyRevenue({
    monthlyPlayers: concept.estimated_monthly_players || 0,
    avgSessionMinutes: concept.target_session_minutes || 0,
  });
  return { ...concept, viability_score, estimated_monthly_revenue_usd };
}

export function rankConcepts(concepts) {
  return concepts.map(enrichConcept).sort((a, b) => {
    if (b.viability_score !== a.viability_score) return b.viability_score - a.viability_score;
    return b.estimated_monthly_revenue_usd - a.estimated_monthly_revenue_usd;
  });
}

export function buildVersePrompt(concept) {
  return `Write a Verse device scaffold for this Fortnite map concept.

Name: ${concept.map_name}
Core loop: ${concept.core_loop}
Progression: ${concept.progression_system}
Session target: ${concept.target_session_minutes} minutes

Include:
1. Main game manager device
2. Player tracking (join/leave/score)
3. Core loop timer
4. Basic progression system
5. End condition

Use @editable for all tunable values. Add comments explaining each section.`;
}

export function buildRetentionPrompt(concept) {
  return `Analyze this Fortnite map concept for retention risk.

${JSON.stringify(concept, null, 2)}

Evaluate:
1. The 30-second hook
2. The 3-minute wall
3. The 10-minute reward
4. Social stickiness
5. Return motivation

For each risk, suggest a specific Verse mechanic to fix it.`;
}

export function buildMetadataPrompt(concept) {
  return `Write optimized metadata for a Fortnite Creative map.

Map concept: ${JSON.stringify(concept, null, 2)}

Generate:
1. Map name (under 30 chars, includes searchable keyword)
2. Description (150 chars for preview, 500 chars full)
3. 8 tags
4. Thumbnail concept
5. Three A/B test variants for the name

Optimize for Fortnite's internal search algorithm.`;
}
