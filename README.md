# The Economics of California College Towns

**Control Group | DATA 3301 | Fall 2026**

## Project overview

Our project investigates how the economic stability of California college towns is expected to change over time. We examine how student housing demand, university affordability, local restaurant composition, and college football performance relate to rental prices or educational cost burden. Each individual analysis evaluates whether its predictors improve on a simple benchmark. These outcomes capture selected aspects of economic stability rather than a comprehensive measure of it.

## Research questions

- **[Does the ratio of off-campus and commuting undergraduate students per renter-occupied housing unit predict next year’s rent?](Omar/index.qmd):** 

- **[Does current university cost burden predict next year’s burden at California public universities?](Rayan/index.qmd):** 


- **[Does a change in the fast-food to full-service restaurant ratio predict rent growth?](Jaxon/index.qmd):** 
- **[Does a college football team’s win percentage predict next year’s rent growth?](Braden/index.qmd):** 

## Data and methods

The team uses Zillow rental estimates, federal higher education and Census data, university Common Data Sets, the USDA Food Environment Atlas, and college football records. Each report documents its own sources, preparation steps, model evaluation, findings and limitations. Methods and time windows differ by question.

## Repository organization

Each member owns their named foldern (`Braden/`, `/Jaxon/`, `Omar/`, `Rayan/`), with `index.qmd` for the report content and `data/`, `scripts/`, `code/`, and `figures/` for supporting work. 

The root `index.qmd` introduces the project; `_quarto.yml` defines shared website navigation. Reports other than Omar’s are initial placeholders for their authors.

## Getting started

You can also take a look at [INSTRUCTIONS.md](INSTRUCTIONS.md) for explanations.

### 1. Clone the repository

Cloning the repository creates a local copy of the project on your computer, allowing you to work on your report and preview the website.

Make sure you have [Git](https://git-scm.com/downloads), and [Quarto](https://quarto.org/docs/get-started/) installed. Also install [VS Code](https://code.visualstudio.com/) if you want to use it as an editor. 

Open VSCode's (or any other editor) terminal and run:

```bash
git clone https://github.com/control-group-data-3301/final-project.git
cd final-project
```

This downloads the repository and opens it.

### 2. Start working in your folder

Refer to the [Repository organization](#repository-organization) section to understand how the project is structured.

Each group member has their own folder, which serves as their individual workspace. This allows everyone to work independently while contributing to the same website.

Start by adding your existing notebooks, datasets, code and visualizations to the appropriate locations within your folder. Your `index.qmd` file is where you write and structure your research report.

You can continue conducting your analysis in Google Colab if you prefer.

### 3. Working with AI

If you are using an AI coding agent such as Chat or Claude, open it within the repository and direct it to read [AGENTS.md](AGENTS.md).

This file provides the agent with the project context, repository structure, research and reporting standards, design guidelines and rules for working within the shared repository.

For example, you can start with the following prompt:

> Read AGENTS.md and the files it references to understand the project, repository structure and reporting requirements. I am working in the [your name] folder. Review my existing work and help me develop my individual research report while following the project guidelines.

You should not need to explain the entire project from scratch. The agent can use the repository documentation and your individual files to establish the relevant context.

### 4. Preview and share your work

Follow the [Build the website locally](#build-the-website-locally) section to preview your report as part of the website.

Once you are satisfied with your changes, follow the [Contributing](#contributing) section to save and share them with the group.

## Build the website locally

Install [Quarto](https://quarto.org/docs/get-started/) and optionally its VS Code extension. From the repository root:

```bash
quarto preview
```

To build the static site:

```bash
quarto render
```

The generated site is in `_site/`. Python is only needed to regenerate code outputs, not to render the current reports. For example,

```bash
python -m pip install -r requirements.txt
python Omar/scripts/analyze.py
```

## Contributing

All your work goes into your own folder. Preview the website, and confirm the changes (commit your changes).

Always get the latest update before editing (pull the latest changes). Coordinate if changing the shared content like navigation or styling. Cite data sources, disclose reconstructed data, and avoid committing credentials or private data.

Take a look at [Lab Take Home 8](https://drive.google.com/file/d/1yTry-T-pnrisRZf7bsVydpFLhSqZnVbo/view?usp=sharing) to get an idea of what a report could look like.

## Repository guidance

- [AGENTS.md](AGENTS.md): repository-wide instructions for AI coding agents and tools.
- [Website design and style guide docs](docs/STYLE_GUIDE.md): shared design direction, report layout and accessibility standards.

## Publishing

A GitHub Actions workflow automatically deploys the website on updates (pushes) to the `main` branch.

Deployed Website Link: https://control-group-data-3301.github.io/final-project/

## Status

This is a working report draft, not a final synthesis. The repository currently has Omar’s report documents and his current research question experiment and progress; the other team members should write and add their own reports. The final group conclusion remains to be written.
