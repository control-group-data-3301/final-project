# Jaxon's data files

## Where the county tables come from

The analysis notebook ([`../code/Take_out_vs_Sit_Down.ipynb`](../code/Take_out_vs_Sit_Down.ipynb)) downloads two public sources at run time:

- USDA Economic Research Service, [Food Environment Atlas](https://www.ers.usda.gov/data-products/food-environment-atlas/) (`StateAndCountyData.csv` from the [CSV zip](https://www.ers.usda.gov/media/5570/food-environment-atlas-csv-files.zip?v=73834)). Variables used: `FFR16`, `FFR20` (fast-food restaurant counts), `FSR16`, `FSR20` (full-service restaurant counts), `FFRPTH20`, `FSRPTH20` (per 1,000 residents), and `PCH_*_16_20` (percentage changes, 2016–2020).
- Zillow Research, [ZORI, county level, all homes plus multifamily, smoothed, monthly](https://files.zillowstatic.com/research/public_csvs/zori/County_zori_uc_sfrcondomfr_sm_month.csv), in dollars per month.

The two sources are joined on the five-digit county FIPS code.

The CSV files here were **not re-downloaded**. They were extracted unchanged from the data that the notebook embedded in its saved Altair chart outputs. They are the exact rows the notebook analysed. No values were estimated, edited or reconstructed. `analyze.py` reproduces every number the notebook printed for these rows (to four decimal places).

| File | Rows | What it is | Notebook origin |
|---|---:|---|---|
| `ca_counties.csv` | 31 | California counties with restaurant counts and complete 2016, 2020 and 2025 rent. `college_county` is `True` for the 13 counties that host one of the 15 campuses listed in the notebook. | Data behind the California scatter plot (cell 6) |
| `us_counties_2016_rent.csv` | 488 | U.S. counties (50 states and D.C.) with restaurant counts and 2016–2020 rent growth. All 488 also have 2020–2025 rent growth. | Data behind the nationwide scatter plot (cell 9). The notebook's `split` column was dropped. |
| `notebook_us_split_scores.csv` | 5 | Train/test RMSE that the notebook printed for its 568-county, 2020–2025 model comparison (cell 8). | Copied from the notebook output |

The notebook's 2020–2025 nationwide comparison used **568** counties: every county with 2020 and 2025 rent, including 80 counties without 2016 rent. Those 80 rows were not saved in any chart output, so that comparison cannot be re-run from these files. Its scores are kept as printed. `analyze.py` runs the same models on the 488 counties it does have, as a robustness check.

## Definitions

- Annual rent for a year = mean of that year's monthly ZORI values.
- Rent growth 2016–2020 = rent 2020 / rent 2016 − 1; rent growth 2020–2025 = rent 2025 / rent 2020 − 1. Both are fractions (0.20 = 20%).
- Ratio (year *t*) = fast-food restaurants / full-service restaurants.
- Ratio change 2016–2020 = ratio 2020 / ratio 2016 − 1.
- Exclusions: counties missing rent for a needed year, and counties where a ratio is undefined (zero full-service restaurants), are dropped.

## Derived outputs (written by `../scripts/analyze.py`)

- `model_scores_ca.csv`: leave-one-out RMSE for the California models, both rent periods.
- `model_scores_us_488_check.csv`: the notebook's nationwide models re-run on the 488 saved counties (80/20 split, `random_state=0`).
- `summary_stats.json`: correlations and descriptive numbers quoted in the report.
