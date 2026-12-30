"""Ramos alfa que diferem entre IAEA/ENSDF e NUBASE2020: razao entre meia-vida alfa medida e a prevista pelo tunelamento."""
import numpy as np,pandas as pd
e=pd.read_csv('results/alpha_even_even.csv'); C={}
for k,g in e[(e.dif.abs()<.6)].groupby('regiao'): C[k]=np.linalg.lstsq(np.c_[g.x,g.w,np.ones(len(g))],g.y,rcond=None)[0]
t=pd.read_csv('dados/ground_states.csv',low_memory=False); t['A']=t.z+t.n; t['Q']=pd.to_numeric(t.qa,errors='coerce')/1000
x=pd.read_csv('results/alpha_two_tables.csv').merge(t[['A','z','n','Q','jp']],on=['A','z'])
x=x[(x.a_nb>0)&(x.a_en>0)&(x.Q>0)&(x.z>=70)]; x=x[abs(np.log(x.a_nb/x.a_en))>.3].copy()
zd=x.z-2;Ad=x.A-4;mu=4*Ad/x.A
c=np.array([C['N<=126' if n<=126 else 'N>126'] for n in x.n])
lp=c[:,0]*2*zd*np.sqrt(mu/x.Q)+c[:,1]*np.sqrt(mu*2*zd*(Ad**(1/3)+4**(1/3)))+c[:,2]
x['HF_iaea']=x.T_en/(x.a_en/100)/10**lp; x['HF_nubase']=x.T_nb/(x.a_nb/100)/10**lp
x['isomero?']=np.where(abs(np.log(x.T_nb/x.T_en))>.3,'meia-vida tambem difere','')
print(x[['nome','jp','Q','T_en','T_nb','a_en','ano_en','a_nb','ua_nb','HF_iaea','HF_nubase','isomero?']].to_string(index=False,float_format='%.3g'))
