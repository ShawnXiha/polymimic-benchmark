# Restart Here

## Goal

Continue the polysaccharide-mimicry paper/package work from the current state.

## Current repo state

- Main manuscript: `paper.tex`
- Supplement: `supplementary.tex`
- Data package index: `data/README.md`
- Journal packs:
  - `Journal-of-Cheminformatics/`
  - `Bioinformatics-Advances/`
  - `BMC-Bioinformatics/`

## What is already done

- `data/README.md` is bilingual and describes raw data, processed data, methods, and results.
- Root `README.md` now mentions the publisher-facing data package.
- Three journal-specific folders exist with:
  - `title.tex`
  - `abstract.tex`
  - `cover-letter.tex`
  - `submission-package.tex`
  - `README.md`
- `submission-package.pdf` builds in each journal folder.
- `paper.tex` table widths were tightened.
- Recent typography cleanup reduced LaTeX warning noise.

## Important files

- `paper.tex`
- `paper.pdf`
- `supplementary.tex`
- `supplementary.pdf`
- `WORK_LOG.md`
- `data/MANIFEST.json`

## If resuming

1. Read `WORK_LOG.md`.
2. Read `paper.tex` and `data/README.md` if you need manuscript/context.
3. If you want more polish, focus on `paper.tex` abstract/introduction or journal wrapper fidelity.

## Suggested next actions

- Make the journal wrappers closer to the exact official submission class/style.
- Further refine `paper.tex` wording if you want fewer line-break compromises.
- Package a final release bundle if needed.
