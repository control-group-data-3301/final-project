from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error
root = Path(__file__).resolve().parents[1]
a = pd.read_csv(root / 'data/college_town_cleaned_historical.csv')
b = pd.read_csv(root / 'data/zillow_cleaned_historical.csv')
df = a.merge(b, on=['city','year'], validate='one_to_one')
assert len(df) == 18 and (df.renter_occupied_units > 0).all()
df['student_demand_ratio'] = df.undergraduate_enrollment * df.off_campus_pct / 100 / df.renter_occupied_units
assert df[['student_demand_ratio','rent','next_year_rent']].notna().all().all()
rows = []
for year in [2023,2024]:
    train = df[df.year < year]
    holdout = df[df.year == year]
    y = holdout.next_year_rent
    for name, features in [('Persistence baseline',[]),('Rent-only',['rent']),('Combined',['rent','student_demand_ratio']),('Demand-only',['student_demand_ratio'])]:
        if features:
            model = make_pipeline(StandardScaler(), LinearRegression())
            model.fit(train[features],train.next_year_rent)
            pred = model.predict(holdout[features])
        else:
            pred = holdout.rent
        rows.append({'model':name,'predictor_year':year,'MAE':mean_absolute_error(y,pred),'RMSE':np.sqrt(mean_squared_error(y,pred))})
scores = pd.DataFrame(rows)
scores.to_csv(root/'data/model_scores.csv',index=False)
df.to_csv(root/'data/modeling_data.csv',index=False)
fig, ax = plt.subplots(figsize=(8,4.7))
for city,g in df.groupby('city'):
    ax.scatter(g.student_demand_ratio,g.next_year_rent,label=city,s=45)
ax.set(xlabel='Off-campus / commuting undergraduates per renter-occupied unit',ylabel='Next-year monthly rent ($)')
ax.legend(frameon=False,fontsize=9); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(root/'figures/demand-rent.png',dpi=180); plt.close(fig)
fig,ax = plt.subplots(figsize=(8,4.5))
scores.pivot(index='model',columns='predictor_year',values='MAE').reindex(['Persistence baseline','Rent-only','Combined','Demand-only']).rename(columns={2023:'Validation',2024:'Test'}).plot.bar(ax=ax,rot=15,color=['#365d79','#d18a45'])
ax.set(xlabel='',ylabel='Mean absolute error ($/month)'); ax.legend(frameon=False); ax.grid(axis='y',alpha=.2); fig.tight_layout(); fig.savefig(root/'figures/model-errors.png',dpi=180); plt.close(fig)
print(scores.round(2).to_string(index=False))
