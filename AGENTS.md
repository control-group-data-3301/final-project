# AGENTS.md — Control Group

## Purpose and scope

This repository is the DATA 3301 (Fall 2026) final project, a Quarto website about the economics of California college towns. Follow these instructions throughout the repository. Read [the design guide](docs/STYLE_GUIDE.md) before changing website presentation. The [README](README.md) describes the research questions and setup.

## Ownership and structure

* `Omar/`: student housing demand and next-year rent.
* `Rayan/`: university cost burden and next-year burden.
* `Jaxon/`: restaurant composition and rent growth.
* `Braden/`: football performance and rent growth.
* Each directory contains `index.qmd` (report), `data/`, `scripts/`, `code/` (notebooks, code), and `figures/` (charts, graphs, etc.).
* Root `index.qmd`, `\_quarto.yml`, `styles.css`, `requirements.txt`, and `.github/workflows/publish.yml` are shared infrastructure.

Keep a research question's related edits scoped to the requested member's folder. Do not rewrite another member's report, invent their findings, or change shared research questions without explicit approval. Coordinate shared navigation, dependencies, styling and deployment changes. Preserve unrelated edits and use relative links with exact directory capitalization. 

Treat all four members equally. Derive current research context from the requested member’s files and instructions, not assumptions. Member-specific instructions belong in that member’s folder, not this root document.

## Research and reporting standards

Follow the Lab 8 reporting approach: lead with the answer or clearly mark findings as pending, then explain the question, data, methods, evaluation, findings, limitations, next steps and references. Show the thought process behind every decision and idea. Write for a data-illiterate reader who has not seen the notebook or does not know what is going on. Prefer plain explanations and meaningful captions over raw output.Put charts beside the claims they support, explain numerical results and compare them with meaningful benchmarks. Read the narrative standards in the style guide before drafting or revising reports.

* Use the course notebooks (if provided) and existing analysis as the primary methodological reference; explain and justify any new method.
* Preserve source URLs, variable definitions, units, geographic coverage, year alignment, join keys, exclusions and missing-data decisions. Do not silently substitute reconstructed or estimated data for raw observations.
* Do not invent results, citations, sample sizes or completed work. Mark proposed analyses as proposed. Recompute numerical claims from the corresponding data and scripts when changing analysis.
* For forecasting, respect chronological splits, audit feature availability and avoid leakage. Fit preprocessing on training data only. Compare against appropriate simple baselines and report holdout size, evaluation period and relevant metric units. Do not tune on the final test set.
* Separate prediction, association and causation. Explain small samples and proxy limitations. Include accurate source and tool/AI disclosures where required by the course.

Prefer Altair for data visualization, following the course notebooks and the visualization guidance in the style guide.

## Implementation and publishing

The root Quarto project renders the homepage and four reports into `\_site/`. Execution is disabled in `\_quarto.yml` for the current static reports; analysis outputs are generated separately. Do not enable execution globally without checking dependencies and CI. Inspect the current resource allowlist in `_quarto.yml` before adding links to supporting files. Apply the same publication policy to every member and add public resources deliberately when needed. Never publish confidential data, credentials, API keys or restricted source files.

Use Python scripts and notebooks for analysis, with paths relative to the repository or script location. Keep source inputs distinct from derived outputs; document how outputs are reproduced. Avoid adding dependencies unless needed. Update reports, tables and figures together when results change.

## Validation checklist

From the repository root, use the applicable commands:

```bash
python -m pip install -r requirements.txt
quarto render
quarto preview
```

Run the Python commands when updating results, not for unrelated documentation changes. Inspect rendered pages at desktop and mobile widths; verify navigation, figures, tables, math, citations and relative links. Check the diff for unrelated changes, secrets, generated site files and inconsistent reported metrics. If a tool or input is unavailable, state what could not be validated rather than claiming success.

## Git workflow

Work on a focused branch where practical; pull current changes before editing and use descriptive commits. Do not force-push, delete teammates' work or deploy without authorization. GitHub Actions renders and deploys on pushes to `main`. Do not commit `\_site/`, `.quarto/`, virtual environments or secrets. Summarize changed files, checks performed, assumptions and remaining limitations when handing work back.

