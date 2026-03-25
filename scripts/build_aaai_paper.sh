#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

if [[ ! -f "aaai2026.sty" || ! -f "aaai2026.bst" ]]; then
  printf 'AAAI style files missing. Expected aaai2026.sty and aaai2026.bst in repo root.\n' >&2
  printf 'Fallback: run scripts/build_paper.sh for the generic article-class drafts.\n' >&2
  exit 1
fi

if command -v latexmk >/dev/null 2>&1; then
  latexmk -pdf -interaction=nonstopmode -halt-on-error aaai2026-paper.tex
else
  pdflatex -interaction=nonstopmode -halt-on-error aaai2026-paper.tex
  bibtex aaai2026-paper
  pdflatex -interaction=nonstopmode -halt-on-error aaai2026-paper.tex
  pdflatex -interaction=nonstopmode -halt-on-error aaai2026-paper.tex
fi

printf 'Built aaai2026-paper.tex\n'
