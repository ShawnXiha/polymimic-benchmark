from __future__ import annotations

"""CLI entry point for the Stage 1 baseline benchmark."""

import argparse
from pathlib import Path

from polymimic.eval.benchmark import run_benchmark


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    """Parse CLI arguments and write Stage 1 benchmark artifacts."""

    parser = argparse.ArgumentParser(description="Run baseline and method benchmark")
    parser.add_argument(
        "--train", type=Path, default=ROOT / "data/processed/train.jsonl"
    )
    parser.add_argument(
        "--query", type=Path, default=ROOT / "data/processed/validation.jsonl"
    )
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "results/stage1_baseline"
    )
    args = parser.parse_args()
    run_benchmark(args.train, args.query, args.output_dir)


if __name__ == "__main__":
    main()
