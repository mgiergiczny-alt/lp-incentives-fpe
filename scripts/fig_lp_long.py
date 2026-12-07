import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':0.6,'axes.axisbelow':True})
D=pd.read_csv('data/lp_long_public.csv',index_col=0)/1000
D.index=D.index.astype(int); y=D.index
fig,axs=plt.subplots(1,2,figsize=(7.2,3.3))
ax=axs[0]
for c,lab,col in [('rev_sales','Sales revenue','#191919'),('cogs','Cost of products sold','#f47230'),('koz','General administrative costs','#257de0')]:
    s=D[c]; ax.plot(y,s,color=col,lw=2,marker='o',ms=2.5)
    ax.text(2025.4,s.iloc[-1],lab,va='center',fontsize=7.5,color='#191919')
ax.set_xlim(2007.5,2033); ax.set_ylabel('PLN billion (nominal)'); ax.set_title('(a) Revenue and costs',fontsize=9,loc='left')
for yy in (2022,): ax.axvline(yy,color='#b3b3b3',lw=0.8,ls='--')
ax.set_xticks([2008,2012,2016,2020,2024])
ax=axs[1]
for c,lab,col in [('odpis','Basic charge to forest fund','#00b894'),('fl_close','Forest fund balance (end of year)','#6a4ce2')]:
    s=D[c]; ax.plot(y,s,color=col,lw=2,marker='o',ms=2.5)
    ax.text(2025.4,s.iloc[-1]+(0.15 if c=='fl_close' else 0),lab.replace(' (end','\n(end').replace(' to forest','\nto forest'),va='center',fontsize=7.5,color='#191919')
ax.set_xlim(2007.5,2033); ax.set_title('(b) Forest fund',fontsize=9,loc='left'); ax.axvline(2022,color='#b3b3b3',lw=0.8,ls='--')
ax.set_xticks([2008,2012,2016,2020,2024])
fig.tight_layout(); fig.savefig('fig/fig5_lp_long.pdf'); fig.savefig('fig/fig5_lp_long.png',dpi=160)
