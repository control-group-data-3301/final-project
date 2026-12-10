# Combined model data

## `town_years.csv` (121 rows)

One row is **one college town in one year** (2016–2024). It is the modeling table that the combined notebook ([`../code/Combined_College_Town_Rent_Model.ipynb`](../code/Combined_College_Town_Rent_Model.ipynb)) builds and analyses.

**How this file was made.** It was not rebuilt from the raw sources. It was extracted unchanged from the data that the notebook embedded in its saved scatter-plot-matrix output (section 5). That chart contains every row and column of the notebook's final table. `../scripts/analyze.py` reproduces every number the notebook printed from this file (to three decimal places).

### Sources (as used by the notebook)

| Data | Source | Level | Notes |
|---|---|---|---|
| Rent | Zillow Observed Rent Index (ZORI), [city level, all homes plus multifamily, smoothed, monthly](https://files.zillowstatic.com/research/public_csvs/zori/City_zori_uc_sfrcondomfr_sm_month.csv) | City | Dollars per month. A year's rent is the mean of its 12 monthly values; years with fewer than 12 months are dropped. |
| College cost, beds, enrollment | IPEDS, as compiled in Rayan's affordability analysis and typed into the notebook | Campus | Cost of attendance (dollars per year), campus housing beds, total enrollment, 2015–2024. |
| Family income | California median family income, as in Rayan's analysis | State | One value per year, used to scale cost of attendance. |
| Restaurants | USDA ERS [Food Environment Atlas](https://www.ers.usda.gov/data-products/food-environment-atlas/) (`FFR16`, `FSR16`, `FFR20`, `FSR20`) | County | Counts come from Census County Business Patterns. |

### Columns

| Column | Meaning | Units |
|---|---|---|
| `city`, `fips` | Town name and the five-digit code of its county | — |
| `year` | Calendar year *t* of the row | year |
| `rent`, `count` | Average asking rent in year *t*; months of data (always 12 here) | $/month; months |
| `rent_growth` | Rent growth from year *t*−1 to *t* | percent |
| `next_rent`, `next_rent_growth` | Rent in *t*+1 and growth from *t* to *t*+1. **`next_rent_growth` is the prediction target.** | $/month; percent |
| `cost_burden` | Enrollment-weighted cost of attendance at the town's campus(es) ÷ California median family income × 100 | percent |
| `beds_per_100` | Campus housing beds per 100 enrolled students | beds |
| `enroll_growth` | Change in total enrollment from the year before | percent |
| `ratio_16`, `ratio_20` | County fast-food ÷ full-service restaurants in 2016 and 2020 | ratio |
| `ff_to_fs_ratio` | `ratio_16` for 2016–2019 rows, `ratio_20` for 2020–2024 rows | ratio |

### Coverage and exclusions

- The notebook lists 16 towns. **Isla Vista has no rows** in the final table, and the notebook doesn't show which join removed it. The other 15 towns have 5 to 9 rows each, because rows need a complete year of rent, a complete following year and campus data.
- San Diego and Los Angeles combine two campuses each (enrollment-weighted).
- Fullerton and Irvine share Orange County's restaurant ratio, and Long Beach and Los Angeles share Los Angeles County's.
- Student-demand (Omar) and football (Braden) data cover only some towns, so the notebook leaves them out.

## Derived outputs (written by `../scripts/analyze.py`)

- `model_scores_cv.csv`: cross-validated RMSE for each model, with random and chronological folds.
- `chronological_cv_by_year.csv`: RMSE for each validation year, including the added persistence check.
- `model_scores_test.csv`: RMSE on the 2023–2024 test rows, in percentage points and in dollars per month.
- `rent_growth_by_year.csv`, `feature_correlations.csv`, `summary_stats.json`: numbers quoted on the homepage.
