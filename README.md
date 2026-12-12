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

## Project Code

The submission includes the original Python notebooks, and scripts that regenerate results from saved datasets.

### Source files and inputs

| Area | File | Purpose |
|---|---|---|
| Omar | [expanded_figures.py](Omar/scripts/expanded_figures.py), [report_comparison_figures.py](Omar/scripts/report_comparison_figures.py) | The first joins `expanded_college_historical.csv` and `expanded_zillow_historical.csv` in `Omar/data/`, fits the rent models, and exports scores, predictions, and charts. The second makes the report's comparison charts from those exports. |
| Omar | [expanded-analysis.ipynb](Omar/code/expanded-analysis.ipynb) | The ten-city modeling notebook. Run it from the first cell in Colab and upload the two expanded CSVs under the names `college_town_cleaned_historical.csv` and `zillow_cleaned_historical.csv` when prompted. |
| Omar | [student_demand_ratio.py](Omar/scripts/student_demand_ratio.py), [rent_prices.py](Omar/scripts/rent_prices.py), [historical-analysis.ipynb](Omar/code/historical-analysis.ipynb) | The two scripts prepare enrollment, housing, and Zillow rent inputs for the original five-city analysis. Run both before opening the notebook in Colab, then upload their two cleaned CSVs. The scripts expect local IPEDS ZIPs for 2021–2024 under `datasets/<year>/` and the city ZORI CSV under `datasets/`. Those raw files are missing from the repository. |
| Jaxon | [analyze.py](Jaxon/scripts/analyze.py), [Take_out_vs_Sit_Down.ipynb](Jaxon/code/Take_out_vs_Sit_Down.ipynb) | The script reruns the California and 488-county analyses and writes model scores and charts from the saved county tables. The original notebook downloads the USDA Food Environment Atlas and Zillow county rent data, joins them by county FIPS, and fits the original models. The [data notes](Jaxon/data/README.md) explain why the original 568-county comparison is available only as saved scores when using the supplied tables. |
| Braden | [reproduce.py](Braden/scripts/reproduce.py), [football-rent-notebook.ipynb](Braden/code/football-rent-notebook.ipynb) | The script recreates the model results, tables, and charts from `Braden/data/football_rent_analysis.csv`. The original Colab notebook collects and joins football records and rent data. Its Drive setup, 2015–2025 football JSON inputs, and Zillow snapshot requirements are documented in [Braden's README](Braden/README.md). |
| Combined | [analyze.py](Combined/scripts/analyze.py), [Combined_College_Town_Rent_Model.ipynb](Combined/code/Combined_College_Town_Rent_Model.ipynb) | The script reads `Combined/data/town_years.csv` and regenerates homepage model scores, summaries, and charts. The notebook builds the town-year table using Zillow, USDA, and embedded campus and income data. The [data notes](Combined/data/README.md) explain how the saved modeling table was recovered from notebook output. The nested `Combined/Combined/` copy is outside the run order. |

### Run order and dependencies

```bash
python -m pip install -r requirements.txt
python Omar/scripts/expanded_figures.py
python Omar/scripts/report_comparison_figures.py
python Jaxon/scripts/analyze.py
python Braden/scripts/reproduce.py
python Combined/scripts/analyze.py
```

Run the notebooks from the first cell in Jupyter or Colab, using Colab for the upload and Drive workflows.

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

This static site is in `_site/`. See [PROJECT CODE](#project-code) for the Python commands to regenerate analysis outputs before rendering.

## Publishing

A GitHub Actions workflow automatically deploys the website on updates (pushes) to the `main` branch.

Deployed Website Link: https://control-group-data-3301.github.io/final-project/
