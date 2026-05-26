---
name: reproduce-article-python
description: Reproduce academic papers, industry reports, blog posts, or data articles with Python. Use when the user provides an article/PDF/link/data appendix and asks for Python code, recreated main figures and tables, reproducibility notes, or a WeChat public-account article draft based on the reproduction.
---

# Reproduce Article Python

## Goal

Turn a provided article into a reproducible Python project that recreates its central empirical results, major figures, major tables, and a WeChat-ready explanatory article.

## Workflow

1. Ingest the article and attachments.
   - Accept PDF, HTML, Markdown, Word, images, tables, datasets, or links.
   - If a link or live source is required, browse and cite sources.
   - Extract the research question, hypotheses/claims, methods, data sources, figure list, table list, formulas, and required variables.
   - If the article omits data or code, state the gap and build the closest defensible reproduction with public/sample/simulated data only after labeling it clearly.

2. Create a project skeleton.
   - Prefer running `scripts/bootstrap_repro_project.py <project-dir> --title "<article title>"`.
   - Keep all user-facing outputs in `outputs/`.
   - Put source code in `src/`, notebooks in `notebooks/`, raw data in `data/raw/`, processed data in `data/processed/`, and notes in `notes/`.

3. Implement the reproduction.
   - Use Python first: pandas, numpy, scipy/statsmodels/sklearn, matplotlib/seaborn/plotly as appropriate.
   - Make scripts runnable from a clean checkout with deterministic paths.
   - Separate data loading, cleaning, analysis, plotting, and table export when the project is non-trivial.
   - Save every recreated figure as PNG and, when useful, SVG/PDF.
   - Save every recreated table as CSV and Markdown.
   - Prefer exact article labels, units, panel names, and ordering; note any deviations in `outputs/reproduction_report.md`.

4. Validate results.
   - Compare recreated numbers, trends, coefficients, ranks, and visual structure against the article.
   - Include a concise "match status" for each target figure/table: exact, close, directional, proxy, or blocked.
   - Run the reproduction command and fix errors before delivery.
   - When visual fidelity matters, inspect generated images manually or with an image/PDF render tool.

5. Write the WeChat article.
   - Draft `outputs/wechat_article.md` in Chinese unless the user requests another language.
   - Use a public-account style: clear title, short hook, article background, method in plain language, reproduced results, key figures/tables with captions, limitations, and practical takeaway.
   - Do not overclaim beyond the reproduced evidence.
   - Include image placeholders or relative paths to generated figures.
   - If the user asks to publish/send, use available integrations only after confirming account/API access and final content.

## Deliverables

Produce these files whenever feasible:

- `README.md`: how to install dependencies and rerun the reproduction.
- `requirements.txt` or `pyproject.toml`: pinned or minimally sufficient dependencies.
- `src/`: reusable Python modules.
- `notebooks/reproduction.ipynb`: optional exploratory narrative notebook.
- `outputs/figures/`: recreated main figures.
- `outputs/tables/`: recreated main tables.
- `outputs/reproduction_report.md`: evidence map, assumptions, match status, and gaps.
- `outputs/wechat_article.md`: WeChat public-account draft.

## Decision Rules

- If the article has official data/code, use it before alternatives.
- If official data is unavailable, search for public datasets only when browsing is allowed or required by the user request.
- If only a screenshot or scanned PDF is provided, extract text/tables with OCR or computer vision tools and document uncertainty.
- If a figure is conceptual rather than data-driven, recreate it with Python plotting or diagram tools and label it as conceptual.
- If the article requires domain-specific methods, implement standard versions from well-maintained libraries before hand-writing algorithms.
- If the user requests automatic WeChat publishing, distinguish drafting from publishing; publishing requires explicit credentials, API/channel access, and final approval.

## References

- Read `references/reproducibility-checklist.md` when planning or reviewing reproduction quality.
- Read `references/wechat-writing.md` before drafting the public-account article.
