# Reproducibility Checklist

Use this checklist to keep article reproduction work concrete and auditable.

## Evidence Map

Record:

- Article title, authors/source, publication date, URL/DOI if available.
- Target figures and tables selected for reproduction.
- Data sources used, with download links or local file names.
- Official code/data availability.
- Assumptions made because the article omits details.

## Figure/Table Match Status

Use one label per reproduced artifact:

- `exact`: values and visual form match the article within normal formatting tolerance.
- `close`: small numeric or visual differences remain, but conclusions match.
- `directional`: qualitative trend matches; exact values cannot be verified.
- `proxy`: recreated with substitute or simulated data because original data is unavailable.
- `blocked`: cannot reproduce without missing data, formulas, credentials, or paid access.

## Reproduction Report Structure

Use this outline for `outputs/reproduction_report.md`:

1. Summary
2. Article Claims Reproduced
3. Data and Environment
4. Methods Implemented
5. Figure Results
6. Table Results
7. Deviations and Assumptions
8. How to Rerun
9. Remaining Gaps

## Quality Bar

- Commands in the README must run from the project root.
- Generated paths must be relative to the project root.
- Randomness must use a fixed seed.
- Tables must include units and definitions where possible.
- Figures must include axis labels, legends, panel labels, and captions matching the article when known.
- Limitations must be explicit when data or methods are inferred.
