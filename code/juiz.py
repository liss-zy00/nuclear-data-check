"""A previsao do tunelamento julga: para os par-par com ramo diferente nas duas tabelas, qual valor fica mais perto da curva?"""
import numpy as np, pandas as pd
e=pd.read_csv('results/alpha_even_even.csv'); x=pd.read_csv('results/alpha_two_tables.csv')
m=e.merge(x[['A','z','a_nb','ua_nb','T_nb','a_lim','br_nb']],on=['A','z'])
m['res_nb']=m.dif+np.log10((m.T_nb/(m.a_nb/100))/m.Ta)
d=m[(abs(m.res_nb-m.dif)>.1)]
print('par-par com valor alfa diferente (>0,1 dex):',len(d)); print(d[['nome','br','a_nb','half_life_sec','T_nb','dif','res_nb','corte']].round(3).to_string(index=False))
lim=m[m.a_nb.isna()]; print('\nna IAEA como medida, sem medida na NUBASE:'); print(lim[['nome','br','a_lim','br_nb','dif']].to_string(index=False))
ok=m[m.a_nb.notna()].copy(); ok['z_']=ok.res_nb/np.hypot(.165,np.hypot(ok.err,0)); 
print('\nmaiores desvios que sobram com o valor NUBASE'); print(ok.reindex(ok.z_.abs().sort_values(ascending=False).index)[['nome','z','n','Q','a_nb','ua_nb','T_nb','res_nb','err','z_','corte']].head(14).round(4).to_string(index=False))
