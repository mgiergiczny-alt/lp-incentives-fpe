import re,json
num=r'-?\d{1,3}(?: \d{3})*,\d{2}'
out={}
def parse(fn,ycur):
    t=open(fn).read()
    i=t.find('RACHUNEK'); t=t[i:]
    res={}
    for line in t.split('\n'):
        m=re.match(r'\s*(\d{2})\s+(.*)',line)
        if not m: continue
        code=int(m.group(1)); 
        if code>49 or code in res: continue
        vals=[float(v.replace(' ','').replace(',','.')) for v in re.findall(num,m.group(2))]
        lab=re.split(num,m.group(2))[0].strip()
        res[code]=(lab,vals)
    return res
for y in [2019,2021,2022,2023,2024,2025]:
    r=parse(f'rzis_{y}.txt',y)
    for code,(lab,vals) in r.items():
        if len(vals)>=1: out.setdefault(y,{})[code]=vals[0]
        if len(vals)>=2: out.setdefault(y-1,{}).setdefault(code,vals[1])
    if y==2019: print({c:l for c,(l,v) in r.items()})
json.dump(out,open('rzis.json','w'),indent=0)
for y in sorted(out): print(y,{c:round(out[y].get(c,0)/1e6) for c in [1,10,11,12,21,22,23,28,29,32,49]})
