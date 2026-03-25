from __future__ import annotations

"""CLI entry point for Stage 4 family-representation ablations."""

import argparse
import json
from pathlib import Path

from polymimic.eval.benchmark import run_stage4_ablation
from polymimic.models.constraint_method import RerankerWeights


ROOT = Path(__file__).resolve().parents[1]


def _load_stage2_weights(path: Path) -> RerankerWeights:
    """Load the tuned reranker weights produced by Stage 2."""

    payload = json.loads(path.read_text(encoding="utf-8"))
    weights = payload.get("reranker_weights", {})
    return RerankerWeights(
        component_overlap=float(weights.get("component_overlap", 2.0)),
        family_match=float(weights.get("family_match", 1.5)),
        branch_similarity=float(weights.get("branch_similarity", 1.0)),
        motif_overlap=float(weights.get("motif_overlap", 1.0)),
        retrieval_score=float(weights.get("retrieval_score", 0.25)),
    )


def _parse_int_list(value: str) -> list[int]:
    """Parse a comma-separated integer seed list from the command line."""

    values = [item.strip() for item in value.split(",") if item.strip()]
    if not values:
        raise ValueError("Expected at least one integer seed")
    return [int(item) for item in values]


def main() -> None:
    """Run the Stage 4 ablation suite with the selected Stage 2 weights."""

    parser = argparse.ArgumentParser(
        description="Run Stage 4 ablation study for family-representation generation"
    )
    parser.add_argument(
        "--train", type=Path, default=ROOT / "data/processed/train.jsonl"
    )
    parser.add_argument(
        "--query", type=Path, default=ROOT / "data/processed/validation.jsonl"
    )
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "results/stage4_ablation"
    )
    parser.add_argument(
        "--stage2-best-config",
        type=Path,
        default=ROOT / "results/stage2_tuning/best_config.json",
    )
    parser.add_argument("--seeds", type=str, default="7,13,29")
    args = parser.parse_args()

    reranker_weights = _load_stage2_weights(args.stage2_best_config)
    seeds = _parse_int_list(args.seeds)
    run_stage4_ablation(
        train_path=args.train,
        query_path=args.query,
        output_dir=args.output_dir,
        seeds=seeds,
        reranker_weights=reranker_weights,
    )


if __name__ == "__main__":
    main()
