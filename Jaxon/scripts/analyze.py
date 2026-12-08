"""Reproduce the numbers and figures in Jaxon's report.

Reads the county tables in ../data (see ../data/README.md for where they come
from) and writes model scores, summary statistics and PNG figures.

    python Jaxon/scripts/analyze.py

Methods follow ../code/Take_out_vs_Sit_Down.ipynb: leave-one-out cross-validation
for the 31 California counties and an 80/20 random split (random_state=0) for
the nationwide check.
"""
from pathlib import Path
import json

import altair as alt
import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import GridSearchCV, KFold, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
FIGS = HERE.parent / "figures"
FIGS.mkdir(exist_ok=True)

# Site palette (docs/STYLE_GUIDE.md)
BG, INK, MUTED, BORDER = "#14161A", "#E6E8EB", "#B9C0C7", "#363C44"
BLUE, AMBER = "#86B6DA", "#E7B878"

TARGETS = {"rent_growth_16_20": "2016–2020", "rent_growth_20_25": "2020–2025"}

ca = pd.read_csv(DATA / "ca_counties.csv", dtype={"fips": str})
us = pd.read_csv(DATA / "us_counties_2016_rent.csv", dtype={"fips": str})
nb_split = pd.read_csv(DATA / "notebook_us_split_scores.csv")


@alt.theme.register("control_group_dark", enable=True)
def theme():
    return alt.theme.ThemeConfig({
        "config": {
            "background": BG,
            "padding": 16,
            "font": "Inter, Helvetica, Arial, sans-serif",
            "view": {"stroke": None},
            "title": {"color": INK, "fontSize": 15, "fontWeight": 600, "anchor": "start",
                      "subtitleColor": MUTED, "subtitleFontSize": 12, "offset": 12},
            "axis": {"labelColor": MUTED, "titleColor": MUTED, "gridColor": BORDER,
                     "gridOpacity": 0.6, "domainColor": BORDER, "tickColor": BORDER,
                     "labelFontSize": 12, "titleFontSize": 12, "titleFontWeight": 500},
            "legend": {"labelColor": INK, "titleColor": MUTED, "labelFontSize": 12,
                       "titleFontSize": 12, "orient": "top", "direction": "horizontal"},
            "header": {"labelColor": INK, "labelFontSize": 13, "titleColor": MUTED},
        }
    })


def save(chart, name):
    chart.save(FIGS / f"{name}.png", scale_factor=2)


def loo_rmse(model, X, y):
    """Leave-one-out RMSE, as in the notebook (cv = number of counties)."""
    mse = -cross_val_score(model, X, y, scoring="neg_mean_squared_error", cv=len(y))
    return float(np.sqrt(mse.mean()))


# ---------------------------------------------------------------------------
# 1. California: correlations and leave-one-out model comparison
# ---------------------------------------------------------------------------
stats = {
    "ca_n": len(ca),
    "ca_college_n": int(ca["college_county"].sum()),
    "ca_ratio_16_mean": ca["ff_to_fs_ratio_16"].mean(),
    "ca_ratio_20_mean": ca["ff_to_fs_ratio_20"].mean(),
    "ca_ratio_change_mean": ca["ratio_change_16_20"].mean(),
    "ca_ratio_change_median": ca["ratio_change_16_20"].median(),
    "ca_ratio_change_min": ca["ratio_change_16_20"].min(),
    "ca_ratio_change_max": ca["ratio_change_16_20"].max(),
    "ca_ratio_change_share_up": float((ca["ratio_change_16_20"] > 0).mean()),
    "ca_rent_growth_16_20_mean": ca["rent_growth_16_20"].mean(),
    "ca_rent_growth_20_25_mean": ca["rent_growth_20_25"].mean(),
    "ca_corr_change_vs_16_20": ca["ratio_change_16_20"].corr(ca["rent_growth_16_20"]),
    "ca_corr_change_vs_20_25": ca["ratio_change_16_20"].corr(ca["rent_growth_20_25"]),
    "ca_corr_16_20_vs_20_25": ca["rent_growth_16_20"].corr(ca["rent_growth_20_25"]),
}

lin = lambda: make_pipeline(StandardScaler(), LinearRegression())
ca_models = {
    "Baseline (average growth)": None,
    "Ratio change only": ["ratio_change_16_20"],
    "College county + 2016 ratio": ["college_county", "ff_to_fs_ratio_16"],
    "All three features": ["college_county", "ff_to_fs_ratio_16", "ratio_change_16_20"],
}
rows = []
for target, period in TARGETS.items():
    for name, cols in ca_models.items():
        if cols is None:
            rmse = loo_rmse(DummyRegressor(), ca[["ratio_change_16_20"]], ca[target])
        else:
            rmse = loo_rmse(lin(), ca[cols].astype(float), ca[target])
        rows.append({"period": period, "model": name, "loo_rmse": rmse})
ca_scores = pd.DataFrame(rows)
ca_scores.to_csv(DATA / "model_scores_ca.csv", index=False)

# ---------------------------------------------------------------------------
# 2. Nationwide: correlations, and a robustness re-run of the notebook's split
#    on the 488 counties whose data are saved here (the notebook used 568
#    counties for 2020–2025; its scores are kept in notebook_us_split_scores.csv)
# ---------------------------------------------------------------------------
stats.update({
    "us_n": len(us),
    "us_states": int(us.loc[us["State"] != "DC", "State"].nunique()),
    "us_has_dc": bool((us["State"] == "DC").any()),
    "us_ratio_change_outside_plot": int(((us["ratio_change_16_20"] < -0.3) | (us["ratio_change_16_20"] > 0.5)).sum()),
    "us_corr_change_vs_16_20": us["ratio_change_16_20"].corr(us["rent_growth_16_20"]),
    "us_corr_change_vs_20_25": us["ratio_change_16_20"].corr(us["rent_growth_20_25"]),
    "us_corr_ffgrowth_vs_16_20": (us["PCH_FFR_16_20"] / 100).corr(us["rent_growth_16_20"]),
})

num = ["ff_to_fs_ratio_16", "ratio_change_16_20"]
onehot = lambda: OneHotEncoder(handle_unknown="ignore", sparse_output=False)
folds = KFold(n_splits=5, shuffle=True, random_state=0)
us_models = {
    "Baseline (mean)": (DummyRegressor(), num),
    "Linear": (lin(), num),
    "KNN (tuned)": (GridSearchCV(make_pipeline(StandardScaler(), KNeighborsRegressor()),
                                 {"kneighborsregressor__n_neighbors": range(5, 101, 5)},
                                 scoring="neg_mean_squared_error", cv=folds), num),
    "Linear + state": (make_pipeline(make_column_transformer((onehot(), ["State"]),
                                                             (StandardScaler(), num)),
                                     LinearRegression()), num + ["State"]),
    "State only (no ratio)": (make_pipeline(make_column_transformer((onehot(), ["State"])),
                                            LinearRegression()), ["State"]),
}
train, test = train_test_split(us, test_size=0.2, random_state=0)
rows = []
for name, (m, cols) in us_models.items():
    m.fit(train[cols], train["rent_growth_20_25"])
    rows.append({"model": name,
                 "train_rmse": np.sqrt(mean_squared_error(train["rent_growth_20_25"], m.predict(train[cols]))),
                 "test_rmse": np.sqrt(mean_squared_error(test["rent_growth_20_25"], m.predict(test[cols])))})
us_check = pd.DataFrame(rows)
us_check.to_csv(DATA / "model_scores_us_488_check.csv", index=False)
stats.update({"us_check_train_n": len(train), "us_check_test_n": len(test)})

(DATA / "summary_stats.json").write_text(
    json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in stats.items()}, indent=2))

# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------
pct = alt.Axis(format="%")

# Figure 1: California, ratio change vs rent growth for both periods
ca_long = ca.assign(county_type=np.where(ca["college_county"], "College-town county", "Other county"))
ca_long = ca_long.melt(id_vars=["RegionName", "county_type", "ratio_change_16_20"],
                       value_vars=list(TARGETS), var_name="target", value_name="rent_growth")
ca_long["period"] = "Rent growth " + ca_long["target"].map(TARGETS)
type_scale = alt.Scale(domain=["College-town county", "Other county"], range=[AMBER, BLUE])
shape_scale = alt.Scale(domain=["College-town county", "Other county"], range=["triangle-up", "circle"])


def ca_panel(period):
    base = alt.Chart(ca_long[ca_long["period"] == period])
    pts = base.mark_point(size=90, filled=True, opacity=0.9, stroke=BG, strokeWidth=1).encode(
        x=alt.X("ratio_change_16_20:Q", title="Change in fast-food : full-service ratio, 2016–2020",
                axis=pct, scale=alt.Scale(domain=[-0.2, 0.32])),
        y=alt.Y("rent_growth:Q", title=period, axis=pct, scale=alt.Scale(zero=False)),
        color=alt.Color("county_type:N", title=None, scale=type_scale),
        shape=alt.Shape("county_type:N", title=None, scale=shape_scale),
        tooltip=["RegionName:N", alt.Tooltip("ratio_change_16_20:Q", format=".1%"),
                 alt.Tooltip("rent_growth:Q", format=".1%")],
    )
    line = base.transform_regression("ratio_change_16_20", "rent_growth").mark_line(
        color=MUTED, strokeDash=[6, 4], strokeWidth=2).encode(x="ratio_change_16_20:Q", y="rent_growth:Q")
    return (pts + line).properties(width=300, height=260)


fig1 = alt.hconcat(ca_panel("Rent growth 2016–2020"), ca_panel("Rent growth 2020–2025"), spacing=32).properties(
    title=alt.Title("California counties: restaurant mix change vs. rent growth",
                    subtitle=f"{len(ca)} counties with complete data. Dashed line = least-squares fit."))
save(fig1, "ca-ratio-vs-rent")

# Figure 2: California leave-one-out RMSE by model, both periods
order = list(ca_models)
ca_plot = ca_scores.assign(is_base=ca_scores["model"].str.startswith("Baseline"),
                           label=(ca_scores["loo_rmse"] * 100).map("{:.1f} pts".format))


def rmse_panel(period):
    d = ca_plot[ca_plot["period"] == period]
    base_val = float(d.loc[d["is_base"], "loo_rmse"].iloc[0])
    b = alt.Chart(d).encode(y=alt.Y("model:N", sort=order, title=None, axis=alt.Axis(labelLimit=220)))
    bars = b.mark_bar(cornerRadiusEnd=4, height=18).encode(
        x=alt.X("loo_rmse:Q", title="Prediction error (RMSE, percentage points)",
                axis=alt.Axis(format=".0%"), scale=alt.Scale(domain=[0, 0.125])),
        color=alt.condition("datum.is_base", alt.value(MUTED), alt.value(BLUE)),
        tooltip=["model:N", alt.Tooltip("loo_rmse:Q", format=".2%")])
    text = b.mark_text(align="right", dx=-8, color=BG, fontSize=12, fontWeight=600).encode(x="loo_rmse:Q", text="label:N")
    rule = alt.Chart(pd.DataFrame({"x": [base_val]})).mark_rule(color=AMBER, strokeDash=[4, 3], strokeWidth=2).encode(x="x:Q")
    return (rule + bars + text).properties(width=260, height=170, title=alt.Title(f"Rent growth {period}", fontSize=13))


fig2 = alt.hconcat(*(rmse_panel(p) for p in TARGETS.values()), spacing=40).properties(
    title=alt.Title("California: which features beat the average-growth baseline?",
                    subtitle="Leave-one-out cross-validation over 31 counties. Lower is better; dashed amber line = baseline."))
save(fig2, "ca-model-errors")

# Figure 3: nationwide scatter, 2016–2020
us_plot = us.assign(ff_growth=us["PCH_FFR_16_20"] / 100)
us_pts = alt.Chart(us_plot).mark_circle(size=28, opacity=0.55, color=BLUE).encode(
    x=alt.X("ratio_change_16_20:Q", title="Change in fast-food : full-service ratio, 2016–2020",
            axis=pct, scale=alt.Scale(domain=[-0.3, 0.5], clamp=True)),
    y=alt.Y("rent_growth_16_20:Q", title="Rent growth, 2016–2020", axis=pct),
    tooltip=["RegionName:N", "State:N"])
us_line = us_pts.transform_regression("ratio_change_16_20", "rent_growth_16_20").mark_line(
    color=AMBER, strokeWidth=2.5)
fig3 = (us_pts + us_line).properties(
    width=560, height=330,
    title=alt.Title("Nationwide: restaurant mix change vs. rent growth, 2016–2020",
                    subtitle=[f"{len(us)} U.S. counties in {stats['us_states']} states and D.C. "
                              f"Amber line = least-squares fit (r = {stats['us_corr_change_vs_16_20']:.2f}).",
                              f"{stats['us_ratio_change_outside_plot']} counties with ratio changes outside −30% to +50% are drawn at the edge."]))
save(fig3, "us-ratio-vs-rent")

# Figure 4: nationwide model comparison (scores as output by the notebook, 568 counties)
nb_order = list(nb_split["model"])
nb_plot = nb_split.assign(is_base=nb_split["model"].str.startswith("Baseline"),
                          label=(nb_split["test_rmse"] * 100).map("{:.2f} pts".format))
base_val = float(nb_plot.loc[nb_plot["is_base"], "test_rmse"].iloc[0])
b = alt.Chart(nb_plot).encode(y=alt.Y("model:N", sort=nb_order, title=None, axis=alt.Axis(labelLimit=220)))
bars = b.mark_bar(cornerRadiusEnd=4, height=18).encode(
    x=alt.X("test_rmse:Q", title="Test-set prediction error (RMSE, percentage points)",
            axis=alt.Axis(format=".0%"), scale=alt.Scale(domain=[0, 0.1])),
    color=alt.condition("datum.is_base", alt.value(MUTED), alt.value(BLUE)),
    tooltip=["model:N", alt.Tooltip("test_rmse:Q", format=".2%")])
text = b.mark_text(align="right", dx=-8, color=BG, fontSize=12, fontWeight=600).encode(x="test_rmse:Q", text="label:N")
rule = alt.Chart(pd.DataFrame({"x": [base_val]})).mark_rule(color=AMBER, strokeDash=[4, 3], strokeWidth=2).encode(x="x:Q")
fig4 = (rule + bars + text).properties(
    width=440, height=200,
    title=alt.Title("Nationwide: predicting 2020–2025 rent growth",
                    subtitle="568 counties, 80/20 random split (114 test counties). Lower is better; dashed amber line = baseline."))
save(fig4, "us-model-errors")

# Figure 5: nationwide, growth in the number of fast-food restaurants vs rent growth
ff_pts = alt.Chart(us_plot).mark_circle(size=28, opacity=0.55, color=BLUE).encode(
    x=alt.X("ff_growth:Q", title="Change in number of fast-food restaurants, 2016–2020",
            axis=pct, scale=alt.Scale(domain=[-0.3, 0.5], clamp=True)),
    y=alt.Y("rent_growth_16_20:Q", title="Rent growth, 2016–2020", axis=pct),
    tooltip=["RegionName:N", "State:N"])
ff_line = ff_pts.transform_regression("ff_growth", "rent_growth_16_20").mark_line(color=AMBER, strokeWidth=2.5)
ff_out = int(((us_plot["ff_growth"] < -0.3) | (us_plot["ff_growth"] > 0.5)).sum())
fig5 = (ff_pts + ff_line).properties(
    width=560, height=330,
    title=alt.Title("Nationwide: fast-food growth vs. rent growth, 2016–2020",
                    subtitle=[f"{len(us)} U.S. counties. Amber line = least-squares fit "
                              f"(r = {stats['us_corr_ffgrowth_vs_16_20']:.2f}).",
                              f"{ff_out} {'county' if ff_out == 1 else 'counties'} with a change outside −30% to +50% "
                              f"{'is' if ff_out == 1 else 'are'} drawn at the edge."]))
save(fig5, "us-ffgrowth-vs-rent")

print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in stats.items()}, indent=2))
print(ca_scores.round(4).to_string(index=False))
print(us_check.round(4).to_string(index=False))
