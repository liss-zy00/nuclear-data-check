"""Pb-191 contra os vizinhos par-par Pb-190 e Pb-192: interpola log T_alfa em 1/sqrt(Q), sem usar a UDL."""
import numpy as np,pandas as pd
x=pd.read_csv('results/alpha_two_tables.csv'); t=pd.read_csv('dados/ground_states.csv',low_memory=False); t['A']=t.z+t.n; t['Q']=pd.to_numeric(t.qa,errors='coerce')/1000; t['uQ']=pd.to_numeric(t.unc_qa,errors='coerce')/1000
x=x[x.z==82].merge(t[['A','z','Q','uQ']],on=['A','z']).set_index('A')
print(x.loc[[188,189,190,191,192,194],['T_en','a_en','ua_en','ano_en','T_nb','a_nb','ua_nb','Q','uQ']])
for tab in ('en','nb'):
    f=lambda A: np.log10(x[f'T_{tab}'][A]/(x[f'a_{tab}'][A]/100))
    q=lambda A,d=0: 1/np.sqrt(x.Q[A]+d)
    for d in (-.04,0,.04):
        p=np.interp(q(191,d),[q(190),q(192)],[f(190),f(192)])
        print(tab,f'dQ={d:+.2f}','ramo esperado %',round(100*x.T_nb[191]/10**p,4),'| 0,51% seria',round(10**p/(x.T_nb[191]/.0051),1),'x mais rapido; 0,013%:',round(x.T_nb[191]/.00013/10**p,1),'x mais lento')
