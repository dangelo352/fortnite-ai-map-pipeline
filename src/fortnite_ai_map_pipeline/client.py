from __future__ import annotations

import json
import os

from .models import MapConcept
from .prompts import build_concept_generation_prompt, build_verse_scaffold_prompt


class AnthropicPipelineClient:
    def __init__(self, api_key: str | None = None, model: str = "claude-sonnet-4-20250514") -> None:
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.model = model
        self._client = None

    def _load_client(self):
        if self._client is None:
            if not self.api_key:
                raise RuntimeError("ANTHROPIC_API_KEY is required for live generation")
            try:
                import anthropic
            except ImportError as exc:
                raise RuntimeError("Install optional dependency: pip install fortnite-ai-map-pipeline[ai]") from exc
            self._client = anthropic.Anthropic(api_key=self.api_key)
        return self._client

    def generate_concepts(self, count: int, genre: str) -> list[MapConcept]:
        client = self._load_client()
        prompt = build_concept_generation_prompt(count=count, genre=genre)
        response = client.messages.create(
            model=self.model,
            max_tokens=4000,
            messages=[{"role": "user", "content": prompt}],
        )
        payload = json.loads(response.content[0].text)
        return [MapConcept.from_dict(item) for item in payload]

    def generate_verse_scaffold(self, concept: MapConcept) -> str:
        client = self._load_client()
        prompt = build_verse_scaffold_prompt(concept)
        response = client.messages.create(
            model=self.model,
            max_tokens=3000,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.content[0].text
