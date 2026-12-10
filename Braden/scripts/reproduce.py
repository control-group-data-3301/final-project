"""Reproduce the report's saved analyses from the supplied combined CSV.

Run from the repository root: python Braden/scripts/reproduce.py
The original collection and preparation code remains in the Colab notebook.
"""
from pathlib import Path

import altair as alt
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import KFold, GridSearchCV, cross_val_score
from sklearn.neighbors import KNeighborsRegressor

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "football_rent_analysis.csv"
FIGURES = ROOT / "figures"
TABLES = ROOT / "tables"
FIGURES.mkdir(exist_ok=True)
TABLES.mkdir(exist_ok=True)
df = pd.read_csv(DATA, float_precision="round_trip")

# Match the notebook's held-out seasons, random folds, models and scoring.
train = df[df["Season"] <= 2022].copy().reset_index(drop=True)
test = df[df["Season"] >= 2023].copy().reset_index(drop=True)
X_train, y_train = train[["Win_Pct"]], train["Rent_Growth_Pct"]
X_test, y_test = test[["Win_Pct"]], test["Rent_Growth_Pct"]
random_folds = KFold(n_splits=5, shuffle=True, random_state=42)

def cv_rmse(model, folds):
    return -cross_val_score(model, X_train, y_train, cv=folds,
                            scoring="neg_root_mean_squared_error").mean()

grid = GridSearchCV(KNeighborsRegressor(), {"n_neighbors": [3, 5, 7, 9]},
                    cv=random_folds, scoring="neg_root_mean_squared_error")
grid.fit(X_train, y_train)
initial_models = {
    "Mean baseline": DummyRegressor(strategy="mean"),
    "Linear regression": LinearRegression(),
    "KNN, 5 neighbors": KNeighborsRegressor(n_neighbors=5),
    f"Tuned KNN, {grid.best_params_['n_neighbors']} neighbors": grid.best_estimator_,
}
model_rows = []
for name, model in initial_models.items():
    cv = cv_rmse(model, random_folds)
    model.fit(X_train, y_train)
    test_rmse = np.sqrt(mean_squared_error(y_test, model.predict(X_test)))
    model_rows.append((name, cv, test_rmse))

folds = [(np.where(train["Season"] < year)[0],
          np.where(train["Season"] == year)[0]) for year in range(2018, 2023)]
comparison_models = {
    "Mean baseline": DummyRegressor(strategy="mean"),
    "Linear regression": LinearRegression(),
    "KNN, 5 neighbors": KNeighborsRegressor(n_neighbors=5),
    "KNN, 9 neighbors": KNeighborsRegressor(n_neighbors=9),
}
comparison_rows = []
year_rows = []
for name, model in comparison_models.items():
    comparison_rows.append((name, cv_rmse(model, random_folds), cv_rmse(model, folds)))
    for train_rows, val_rows in folds:
        model.fit(X_train.iloc[train_rows], y_train.iloc[train_rows])
        prediction = model.predict(X_train.iloc[val_rows])
        year_rows.append({"Model": name, "Validation_Season": int(train.iloc[val_rows]["Season"].iloc[0]),
                          "RMSE": np.sqrt(mean_squared_error(y_train.iloc[val_rows], prediction))})

def write_table(path, header, rows):
    lines = ['| ' + ' | '.join(header) + ' |', '| ' + ' | '.join(['---'] * len(header)) + ' |']
    lines.extend('| ' + ' | '.join(map(str, row)) + ' |' for row in rows)
    path.write_text('\n'.join(lines) + '\n')

write_table(TABLES / 'model-results.md', ['Model', 'Random CV RMSE', 'Test RMSE'],
            [(name, f'{cv:.3f}', f'{test_score:.3f}') for name, cv, test_score in model_rows])
write_table(TABLES / 'validation-comparison.md', ['Model', 'Random CV', 'Chronological CV'],
            [(name, f'{random:.3f}', f'{chronological:.3f}') for name, random, chronological in comparison_rows])
rent_by_year = train[train['Season'].between(2018, 2022)].groupby('Season')['Rent_Growth_Pct'].agg(['mean', 'std', 'count']).round(2)
write_table(TABLES / 'rent-by-year.md', ['Football season', 'Mean growth (%)', 'Standard deviation (percentage points)', 'Observations'],
            [(str(year), f"{row['mean']:.2f}", f"{row['std']:.2f}", str(int(row['count']))) for year, row in rent_by_year.iterrows()])

scatter = alt.Chart(df).mark_circle(size=60).encode(
    x=alt.X('Win_Pct:Q', title='Football win percentage'),
    y=alt.Y('Rent_Growth_Pct:Q', title='Following-year rent growth (%)'),
    color=alt.Color('Team:N', title='Team'),
    tooltip=['Team', 'Season', 'Win_Pct', 'Rent_Growth_Pct'],
).properties(title='Win percentage and following-year rent growth', width=420, height=300)
scatter.save(str(FIGURES / 'win-rent.png'), scale_factor=2)
year_chart = alt.Chart(pd.DataFrame(year_rows)).mark_line(point=True).encode(
    x=alt.X('Validation_Season:O', title='Football season'),
    y=alt.Y('RMSE:Q', title='RMSE (percentage points)'),
    color=alt.Color('Model:N', title='Model'),
    strokeDash=alt.StrokeDash('Model:N', title='Model'),
).properties(title='Chronological validation error by season', width=420, height=300)
year_chart.save(str(FIGURES / 'validation-by-season.png'), scale_factor=2)

print(f'Combined data: {len(df)} rows; training: {len(train)}; test: {len(test)}')
print(f"Win/rent correlation: {df['Win_Pct'].corr(df['Rent_Growth_Pct']):.6f}")
print(f"Selected neighbors: {grid.best_params_['n_neighbors']}")
print('Random CV and held-out RMSE:')
for name, cv, score in model_rows:
    print(f'{name}: {cv:.6f}, {score:.6f}')
print('Generated tables and figures in Braden/tables and Braden/figures.')
