# Submission Checklist

## Recommended venue order

1. `Bioinformatics Advances`
2. `BMC Bioinformatics`
3. `Journal of Cheminformatics`

## Why this order

- `Bioinformatics Advances` is currently the cleanest conceptual fit because the paper reads as a computational method plus reproducible benchmark/resource contribution for biological structure generation.
- `BMC Bioinformatics` is also plausible, especially if you want a more benchmark-and-method framing with a structured abstract.
- `Journal of Cheminformatics` is viable, but the current manuscript is biologically framed enough that the cheminformatics fit is slightly less direct unless you further emphasize representation, benchmark design, and generation methodology over domain-specific glycan biology context.

## Pre-submission checklist

- Confirm final target venue and submit the matching wrapper only.
- Re-read the wrapper `title.tex`, `abstract.tex`, and `cover-letter.tex` after any further manuscript edits.
- Verify that all claims remain limited to computational generation and structural/statistical mimicry.
- Verify that all mentions of transfer/generalization remain framed as bounded low-support-family transfer-stress unless you add a true held-out-family protocol.
- Verify that the main result numbers in the wrapper abstract still match `paper.tex`.
- Check whether the venue expects a data/code availability statement and add one if needed.
- Check whether the venue expects ethics, consent, competing interests, funding, and author-contribution statements.
- Decide whether the supplementary file should retain a bibliography section despite having no explicit citations.
- Do one visual pass on `paper.pdf` and `supplementary.pdf` for table width, caption breaks, and figure readability.

## Residual risks

- The method is now much clearer than before, but it is still closer to a strong benchmark-plus-method paper than to a deeply formal algorithm paper.
- `Mass utility` remains the main weakness. Reviewers may accept this if they buy the paper's narrower controllability claim.
- The supplement still has some non-blocking LaTeX box warnings.
- The paper is strongest when reviewed as a reproducible computational generation benchmark with a concrete architectural improvement, not as a biological discovery paper.
