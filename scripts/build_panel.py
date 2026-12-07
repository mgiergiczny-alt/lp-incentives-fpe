import openpyxl,glob,re,sys,pandas as pd,numpy as np
D=sys.argv[1]; out=sys.argv[2]
codes=['AT','CZ','DE-BY','FI','LT','LV','PL','SE','SK']
def num(v):
    if v is None: return np.nan
    s=str(v).strip().replace(',','.')
    if s in ('N/D','ND','-',''): return np.nan
    s=s.lstrip('>').lstrip('<')
    m=re.match(r'^(-?\d+(?:\.\d+)?)(\d\))?$',s)
    if m: return float(m.group(1))
    m=re.match(r'^(-?\d+(?:\.\d+)?)\d\)$',s)
    return float(m.group(1)) if m else np.nan
rows=[]
# per-ha files 2018-2023
lab={4:'wc_1000ha',5:'rev_ha',6:'rev_m3',7:'sub_ha',9:'sal_ha',10:'sal_m3',11:'sal_share',12:'field_ha',13:'field_m3',15:'ebit_ha',16:'ebit_m3',17:'tax_ha',19:'div_ha',21:'net_ha',23:'harv_ha',24:'growth_ha',25:'harv_growth'}
for f in sorted(glob.glob(D+'/Seliga_comparison_20*.xlsx')):
    y=int(re.search(r'comparison_(\d{4})',f).group(1))
    ws=openpyxl.load_workbook(f,data_only=True).worksheets[-1]
    R=[r for r in ws.iter_rows(values_only=True)]
    if y>=2018:
        assert 'white collar' in str(R[4][0]), (f,R[4][0])
        hdr=list(R[1])
        for c in codes:
            j=hdr.index(c); d={'org':c,'year':y}
            for i,k in lab.items(): d[k]=num(R[i][j])
            rows.append(d)
    else:
        hdr=list(R[1]); L={str(r[0]).split(' (')[0].strip():r for r in R if r[0]}
        def g(key,c):
            for k,r in L.items():
                if k.startswith(key): return num(r[hdr.index(c)])
            return np.nan
        for c in codes:
            A=g('Forest land',c)*1e6
            d={'org':c,'year':y,'area_mha':A/1e6}
            d['wc_1000ha']=g('- of which white',c)/A*1000
            d['rev_ha']=g('Revenues',c)*1e6/A
            d['sub_ha']=g('- of which subsidies',c)*1e6/A
            d['sal_ha']=g('Salaries',c)*1e6/A
            d['field_ha']=(g('Wages',c) if not np.isnan(g('Wages',c)) else 0)*1e6/A + g('Payments to contractors',c)*1e6/A if y>2015 else np.nan
            d['ebit_ha']=g('Operating profit',c)*1e6/A
            d['tax_ha']=g('Direct taxes',c)*1e6/A
            d['div_ha']=g('Dividend',c)*1e6/A
            d['net_ha']=d['tax_ha']+d['div_ha']-d['sub_ha']
            h=g('Timber harvesting',c); gr=g('Annual growth',c)
            d['harv_ha']=h*1e6/A if h==h else np.nan; d['growth_ha']=gr*1e6/A if gr==gr else np.nan
            for k in ('rev','sal','field','ebit'):
                d[k+'_m3']=d[k+'_ha']/d['harv_ha'] if d['harv_ha']==d['harv_ha'] else np.nan
            d['sal_share']=100*d['sal_ha']/d['rev_ha']; d['harv_growth']=100*d['harv_ha']/d['growth_ha']
            rows.append(d)
# 2024 from Lesnicka prace 2/2026 (table p.19), transcribed
t24={'wc_1000ha':[1.3,2.2,1.5,0.1,1.3,1.0,3.3,0.2,2.6],'rev_ha':[707,606,582,135,248,422,390,242,433],'rev_m3':[177,90,93,72,68,79,71,151,72],
'sub_ha':[3,32,19,0,7,0,3,1,9],'sal_ha':[103,62,87,8,42,34,108,12,68],'sal_m3':[25.8,9.1,13.9,4.4,11.6,6.4,19.8,7.4,11.3],'sal_share':[14.6,10.2,15.0,6.1,17.0,8.1,27.7,4.9,15.7],
'field_ha':[190,250,343,59,93,203,186,63,238],'field_m3':[47,37,55,32,26,38,34,39,40],'ebit_ha':[99,166,23,57,40,126,20,59,10],'ebit_m3':[24.6,24.6,3.7,30.9,10.9,23.7,3.8,36.7,1.7],
'tax_ha':[75,36,5,9,9,23,28,59,15],'div_ha':[20,116,0,31,59,80,7,35,0],'net_ha':[92,120,-14,40,61,103,33,92,6],'harv_ha':[4.0,6.8,6.2,1.9,3.6,5.3,5.5,1.6,6.0],'growth_ha':[6.2,8.3,7.6,3.6,8.5,7.6,8.6,4.1,6.2],'harv_growth':[65,81,82,52,43,70,63,39,96]}
for i,c in enumerate(codes):
    d={'org':c,'year':2024}; d.update({k:v[i] for k,v in t24.items()}); rows.append(d)
P=pd.DataFrame(rows)
area={'AT':0.51,'CZ':1.2,'DE-BY':0.76,'FI':3.5,'LT':1.05,'LV':1.39,'PL':7.3,'SE':3.05,'SK':0.89}
P['area_mha']=P.apply(lambda r: r['area_mha'] if r.get('area_mha')==r.get('area_mha') else area[r.org],axis=1)
P=P.sort_values(['org','year']); P.to_csv(out,index=False); print(P.groupby('year').size()); print(P[P.org=='PL'].round(1).to_string())
