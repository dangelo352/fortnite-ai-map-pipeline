import test from "node:test";
import assert from "node:assert/strict";
import { readProviderConfig, normalizeGenresInput } from "../lib/provider-config.js";

test("readProviderConfig defaults to codex provider and gpt-5.4", () => {
  const config = readProviderConfig({});
  assert.equal(config.provider, "openai-codex");
  assert.equal(config.model, "gpt-5.4");
});

test("normalizeGenresInput trims commas and whitespace", () => {
  assert.deepEqual(normalizeGenresInput("survival, social,  racing "), ["survival", "social", "racing"]);
});
