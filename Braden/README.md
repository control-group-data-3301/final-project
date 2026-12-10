# Braden: football performance and rent growth

The original notebook is `code/football-rent-notebook.ipynb`. It preserves the Colab code used to collect, prepare, explore, and model the data. The website does not execute notebooks when it renders.

## Reproduce the report from the saved data

From the repository root, using Python 3.9 or newer and Quarto:

```sh
python3 -m venv .venv-braden
source .venv-braden/bin/activate
python -m pip install -r Braden/requirements.txt
python Braden/scripts/reproduce.py
quarto render
```

The script reads `data/football_rent_analysis.csv`, repeats the notebook's training and held-out split, random and chronological folds, models, neighbor search, scores and validation-year summaries, then generates the report tables and figures. The report includes the generated tables and images; run the script before rendering after changing the data or analysis. The script uses pandas `float_precision="round_trip"` to preserve the CSV's stored floating-point values: at default precision, small rounding differences can change the order of equally close KNN neighbors and change the chosen model and scores. Versions in `requirements.txt` are those used for the verified run.

The supplied `data/football_records.csv` is the prepared 87-row football table saved by the notebook. `data/football_rent_analysis.csv` is the supplied 70-row, 13-column joined dataset. It is the input for reproducing the reported modeling results; it is not a raw download.

## Sources and limits

The notebook downloaded the [Zillow city ZORI CSV](https://files.zillowstatic.com/research/public_csvs/zori/City_zori_uc_sfrcondomfr_sm_month.csv), reshaped monthly values and calculated full-year averages and growth. Zillow's live file can change. It also obtained football season records from the [CollegeFootballData records API](https://api.collegefootballdata.com/records), saving raw responses in Google Drive before producing the football table. The original notebook expects `records_2015.json` through `records_2025.json` in `/content/drive/MyDrive/3301_Project/football_data/`. Neither those raw JSON snapshots nor the exact Zillow input snapshot is included. They are needed to independently reproduce the original collection and data preparation exactly; the two supplied CSVs permit reproducing the later modeling from the saved combined data. The original notebook also contains Colab-specific Drive mounting and export code.

The webpage's figures and tables are public report outputs. The repository's current shared Quarto configuration does not publish Braden's source CSVs or notebook as website downloads; they are available in the repository once the changes are shared there.
