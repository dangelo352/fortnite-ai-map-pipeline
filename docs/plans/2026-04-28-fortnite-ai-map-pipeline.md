# Fortnite AI Map Pipeline Implementation Plan

> **For Hermes:** Use subagent-driven-development skill to implement this plan task-by-task.

**Goal:** Build a Python repo that turns the X article’s strategy into a reusable pipeline for generating Fortnite/UEFN map concepts, filtering winners, scaffolding Verse prompts/code requests, and running the publish/analytics iteration loop.

**Architecture:** A small Python package with pure scoring/prompt modules, an optional Anthropic-backed generation layer, and a CLI for batch generation. Keep most logic deterministic and testable without live API calls.

**Tech Stack:** Python 3.11+, dataclasses, argparse, json, pathlib, pytest, optional anthropic SDK.

---

### Task 1: Create project metadata and test harness
- Create `pyproject.toml`
- Create `README.md`
- Create `tests/`
- Add pytest config and console entrypoint target

### Task 2: Write failing tests for concept scoring and filtering
- Create `tests/test_scoring.py`
- Cover viability scoring
- Cover winner filtering and ordering
- Cover portfolio summary math helpers

### Task 3: Write failing tests for prompt generation
- Create `tests/test_prompts.py`
- Cover concept prompt, retention prompt, metadata prompt, and analytics prompt builders

### Task 4: Implement data models and pure scoring logic
- Create `src/fortnite_ai_map_pipeline/models.py`
- Create `src/fortnite_ai_map_pipeline/scoring.py`
- Pass `tests/test_scoring.py`

### Task 5: Implement prompt builders
- Create `src/fortnite_ai_map_pipeline/prompts.py`
- Pass `tests/test_prompts.py`

### Task 6: Implement batch orchestration helpers
- Create `src/fortnite_ai_map_pipeline/pipeline.py`
- Support run folder creation, concept export, winner export, and summary generation

### Task 7: Implement optional Anthropic integration and CLI
- Create `src/fortnite_ai_map_pipeline/client.py`
- Create `src/fortnite_ai_map_pipeline/cli.py`
- Support dry-run prompt rendering even without API key

### Task 8: Add docs and starter config
- Add `.env.example`
- Add `examples/sample_concepts.json`
- Expand `README.md` with quickstart and architecture

### Task 9: Verify locally
- Run `pytest -q`
- Run one CLI smoke test locally
- Fix any failures

### Task 10: Create GitHub repo and push
- `gh repo create fortnite-ai-map-pipeline --public --source . --push`
- Verify remote URL
- Share repo link
