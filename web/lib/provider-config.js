export function readProviderConfig(env = process.env) {
  return {
    provider: env.AI_PROVIDER || "openai-codex",
    model: env.AI_MODEL || "gpt-5.4",
    appUrl: env.NEXT_PUBLIC_APP_URL || "http://localhost:3000",
  };
}

export function normalizeGenresInput(input) {
  return String(input || "")
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);
}
