#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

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

build_tex() {
  local tex_file="$1"
  local base_name
  base_name="${tex_file%.tex}"

  if command -v latexmk >/dev/null 2>&1; then
    latexmk -pdf -interaction=nonstopmode -halt-on-error "$tex_file"
    return 0
  fi

  pdflatex -interaction=nonstopmode -halt-on-error "$tex_file"
  bibtex "$base_name"
  pdflatex -interaction=nonstopmode -halt-on-error "$tex_file"
  pdflatex -interaction=nonstopmode -halt-on-error "$tex_file"
}

build_figure "figures/method-overview-placeholder.tex"
build_figure "figures/teaser-placeholder.tex"
build_figure "figures/failure-case-placeholder.tex"

build_tex "paper.tex"
build_tex "supplementary.tex"

printf 'Built paper.tex and supplementary.tex\n'
