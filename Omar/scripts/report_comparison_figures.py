from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
figdir=root/'figures'; figdir.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white'})
def save(name):
    plt.tight_layout(); plt.savefig(figdir/f'{name}.png',dpi=180,bbox_inches='tight'); plt.close()
cv=pd.read_csv(root/'data/expanded-geographic-cv.csv')
base=cv[cv.Method.isin(['Persistence','Training mean'])]
sub=cv[cv.Features.isin(['Demand only','Current rent only','Rent + demand']) & ~cv.Method.isin(['Persistence','Training mean'])]
fig,axs=plt.subplots(1,2,figsize=(10,5.5),sharey=True)
methods=['Linear regression','KNN (K=3)','Regression tree (depth=2)']; feats=['Current rent only','Rent + demand','Demand only']; colors=['#4076a4','#8069a9','#c18542']
for ax,metric in zip(axs,['MAE','RMSE']):
    for i,f in enumerate(feats):
        vals=[sub.loc[(sub.Method==m)&(sub.Features==f),metric].iloc[0] for m in methods]
        b=ax.barh(np.arange(3)+(i-1)*.23,vals,height=.21,color=colors[i],label=f); ax.bar_label(b,fmt='%.0f',padding=2,fontsize=8)
    for j,(_,r) in enumerate(base.iterrows()): ax.axvline(r[metric],color=['#527d68','#555555'][j],linestyle=['--',':'][j],lw=1.6,label=f'{r.Method} (${r[metric]:.0f})')
    ax.set(yticks=range(3),yticklabels=['Linear regression','KNN (3 neighbors)','Regression tree (depth 2)'],xlabel=f'{metric} ($ per month)',xlim=(0,1100)); ax.grid(axis='x',alpha=.18); ax.set_axisbelow(True); ax.legend(loc='upper right',fontsize=8,frameon=False)
axs[0].invert_yaxis(); fig.suptitle('Leave-one-city-out cross-validation: lower error is better',fontweight='bold'); save('expanded-cv-comparison')
p=pd.read_csv(root/'data/expanded-predictions.csv'); models=['Persistence','Demand only','Current rent only','Rent + demand']; colors=['#527d68','#c18542','#4076a4','#8069a9']; fig,axs=plt.subplots(2,2,figsize=(9,7),sharex=True,sharey=True)
for ax,m,c in zip(axs.flat,models,colors):
    e=p[m]-p.actual; ax.plot([1400,3700],[1400,3700],'--',color='#555'); ax.vlines(p.actual,p.actual,p[m],color=c,alpha=.65); ax.scatter(p.actual,p[m],color=c,s=35); ax.set_title(f'{m} | MAE ${e.abs().mean():.2f}'); ax.set(xlim=(1400,3700),ylim=(1400,3700)); ax.grid(alpha=.15); ax.set_aspect('equal')
fig.supxlabel('Actual 2025 monthly rent ($)'); fig.supylabel('Predicted 2025 monthly rent ($)'); save('expanded-predictions-annotated')
t=pd.read_csv(root/'data/expanded-alternative-targets.csv'); t['label']=t.Target.map({'rent_change':'Dollar change','rent_growth_pct':'Percentage change'})+' / '+t.Features; h=pd.read_csv(root/'data/expanded-holdout.csv'); b=h[h.Model=='Persistence'].iloc[0]; t=pd.concat([pd.DataFrame([{'label':'Persistence','MAE':b.MAE,'RMSE':b.RMSE}]),t],ignore_index=True); fig,ax=plt.subplots(figsize=(9,4.7)); y=np.arange(len(t));
for metric,offset,c in [('MAE',-.18,'#4076a4'),('RMSE',.18,'#c18542')]:
    bars=ax.barh(y+offset,t[metric],height=.32,label=metric,color=c); ax.bar_label(bars,fmt='%.2f',padding=3,fontsize=9)
ax.set(yticks=y,yticklabels=t.label,xlabel='Error in predicted monthly rent ($)',xlim=(0,100)); ax.invert_yaxis(); ax.legend(frameon=False); ax.grid(axis='x',alpha=.2); ax.set_axisbelow(True); save('expanded-targets-comparison')
