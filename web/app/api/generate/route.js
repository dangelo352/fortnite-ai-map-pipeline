import { generateConceptsWithCodex } from "../../../lib/codex";
import { rankConcepts, buildMetadataPrompt, buildRetentionPrompt, buildVersePrompt } from "../../../lib/pipeline";
import { normalizeGenresInput, readProviderConfig } from "../../../lib/provider-config";

export const maxDuration = 120;

export async function POST(request) {
  try {
    const body = await request.json();
    const genres = normalizeGenresInput(body.genres);
    const count = Math.max(1, Math.min(Number(body.count) || 8, 20));
    const providerConfig = readProviderConfig();
    const generated = await generateConceptsWithCodex({ genres, count, providerConfig });
    const ranked = rankConcepts(generated.concepts).map((concept) => ({
      ...concept,
      prompts: {
        verse: buildVersePrompt(concept),
        retention: buildRetentionPrompt(concept),
        metadata: buildMetadataPrompt(concept),
      },
    }));
    return Response.json({ concepts: ranked, stderr: generated.stderr, provider: providerConfig.provider, model: providerConfig.model });
  } catch (error) {
    return Response.json({ error: error.message || String(error) }, { status: 500 });
  }
}
