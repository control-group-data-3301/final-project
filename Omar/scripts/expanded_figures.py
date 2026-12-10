from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import LeaveOneGroupOut, cross_val_predict, GridSearchCV
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeRegressor
from sklearn.dummy import DummyRegressor
root=Path(__file__).resolve().parents[1]
figdir=root/'figures'; figdir.mkdir(exist_ok=True)
college=pd.read_csv(root/'data/expanded_college_historical.csv'); rent=pd.read_csv(root/'data/expanded_zillow_historical.csv')
df=college.merge(rent,on=['city','year'],validate='one_to_one'); df['off_campus_students']=df.undergraduate_enrollment*df.off_campus_pct/100; df['student_demand_ratio']=df.off_campus_students/df.renter_occupied_units; df['rent_change']=df.next_year_rent-df.rent; df['rent_growth_pct']=100*df.rent_change/df.rent
assert len(df)==37 and df.city.nunique()==10
train=df[df.year<2024]; test=df[df.year==2024]; original=['Berkeley','Chico','Davis','San Luis Obispo','Santa Cruz']; features={'Demand only':['student_demand_ratio'],'Current rent only':['rent'],'Rent + demand':['rent','student_demand_ratio']}
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white','axes.labelcolor':'#262b30','text.color':'#262b30'})
colors=dict(zip(sorted(df.city.unique()),plt.get_cmap('tab10').colors))
modelcolors={'Persistence':'#527d68','Demand only':'#c18542','Current rent only':'#4076a4','Rent + demand':'#8069a9'}
def save(name):
 plt.tight_layout(); plt.savefig(figdir/('expanded-'+name+'.png'),dpi=170,bbox_inches='tight'); plt.close()
def bars(series,name,xlabel='MAE ($ per month)',colors=None):
 s=series.sort_values(ascending=False); fig,ax=plt.subplots(figsize=(7.6,max(3.1,len(s)*.43+1.3))); b=ax.barh(s.index,s.values,color=colors or '#4076a4'); ax.bar_label(b,fmt='%.2f',padding=4,fontsize=10); ax.set_xlim(0,max(s)*1.23); ax.set_xlabel(xlabel); ax.grid(axis='x',alpha=.2); ax.set_axisbelow(True); save(name)
latest=df[df.year==2024].sort_values('student_demand_ratio'); bars(latest.set_index('city').student_demand_ratio,'demand','Estimated students per renter-occupied unit')
history=pd.concat([rent[['city','year','rent']],rent[rent.year==2024][['city','next_year_rent']].rename(columns={'next_year_rent':'rent'}).assign(year=2025)])
fig,ax=plt.subplots(figsize=(8,4.5))
for city,g in history.groupby('city'): ax.plot(g.year,g.rent,marker='o',label=city,color=colors[city])
ax.set(xticks=range(2021,2026),ylabel='Average monthly rent ($)',xlabel='Year'); ax.legend(loc='center left',bbox_to_anchor=(1,0.5),fontsize=9,frameon=False); ax.grid(alpha=.2); save('rent-history')
def scatter(x,y,xlabel,ylabel,name,center=False):
 fig,ax=plt.subplots(figsize=(8.4,4.8)); data=df.copy();
 if center:
  for c in [x,y]: data[c]=data[c]-data.groupby('city')[c].transform('mean')
 markers=dict(zip(range(2021,2025),['o','s','^','D']))
 for (city,year),g in data.groupby(['city','year']): ax.scatter(g[x],g[y],color=colors[city],marker=markers[year],s=60,alpha=.9,edgecolors='white',linewidths=.4)
 a,b=np.polyfit(data[x],data[y],1); xx=np.array([data[x].min(),data[x].max()]); ax.plot(xx,a*xx+b,color='#222',lw=1.6); ax.set(xlabel=xlabel,ylabel=ylabel); ax.grid(alpha=.2); ax.set_axisbelow(True)
 city_handles=[Line2D([],[],marker='o',linestyle='',color=c,label=k,markersize=6) for k,c in colors.items()]
 year_handles=[Line2D([],[],marker=m,linestyle='',color='#444',label=str(yr),markersize=6) for yr,m in markers.items()]
 legend=ax.legend(handles=city_handles,title='City',loc='upper left',bbox_to_anchor=(1.02,1),frameon=False,fontsize=8); ax.add_artist(legend); ax.legend(handles=year_handles,title='Predictor year',loc='lower left',bbox_to_anchor=(1.02,0),frameon=False,fontsize=8); save(name)
scatter('student_demand_ratio','next_year_rent','Student demand ratio','Next-year rent ($)','association'); scatter('student_demand_ratio','rent_growth_pct','Student demand ratio','Next-year rent growth (%)','growth'); scatter('student_demand_ratio','next_year_rent','Demand minus city mean','Future rent minus city mean ($)','within',True)
def metric(y,p): return dict(MAE=mean_absolute_error(y,p),RMSE=np.sqrt(mean_squared_error(y,p)))
y=test.next_year_rent; preds=pd.DataFrame({'city':test.city,'actual':y,'Persistence':test.rent}); rows=[{'Model':'Persistence',**metric(y,test.rent)}]
for name,cols in features.items():
 p=LinearRegression().fit(train[cols],train.next_year_rent).predict(test[cols]); preds[name]=p; rows.append({'Model':name,**metric(y,p)})
hold=pd.DataFrame(rows).set_index('Model'); print('HOLDOUT',hold.round(2)); bars(hold.MAE,'holdout')
common=test[test.city.isin(original)]; comp=[]
for label,t in [('Original 5',train[train.city.isin(original)]),('Expanded 10',train)]:
 for name,cols in features.items(): comp.append({'Training sample':label,'Model':name,**metric(common.next_year_rent,LinearRegression().fit(t[cols],t.next_year_rent).predict(common[cols]))})
comp=pd.DataFrame(comp); print('SAME FIVE',comp.round(2)); ax=comp.pivot(index='Model',columns='Training sample',values='MAE')[['Original 5','Expanded 10']].plot.barh(figsize=(8,3.7),color=['#8e99a5','#4076a4']); ax.set_xlabel('MAE ($ per month), same five test cities'); ax.legend(frameon=False); ax.grid(axis='x',alpha=.2); save('same-five')
all_features={**features,'Enrollment only':['undergraduate_enrollment'],'Off-campus percentage only':['off_campus_pct'],'Rental units only':['renter_occupied_units'],'Off-campus students only':['off_campus_students'],'Rent + off-campus students':['rent','off_campus_students'],'Rent + rental units':['rent','renter_occupied_units'],'Rent + separate components':['rent','undergraduate_enrollment','off_campus_pct','renter_occupied_units']}
folds=list(LeaveOneGroupOut().split(train,groups=train.city)); yt=train.next_year_rent
methods={'Linear regression':LinearRegression(),'KNN (K=3)':make_pipeline(StandardScaler(),KNeighborsRegressor(n_neighbors=3)),'Regression tree (depth=2)':DecisionTreeRegressor(max_depth=2,random_state=42)}
cv=[{'Method':'Persistence','Features':'Current rent only',**metric(yt,train.rent)},{'Method':'Training mean','Features':'None',**metric(yt,cross_val_predict(DummyRegressor(),train[['rent']],yt,cv=folds))}]
for method,model in methods.items():
 for name,cols in all_features.items(): cv.append({'Method':method,'Features':name,**metric(yt,cross_val_predict(model,train[cols],yt,cv=folds))})
cv=pd.DataFrame(cv); best=cv.sort_values('MAE').groupby('Method').head(1); print('CV',best.round(2)); bars(best.set_index('Method').MAE,'cv-best'); subset=cv[cv.Method.isin(methods)&cv.Features.isin(features)]; ax=subset.pivot(index='Method',columns='Features',values='MAE')[list(features)].plot.barh(figsize=(8,4.1),color=[modelcolors[k] for k in features]); ax.set_xlabel('Pooled geographic CV MAE ($ per month)'); ax.legend(frameon=False,fontsize=9); ax.grid(axis='x',alpha=.2); save('cv-demand')
knn=GridSearchCV(make_pipeline(StandardScaler(),KNeighborsRegressor()),{'kneighborsregressor__n_neighbors':[1,2,3,4,5,7],'kneighborsregressor__metric':['euclidean','manhattan'],'kneighborsregressor__weights':['uniform','distance']},scoring='neg_mean_absolute_error',cv=folds).fit(train[features['Rent + demand']],yt); print('KNN',knn.best_params_,-knn.best_score_); grid=pd.DataFrame(knn.cv_results_); grid['MAE']=-grid.mean_test_score; fig,ax=plt.subplots(figsize=(7.5,4));
for (m,w),g in grid.groupby(['param_kneighborsregressor__metric','param_kneighborsregressor__weights']):
 g=g.sort_values('param_kneighborsregressor__n_neighbors'); ax.plot(g.param_kneighborsregressor__n_neighbors,g.MAE,marker='o',label=f'{m}, {w}')
ax.set(xlabel='Number of neighbors (K)',ylabel='Mean fold MAE ($)',xticks=[1,2,3,4,5,7]); ax.legend(frameon=False,fontsize=9); ax.grid(alpha=.2); save('knn')
growth=[]
for target in ['rent_change','rent_growth_pct']:
 for name,cols in features.items():
  p=LinearRegression().fit(train[cols],train[target]).predict(test[cols]); p=test.rent+p if target=='rent_change' else test.rent*(1+p/100); growth.append({'Target':target,'Features':name,**metric(y,p)})
growth=pd.DataFrame(growth); print('TARGETS',growth.round(2)); s=growth.assign(label=growth.Target.map({'rent_change':'Dollar change','rent_growth_pct':'Percent growth'})+' / '+growth.Features).set_index('label').MAE; s.loc['Persistence']=hold.loc['Persistence','MAE']; bars(s,'targets')
fig,ax=plt.subplots(figsize=(8,5)); e=preds.set_index('city'); error=e[list(modelcolors)].subtract(e.actual,axis=0); error[['Persistence','Current rent only','Rent + demand']].plot.barh(ax=ax,color=[modelcolors[k] for k in ['Persistence','Current rent only','Rent + demand']]); ax.axvline(0,color='#333',lw=1); ax.set_xlabel('Predicted minus actual rent ($ per month)'); ax.legend(frameon=False,fontsize=9); ax.grid(axis='x',alpha=.2); save('errors')
fig,axs=plt.subplots(2,2,figsize=(8,7),sharex=True,sharey=True)
for ax,(name,c) in zip(axs.flat,modelcolors.items()):
 ax.plot([1400,3700],[1400,3700],'--',color='#777'); ax.scatter(preds.actual,preds[name],color=c); ax.set_title(name); ax.set(xlim=(1400,3700),ylim=(1400,3700)); ax.grid(alpha=.15)
fig.supxlabel('Actual rent ($)'); fig.supylabel('Predicted rent ($)'); save('predictions')
for name,table in [('holdout',hold.reset_index()),('same-five',comp),('geographic-cv',cv),('knn-grid',grid),('alternative-targets',growth),('predictions',preds)]: table.to_csv(root/'data'/f'expanded-{name}.csv',index=False)
