import pandas as pd,numpy as np,statsmodels.formula.api as smf,sys
P=pd.read_csv('data/panel.csv')
P['other_ha']=P.rev_ha-P.sal_ha-P.field_ha-P.ebit_ha
P['PL']=(P.org=='PL').astype(int)
S=P[P.year>=2016].copy()
print('--- means 2016-2024')
M=S.groupby('org')[['area_mha','wc_1000ha','rev_ha','sal_ha','field_ha','other_ha','ebit_ha','net_ha','sal_share','rev_m3','sal_m3','field_m3','ebit_m3','harv_ha','harv_growth']].mean().round(1)
print(M.to_string()); M.to_csv('data/means.csv')
print('median excl PL'); print(M.drop('PL').median().round(1).to_string())
# org-specific slopes
print('--- org slopes on revenue/ha (2016-2024)')
out=[]
for o,g in S.groupby('org'):
    r={'org':o}
    for y in ['ebit_ha','sal_ha','field_ha','other_ha']:
        gg=g.dropna(subset=[y,'rev_ha'])
        if len(gg)>=6:
            m=smf.ols(f'{y}~rev_ha+year',gg).fit(); r[y]=m.params['rev_ha']; r[y+'_se']=m.bse['rev_ha']; r[y+'_n']=len(gg)
    out.append(r)
O=pd.DataFrame(out).set_index('org'); print(O.round(2).to_string()); O.to_csv('data/slopes.csv')
# pooled FE with PL interaction
print('--- FE panel')
for y in ['ebit_ha','sal_ha','field_ha','other_ha']:
    d=S.dropna(subset=[y,'rev_ha'])
    m=smf.ols(f'{y}~rev_ha+rev_ha:PL+C(org)+C(year)',d).fit(cov_type='cluster',cov_kwds={'groups':d.org})
    print(y,len(d),'beta',round(m.params['rev_ha'],3),round(m.bse['rev_ha'],3),'gamma',round(m.params['rev_ha:PL'],3),round(m.bse['rev_ha:PL'],3))
# scale
print('--- scale')
for drop in [[],['PL'],['PL','FI','SE']]:
    d=M.drop(drop) if drop else M
    m=smf.ols('np.log(wc_1000ha)~np.log(area_mha)',d.reset_index()).fit()
    print(drop,round(m.params.iloc[1],2),round(m.pvalues.iloc[1],3),len(d))
