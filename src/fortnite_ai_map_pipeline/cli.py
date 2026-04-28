from __future__ import annotations

import argparse
import json

from .client import AnthropicPipelineClient
from .pipeline import build_run_summary, create_run_directory, export_concepts, load_concepts
from .prompts import (
    build_analytics_diagnosis_prompt,
    build_concept_generation_prompt,
    build_metadata_prompt,
    build_retention_analysis_prompt,
)


def cmd_prompt_concepts(args: argparse.Namespace) -> int:
    print(build_concept_generation_prompt(count=args.count, genre=args.genre))
    return 0


def cmd_generate(args: argparse.Namespace) -> int:
    client = AnthropicPipelineClient(model=args.model)
    concepts = client.generate_concepts(count=args.count, genre=args.genre)
    run_dir = create_run_directory(args.output_dir)
    export_path = export_concepts(concepts, run_dir / "concepts.json")
    summary = build_run_summary(concepts)
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"Wrote concepts to {export_path}")
    print(f"Wrote summary to {run_dir / 'summary.json'}")
    return 0


def cmd_summarize(args: argparse.Namespace) -> int:
    concepts = load_concepts(args.input)
    print(json.dumps(build_run_summary(concepts, min_score=args.min_score), indent=2))
    return 0


def cmd_render_prompt(args: argparse.Namespace) -> int:
    concepts = load_concepts(args.input)
    concept = concepts[args.index]
    if args.kind == "retention":
        print(build_retention_analysis_prompt(concept))
    elif args.kind == "metadata":
        print(build_metadata_prompt(concept, target_audience=args.target_audience))
    else:
        print(build_analytics_diagnosis_prompt(
            concept,
            average_session_minutes=args.average_session_minutes,
            dropoff_timestamp=args.dropoff_timestamp,
            day2_return_rate=args.day2_return_rate,
            day7_return_rate=args.day7_return_rate,
        ))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fortnite-ai-pipeline")
    sub = parser.add_subparsers(dest="command", required=True)

    p_prompt = sub.add_parser("prompt-concepts", help="Render the concept generation prompt")
    p_prompt.add_argument("--genre", default="mixed")
    p_prompt.add_argument("--count", type=int, default=20)
    p_prompt.set_defaults(func=cmd_prompt_concepts)

    p_generate = sub.add_parser("generate", help="Run live concept generation via Anthropic")
    p_generate.add_argument("--genre", default="mixed")
    p_generate.add_argument("--count", type=int, default=20)
    p_generate.add_argument("--model", default="claude-sonnet-4-20250514")
    p_generate.add_argument("--output-dir", default="artifacts")
    p_generate.set_defaults(func=cmd_generate)

    p_summary = sub.add_parser("summarize", help="Summarize concepts JSON")
    p_summary.add_argument("input")
    p_summary.add_argument("--min-score", type=int, default=6)
    p_summary.set_defaults(func=cmd_summarize)

    p_render = sub.add_parser("render-prompt", help="Render retention/metadata/analytics prompts from a concept file")
    p_render.add_argument("input")
    p_render.add_argument("--index", type=int, default=0)
    p_render.add_argument("--kind", choices=["retention", "metadata", "analytics"], default="retention")
    p_render.add_argument("--target-audience", default="ages 10-16 and 17-25")
    p_render.add_argument("--average-session-minutes", type=float, default=8.3)
    p_render.add_argument("--dropoff-timestamp", default="4m 20s")
    p_render.add_argument("--day2-return-rate", type=float, default=18)
    p_render.add_argument("--day7-return-rate", type=float, default=6)
    p_render.set_defaults(func=cmd_render_prompt)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
