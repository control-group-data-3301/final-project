# How to work on our group project

**Start here if you are contributing to the Control Group final project.** You do not need to be familiar with Git, GitHub or website development to get started.

## 1. What are we building?

We are creating one shared website for our DATA 3301 project on the economics of California college towns. Each of us has a different research question, but all four reports will appear on the same website. GitHub stores our project files, and Quarto turns our written reports into web pages. We do not need to build four separate websites or manually combine our reports at the end.

## 2. Why does everyone have a separate folder?

Think of the repository (our shared project storage) as a group Google Drive with one folder for each person. We can all work at the same time without accidentally replacing one another's files. Each person is responsible for their own report, data and analysis, while the homepage, navigation and appearance are shared.

| Folder | Person responsible | Research topic |
| --- | --- | --- |
| `Omar/` | Omar | Student housing demand and rent |
| `Rayan/` | Rayan | University cost burden |
| `Jaxon/` | Jaxon | Restaurant composition and rent growth |
| `Braden/` | Braden | Football performance and rent growth |

Inside each person's folder, the same layout is provided:

```text
YourName/
  index.qmd       <- Your written report (the page on the website)
  data/           <- Datasets used in your analysis
  code/   <- Colab or Jupyter notebooks (.ipynb)
  scripts/        <- Python files (.py), if you use them
  figures/        <- Graphs and charts for your report
```

You do not have to use every folder. For example, if you do all your analysis in Colab, you may not need any Python scripts. Keep the supporting files in your own folder so someone else can understand and reproduce your work later. The folder names and `index.qmd` filename should stay the same because the website navigation already points to them.

## 3. Get started on GitHub (no terminal required)

1. Open [our GitHub repository](https://github.com/control-group-data-3301/final-project) and sign in. Ask the repository administrator for contributor access if you cannot edit files.
2. Open the folder with your name and find `index.qmd`. This is your report template.
3. Open your `index.qmd` on that branch and click the pencil icon to edit. Keep the title and author information between the opening and closing `---` lines unless you need to correct them.
4. Write your report under the existing headings. Click **Commit changes** when finished. A commit saves a named version of your work; use a meaningful message such as `Add data sources and model results`.
5. To add notebooks, datasets or charts, open the appropriate subfolder on your branch and choose **Add file > Upload files**. Select your files and commit them. Repeat as needed. Avoid uploading large raw datasets or anything private; link to the original source when appropriate.
6. When ready to share your changes, open a pull request from your branch into `main` (GitHub may offer **Compare & pull request**). A pull request lets the group review your changes before combining them with the main project. Check that only your intended files changed, ask a teammate to review, and merge once agreed and permitted.

If you prefer to work directly on `main`, agree with the group first: saving there can trigger an immediate website update. For later updates, start a new branch from the latest `main` so you have everyone's current changes. If GitHub reports a conflict, ask the group for help rather than overwriting files.

## 4. Continue using Google Colab

You can keep doing your analysis exactly as you have been doing for class. There is no requirement to move your analysis into a new programming environment.

- In Colab, use **File > Download > Download .ipynb** to save your notebook, and upload it to your `explorations/` folder.
- Save relevant cleaned datasets (for example, CSV files) in `data/` and export charts as PNG files into `figures/`.
- Update your report with your actual findings, tables and graphs. When your analysis changes, update the corresponding report and figures too.

The notebook is your working analysis; the report is the explanation of that work for the reader. The website currently does not automatically run notebooks or regenerate results. Uploading a new notebook alone will not update your report.

## 5. Write your report

A `.qmd` file is a text file that Quarto converts into a web page. It supports Markdown, a simple way to format text without a word processor. For example, this is what you can type in your report (replace the example content with your own):

```markdown
## Findings

Explain the main result in plain language.

**Key finding:** Describe what the model actually showed.

![A descriptive caption for the chart](figures/my-chart.png)

[Data source](https://example.com)
```

Use `##` for section headings, `**text**` for bold text, and the image syntax above to include a chart from your own `figures/` folder. Make sure the filename matches exactly, including capitalization. The existing report template follows the Lab 8 reporting approach: summary, research question, data, methods, evaluation, findings, limitations, discussion and next steps, and references and tools. Explain your results rather than pasting all notebook code. Include your baseline comparison, evaluation metrics where applicable, source links, and any limitations or AI/tool disclosures required by the class. Do not present unfinished analysis as a completed result.

## 6. Preview the website (optional local setup)

If you want to see how your page looks before merging, install [Quarto](https://quarto.org/docs/get-started/) and optionally [GitHub Desktop](https://desktop.github.com/) and [VS Code](https://code.visualstudio.com/). GitHub Desktop lets you clone (download a working copy of) the repository, switch branches, pull the latest changes, commit and push using buttons. Clone our repository and switch to your working branch. Open the project folder in VS Code, then open its terminal and run:

```bash
quarto preview
```

This opens a local preview in your browser. Save changes to see updates. You can also run `quarto render` to check the complete website builds. Python is not required just to preview the current static reports. If you only use GitHub in your browser, ask a teammate to preview your changes locally before merging.

## 7. What happens when we finish?

The website is designed to rebuild automatically when changes are merged into `main`, using GitHub Actions. Once the repository administrator has enabled GitHub Pages and deployment succeeds, our website should be available at [the project website](https://control-group-data-3301.github.io/final-project/). If an update does not appear, check the repository's **Actions** tab for a successful build or ask the group for help. The website is generated from our source files, so edit your `index.qmd`, not generated HTML or `_site/` files.

## 8. Which files should we avoid changing independently?

The root `index.qmd` is our shared homepage, `_quarto.yml` controls navigation and website settings, and `styles.css` controls the shared theme. The root README, dependencies and publishing workflow are also shared. Discuss changes to those files with the group before editing. If your report needs a downloadable notebook or dataset on the website itself, coordinate a change to the shared Quarto configuration: currently only Omar's data, scripts and notebooks are explicitly included as published resources. Simply storing those files in GitHub does not guarantee they will be available through the website.

If you use an AI coding assistant, have it read [AGENTS.md](AGENTS.md) first, tell it to work only in your folder, and review its changes before committing. For visual changes, follow our [style guide](docs/STYLE_GUIDE.md). Do not upload passwords, API keys, private information or data that cannot be redistributed. Check the visibility of the repository and website before uploading any material.

## 9. Quick checklist before sharing your work

- [ ] My report is in my own `index.qmd` and answers my research question.
- [ ] My supporting notebooks, data and charts are in my own folder.
- [ ] My numbers match my analysis, and my sources and limitations are documented.
- [ ] My charts display correctly and my links work (or I have asked a teammate to check).
- [ ] My changes do not overwrite another person's work or unintentionally change shared settings.
- [ ] I have committed my changes and opened a pull request for review.

If you are unsure where something belongs, ask the group. The goal is to make collaboration easier, not to introduce extra technical work.
