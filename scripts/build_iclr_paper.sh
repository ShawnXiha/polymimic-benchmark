#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

ICLR_STYLE_DIR="/home/qiang/project/foodsci/polysaccharides/PolysaccharideDeNovo/paper_draft/submission/iclr"
STYLE_FILE="$ICLR_STYLE_DIR/iclr2026_conference.sty"
BST_FILE="$ICLR_STYLE_DIR/iclr2026_conference.bst"

if [[ ! -f "$STYLE_FILE" || ! -f "$BST_FILE" ]]; then
  printf 'ICLR style files missing at expected path:\n%s\n%s\n' "$STYLE_FILE" "$BST_FILE" >&2
  exit 1
fi

export TEXINPUTS="$ICLR_STYLE_DIR:$ROOT_DIR:${TEXINPUTS:-}"
export BSTINPUTS="$ICLR_STYLE_DIR:${BSTINPUTS:-}"

build_figure() {
  local tex_file="$1"
  local tex_dir tex_name
  tex_dir="$(dirname "$tex_file")"
  tex_name="$(basename "$tex_file")"

  if command -v latexmk >/dev/null 2>&1; then
    (
      cd "$tex_dir"
      latexmk -pdf -interaction=nonstopmode -halt-on-error "$tex_name"
    )
    return 0
  fi

  (
    cd "$tex_dir"
    pdflatex -interaction=nonstopmode -halt-on-error "$tex_name"
  )
}

build_figure "figures/method-overview-placeholder.tex"
build_figure "figures/teaser-placeholder.tex"
build_figure "figures/failure-case-placeholder.tex"

if command -v latexmk >/dev/null 2>&1; then
  latexmk -pdf -interaction=nonstopmode -halt-on-error iclr2026-paper.tex
else
  pdflatex -interaction=nonstopmode -halt-on-error iclr2026-paper.tex
  bibtex iclr2026-paper
  pdflatex -interaction=nonstopmode -halt-on-error iclr2026-paper.tex
  pdflatex -interaction=nonstopmode -halt-on-error iclr2026-paper.tex
fi

printf 'Built iclr2026-paper.tex using style files from %s\n' "$ICLR_STYLE_DIR"
