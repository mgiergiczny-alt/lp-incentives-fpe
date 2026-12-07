import pandas as pd,numpy as np,statsmodels.formula.api as smf,itertools
P=pd.read_csv('data/panel.csv'); P['other_ha']=P.rev_ha-P.sal_ha-P.field_ha-P.ebit_ha; P['PL']=(P.org=='PL').astype(int)
S=P[P.year>=2016].copy()
def wcr(y,d,term='rev_ha:PL'):
    f=f'{y}~rev_ha+rev_ha:PL+C(org)+C(year)'
    full=smf.ols(f,d).fit(cov_type='cluster',cov_kwds={'groups':d.org}); t0=full.params[term]/full.bse[term]
    r=smf.ols(f'{y}~rev_ha+C(org)+C(year)',d).fit(); fit=r.fittedvalues; u=r.resid
    orgs=sorted(d.org.unique()); ts=[]
    for w in itertools.product([-1,1],repeat=len(orgs)):
        W=d.org.map(dict(zip(orgs,w)))
        dd=d.copy(); dd[y]=fit+u*W
        m=smf.ols(f,dd).fit(cov_type='cluster',cov_kwds={'groups':dd.org}); ts.append(m.params[term]/m.bse[term])
    ts=np.array(ts); return full.params[term],full.bse[term],np.mean(np.abs(ts)>=abs(t0))
res=[]
for y in ['ebit_ha','sal_ha','field_ha','other_ha']:
    d=S.dropna(subset=[y,'rev_ha']).reset_index(drop=True)
    m=smf.ols(f'{y}~rev_ha+rev_ha:PL+C(org)+C(year)',d).fit(cov_type='cluster',cov_kwds={'groups':d.org})
    g,se,p=wcr(y,d); res.append(dict(dep=y,n=len(d),beta=m.params['rev_ha'],beta_se=m.bse['rev_ha'],gamma=g,gamma_se=se,p_wcr=p,plslope=m.params['rev_ha']+g,r2w=m.rsquared))
R=pd.DataFrame(res); print(R.round(3).to_string()); R.to_csv('data/fe_results.csv',index=False)
# robustness: margin (EBIT/revenue) on revenue; drop SE; per m3
print('robust EBIT')
for lab,d in [('noSE',S[S.org!='SE']),('noSK',S[S.org!='SK']),('2018+',S[S.year>=2018])]:
    d=d.dropna(subset=['ebit_ha']).reset_index(drop=True)
    m=smf.ols('ebit_ha~rev_ha+rev_ha:PL+C(org)+C(year)',d).fit(cov_type='cluster',cov_kwds={'groups':d.org})
    print(lab,round(m.params['rev_ha'],3),round(m.params['rev_ha:PL'],3),round(m.bse['rev_ha:PL'],3))
d=S.dropna(subset=['ebit_m3','rev_m3']).reset_index(drop=True)
m=smf.ols('ebit_m3~rev_m3+rev_m3:PL+C(org)+C(year)',d).fit(cov_type='cluster',cov_kwds={'groups':d.org})
print('m3',round(m.params['rev_m3'],3),round(m.params['rev_m3:PL'],3),round(m.bse['rev_m3:PL'],3))
# long difference decomposition 2016-19 vs 2022-24
A=S[S.year.between(2016,2019)].groupby('org').mean(numeric_only=True); B=S[S.year.between(2022,2024)].groupby('org').mean(numeric_only=True)
D=(B-A)[['rev_ha','sal_ha','field_ha','other_ha','ebit_ha','wc_1000ha','net_ha']]
for c in ['sal_ha','field_ha','other_ha','ebit_ha']: D[c+'_pct']=100*D[c]/D.rev_ha
print(D.round(1).to_string()); D.to_csv('data/longdiff.csv')
