import re,json,glob
num=r'(-?\d{1,3}(?:[ .]\d{3})*,\d)'
keys=[('rev_sales',r'Przychody netto ze sprzeda'),('rev_otherop',r'Pozostałe przychody operacyjne'),('rev_fin',r'Przychody finansowe'),
('cost_total',r'Razem koszty'),('rev_total',r'Razem przychody'),('cogs',r'Koszty sprzedanych'),('koz',r'Koszty ogólnego zarządu'),('cost_otherop',r'Pozostałe koszty operacyjne'),
('cost_fin',r'Koszty finansowe'),('gross',r'Zysk brutto'),('tax',r'Podatek dochodowy'),('net',r'Zysk netto')]
R={}
for f in sorted(glob.glob('sfg_20*.txt')):
    y=int(f[4:8]); t=open(f).read()
    idx=[m.start() for m in re.finditer('Razem przychody',t)]
    idx=[i for i in idx if 'Razem koszty' in t[i:i+2500]]
    if not idx: print(y,'no block'); continue
    i=idx[0]
    blk=t[i:i+3500]; d={}
    for line in blk.split('\n'):
        for k,p in keys:
            if re.search(p,line) and k not in d:
                m=re.findall(num,line)
                if m: d[k]=float(m[-1].replace(' ','').replace('.','').replace(',','.'))
    R[y]=d
json.dump(R,open('blk.json','w'),indent=0)
for y,d in sorted(R.items()): print(y,{k:round(v/1e3) for k,v in d.items()})
