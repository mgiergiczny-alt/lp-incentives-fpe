import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#666666','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':0.6,'axes.axisbelow':True})
P=pd.read_csv('data/panel.csv'); P['other_ha']=P.rev_ha-P.sal_ha-P.field_ha-P.ebit_ha
NAME={'AT':'ÖBf (AT)','CZ':'LČR (CZ)','DE-BY':'BaySF (DE-BY)','FI':'Metsähallitus (FI)','LT':'VMU (LT)','LV':'LVM (LV)','PL':'PGL LP (PL)','SE':'Sveaskog (SE)','SK':'LESY SR (SK)'}
BLUE,ORG,GREY='#257de0','#f47230','#b3b3b3'
col=lambda o: BLUE if o=='PL' else (ORG if o=='SK' else GREY)
# Fig1: white collars per 1000 ha
fig,ax=plt.subplots(figsize=(6.3,3.6))
for o,g in P.groupby('org'):
    ax.plot(g.year,g.wc_1000ha,color=col(o),lw=2 if o in('PL','SK') else 1.4,marker='o',ms=3)
    y=g.wc_1000ha.iloc[-1]; off={'LT':0.07,'AT':-0.07,'FI':-0.05,'SE':0.07}.get(o,0)
    ax.text(2024.25,y+off,NAME[o],va='center',fontsize=7.5,color='#191919' if o in('PL','SK') else '#666666')
ax.set_xlim(2015,2026.6); ax.set_ylim(0,3.6); ax.set_ylabel('White-collar employees per 1000 ha'); ax.set_xticks(range(2015,2025))
fig.tight_layout(); fig.savefig('fig/fig1_staff.pdf'); fig.savefig('fig/fig1_staff.png',dpi=160)
# Fig2: scale
M=P[P.year>=2016].groupby('org').mean(numeric_only=True)
fig,ax=plt.subplots(figsize=(5.2,3.8))
for o,r in M.iterrows():
    ax.scatter(r.area_mha,r.wc_1000ha,s=46,color=col(o),edgecolor='white',linewidth=1.5,zorder=3)
    OFF={'DE-BY':(-30,8),'LT':(6,-11),'AT':(6,-10),'SE':(-30,-13),'FI':(-40,-13),'CZ':(6,2),'SK':(6,3),'LV':(6,3),'PL':(-20,8)}
    ax.annotate(NAME[o],(r.area_mha,r.wc_1000ha),xytext=OFF[o],textcoords='offset points',fontsize=7.5,color='#191919' if o in ('PL','SK') else '#666666')
d=M.drop('PL'); b=np.polyfit(np.log(d.area_mha),np.log(d.wc_1000ha),1); xx=np.linspace(0.45,8,50)
ax.plot(xx,np.exp(b[1])*xx**b[0],color='#666666',lw=1,ls='--'); ax.text(0.45,0.055,f'fit without PL: b = {b[0]:.2f}',fontsize=7.5,color='#666666')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel('Forest land managed (million ha, log scale)'); ax.set_ylabel('White-collar employees per 1000 ha (log)')
ax.set_xticks([0.5,1,2,4,8]); ax.set_xticklabels(['0.5','1','2','4','8']); ax.set_yticks([0.1,0.3,1,3]); ax.set_yticklabels(['0.1','0.3','1','3']); ax.set_xlim(0.4,14)
fig.tight_layout(); fig.savefig('fig/fig2_scale.pdf'); fig.savefig('fig/fig2_scale.png',dpi=160)
# Fig3: EBIT vs revenue small multiples
S=P[P.year>=2016]; orgs=['AT','CZ','DE-BY','FI','LT','LV','SE','SK','PL']
fig,axs=plt.subplots(3,3,figsize=(6.5,6),sharex=False,sharey=False)
for ax,o in zip(axs.flat,orgs):
    g=S[S.org==o]; c=BLUE if o=='PL' else ('#191919' if o!='SK' else ORG)
    ax.scatter(g.rev_ha,g.ebit_ha,s=16,color=c,edgecolor='white',linewidth=1,zorder=3)
    b=np.polyfit(g.rev_ha,g.ebit_ha,1); xx=np.linspace(g.rev_ha.min(),g.rev_ha.max(),10); ax.plot(xx,np.polyval(b,xx),color=c,lw=1.2)
    ax.set_title(f'{NAME[o]}\nslope = {b[0]:.2f}',fontsize=8)
    ax.tick_params(labelsize=7)
fig.supxlabel('Revenue (EUR/ha)',fontsize=9); fig.supylabel('Operating profit, EBIT (EUR/ha)',fontsize=9)
fig.tight_layout(); fig.savefig('fig/fig3_ebit_rev.pdf'); fig.savefig('fig/fig3_ebit_rev.png',dpi=160)
# Fig4: decomposition of revenue change
L=pd.read_csv('data/longdiff.csv').set_index('org').drop('LT')
order=L.ebit_ha_pct.sort_values().index
comp=[('sal_ha','White-collar salaries','#257de0'),('field_ha','Contractors and blue-collar wages','#f47230'),('other_ha','Other costs','#00b894'),('ebit_ha','Operating profit (EBIT)','#f2a600')]
fig,ax=plt.subplots(figsize=(6.5,3.6))
x=np.arange(len(order))
for sign in (1,-1):
    base=np.zeros(len(order))
    for k,lab,c in comp:
        v=L.loc[order,k].values; v=np.where(np.sign(v)==sign,v,0)
        ax.bar(x,v,bottom=base,color=c,width=0.62,edgecolor='white',linewidth=1,label=lab if sign==1 else None); base+=v
for i,o in enumerate(order): ax.text(i,L.loc[o,[k for k,_,_ in comp]].clip(lower=0).sum()+8,f'+{L.loc[o,"rev_ha"]:.0f}',ha='center',fontsize=7,color='#191919')
ax.axhline(0,color='#666666',lw=0.8); ax.set_xticks(x); ax.set_xticklabels([NAME[o] for o in order],rotation=30,ha='right',fontsize=7.5)
ax.set_ylabel('Change, 2016–19 to 2022–24 (EUR/ha)'); ax.legend(fontsize=7.5,frameon=False,ncol=2,loc='upper left')
fig.tight_layout(); fig.savefig('fig/fig4_decomp.pdf'); fig.savefig('fig/fig4_decomp.png',dpi=160)
