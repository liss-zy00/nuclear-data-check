"""Meias-vidas alfa par-par contra a previsao do tunelamento (lei universal UDL), usando a tabela da IAEA."""
import numpy as np, pandas as pd
t=pd.read_csv('dados/ground_states.csv',low_memory=False)
t['A']=t.z+t.n
def num(c): return pd.to_numeric(t[c],errors='coerce')
t['Q']=num('qa')/1000; t['uQ']=num('unc_qa')/1000; t['T']=num('half_life_sec'); t['uT']=num('unc_hls')
br=np.full(len(t),np.nan); ub=np.zeros(len(t))
for k in '123':
    m=t['decay_'+k].astype(str).str.strip()=='A'; br[m]=num(f'decay_{k}_%')[m]; ub[m]=num(f'unc_{k}')[m].fillna(0)
t['br']=br; t['ub']=ub
e=t[(t.z%2==0)&(t.n%2==0)&(t.z>=52)&(t.br>0)&(t['T']>0)&(t.Q>0)&t.operator_hl.isna()].copy()
e['Ta']=e['T']/(e.br/100)
zd=e.z-2; Ad=e.A-4; mu=4*Ad/e.A
e['x']=2*zd*np.sqrt(mu/e.Q); e['w']=np.sqrt(mu*2*zd*(Ad**(1/3)+4**(1/3)))
e['y']=np.log10(e.Ta)
e['regiao']=np.where(e.n<=126,'N<=126','N>126')
e['lado']=np.where(e.z<=82,'Z<=82','Z>82')
out=[]
for _,g in e.groupby('regiao'):
    X=np.c_[g.x,g.w,np.ones(len(g))]; k=np.ones(len(g),bool)
    for _i in range(10):
        c=np.linalg.lstsq(X[k],g.y[k],rcond=None)[0]; r=g.y-X@c; s=1.4826*np.median(abs(r[k]-np.median(r[k]))); k=(abs(r)<4*s).values
    g=g.assign(res=r,s=s,
      err=np.sqrt((0.4343*g.uT.fillna(0)/g['T'])**2+(0.4343*g.ub/g.br)**2+(c[0]*g.x/2*g.uQ.fillna(0)/g.Q)**2))
    print(_,len(g),'coef',c.round(3),'dispersao dex',round(s,3)); out.append(g)
e=pd.concat(out); 
# residuo local: compara com vizinhos do mesmo elemento e dos elementos ao lado
def loc(r):
    m=((e.z-r.z).abs()<=2)&((e.n-r.n).abs()<=4)&(e.index!=r.name); return e.res[m].median() if m.sum()>=3 else np.nan
e['viz']=e.apply(loc,axis=1); e['dif']=e.res-e.viz
e['sig']=e.dif/np.sqrt(e.err**2+(1.4826*(e.dif-e.dif.median()).abs().median())**2)
e['nome']=e.A.astype(str)+e.symbol
e['corte']=e['ENSDFpublicationcut-off']
print('nucleos',len(e),'dispersao local',round(1.4826*(e.dif-e.dif.median()).abs().median(),3))
e.to_csv('results/alpha_even_even.csv',index=False)
c=['nome','z','n','Q','uQ','half_life','unc_hl','unit_hl','br','ub','res','dif','err','sig','corte']
pd.set_option('display.width',250)
print(e.reindex(e.sig.abs().sort_values(ascending=False).index)[c].head(35).round(3).to_string(index=False))
