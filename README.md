# Website Link: https://control-group-data-3301.github.io/final-project/

# The Economics of California College Towns

**Control Group | DATA 3301 | Fall 2026**

## Project overview

Our project investigates how the economic stability of California college towns is expected to change over time. We examine how student housing demand, university affordability, local restaurant composition, and college football performance relate to rental prices or educational cost burden. Each individual analysis evaluates whether its predictors improve on a simple benchmark. These outcomes capture selected aspects of economic stability rather than a comprehensive measure of it.

## Research questions

- **[Does the ratio of off-campus and commuting undergraduate students per renter-occupied housing unit predict next year’s rent?](./Omar/):** 

- **[Does current university cost burden predict next year’s burden at California public universities?](./Rayan/):** 

- **[Does a change in the fast-food to full-service restaurant ratio predict rent growth?](./Jaxon/):**

- **[Does a college football team’s win percentage predict next year’s rent growth?](./Braden/):** 

## Repository organization

Each member owns their named folder (`Braden/`, `Jaxon/`, `Omar/`, `Rayan/`), with an `index.qmd` for their individual report and `data/`, `code/`, `scripts/`, and `figures/` for supporting files.

The root [`index.qmd`](./index.qmd) is the website homepage and contains the combined project report. Its supporting files live in [`Combined/`](./Combined/), beside `index.qmd`.

```text
index.qmd         <- Homepage and combined project report
Combined/
  data/           <- Combined dataset, data notes, and model results
  code/           <- Combined-model notebook
  scripts/        <- Script that generates the combined report outputs
  figures/        <- Interactive charts and PNG versions
MemberName/
  index.qmd       <- Individual written report (the page on the website)
  data/           <- Datasets used in analysis
  code/           <- Colab or Jupyter notebooks (.ipynb)
  scripts/        <- Python files (.py), if used
  figures/        <- Graphs and charts for your report
```

## Data and methods

The team uses Zillow rental estimates, federal higher education and Census data, university Common Data Sets, the USDA Food Environment Atlas, and college football records. Each report documents its own sources, preparation steps, model evaluation, findings and limitations. Methods and time windows differ by question.



## Getting started

### 1. Clone the repository

Cloning the repository creates a local copy of the project on your computer, allowing you to work on your report and preview the website.

Make sure you have [Git](https://git-scm.com/downloads), and [Quarto](https://quarto.org/docs/get-started/) installed. Also install [VS Code](https://code.visualstudio.com/) if you want to use it as an editor. 

Open VSCode's (or any other editor) terminal and run:

```bash
git clone https://github.com/control-group-data-3301/final-project.git
cd final-project
```

This downloads the repository and opens it.

### 2. Build the website locally

Install [Quarto](https://quarto.org/docs/get-started/) and optionally its VS Code extension. From the repository root:

```bash
quarto preview
```

To build the static site:

```bash
quarto render
```

This static site is in `_site/`. Python is only needed to regenerate code outputs, not to render the current reports. For example,

```bash
python -m pip install -r requirements.txt
python Omar/scripts/analyze.py
```

## Publishing

A GitHub Actions workflow automatically deploys the website on updates (pushes) to the `main` branch.

Deployed Website Link: https://control-group-data-3301.github.io/final-project/
