"""Onde a tabela da IAEA (ENSDF) e a NUBASE2020 discordam em meia-vida ou ramo alfa (estados fundamentais)."""
import re, numpy as np, pandas as pd
U={'ys':1e-24,'zs':1e-21,'as':1e-18,'fs':1e-15,'ps':1e-12,'ns':1e-9,'us':1e-6,'ms':1e-3,'s':1,'m':60,'h':3600,'d':86400}
Y=31556926; U.update({p+'y':Y*f for p,f in dict(zip(['','k','M','G','T','P','E','Z','Y'],10.**np.arange(0,27,3))).items()})
rows=[]
for L in open('dados/nubase2020.txt',encoding='utf-8'):
    if L[0]=='#' or L[7]!='0': continue
    T=L[69:78].strip(); un=L[78:80].strip(); d=L[81:88].strip(); br=L[119:209].strip()
    lim=bool(re.search(r'[#<>~]',T)); 
    try: t=float(T.strip('#<>~'))*U[un]
    except Exception: t=np.nan
    try: ut=float(d)*U[un]
    except Exception: ut=np.nan
    m=re.search(r'(?:^|;)A=([\d.eE+-]+)(?: ([\d.]+))?(?:;|$)',br)
    a=ua=np.nan
    if m:
        a=float(m[1]); s=m[1].split('e')[0]; dec=len(s.split('.')[1]) if '.' in s else 0
        if m[2]: ua=float(m[2])*(1 if '.' in m[2] else 10.**-dec)*(10**float(m[1].split('e')[1]) if 'e' in m[1] else 1)
    q=re.search(r'(?:^|;)A([~<>]=?|[ ]?\?)([\d.e-]*)',br)
    rows.append(dict(A=int(L[:3]),z=int(L[4:7]),nome=L[11:16].strip(),T_nb=t,uT_nb=ut,lim_nb=lim,a_nb=a,ua_nb=ua,a_lim=q[0].strip(';') if q else '',ano_nb=L[102:104],br_nb=br))
n=pd.DataFrame(rows).drop_duplicates(['A','z'])
t=pd.read_csv('dados/ground_states.csv',low_memory=False); t['A']=t.z+t.n
br=np.full(len(t),np.nan); ub=br.copy()
for k in '123':
    m=(t['decay_'+k].astype(str).str.strip()=='A').values
    br[m]=pd.to_numeric(t[f'decay_{k}_%'],errors='coerce')[m]; ub[m]=pd.to_numeric(t[f'unc_{k}'],errors='coerce')[m]
t['a_en']=br; t['ua_en']=ub; t['T_en']=pd.to_numeric(t.half_life_sec,errors='coerce'); t['uT_en']=pd.to_numeric(t.unc_hls,errors='coerce')
t['ano_en']=t['ENSDFpublicationcut-off'].astype(str).str[-4:]
x=n.merge(t[['A','z','T_en','uT_en','operator_hl','a_en','ua_en','ano_en']],on=['A','z'])
x.to_csv('results/alpha_two_tables.csv',index=False)
if __name__=='__main__':
    pd.set_option('display.width',230)
    h=x[(x.T_nb>0)&(x.T_en>0)&~x.lim_nb&x.operator_hl.isna()].copy()
    h['razao']=h.T_nb/h.T_en; h['sig']=(h.T_nb-h.T_en).abs()/np.hypot(h.uT_nb.fillna(0),h.uT_en.fillna(0))
    print('meias-vidas comparadas',len(h),'| iguais a 1%:',(abs(np.log(h.razao))<.01).sum(),'| >3 sigma:',(h.sig>3).sum(),'| >3 sigma e >20%:',((h.sig>3)&(abs(np.log(h.razao))>.18)).sum())
    print(h[(h.sig>3)&(abs(np.log(h.razao))>.18)&(h.T_nb>1e-3)].sort_values('sig',ascending=False)[['nome','T_en','uT_en','ano_en','T_nb','uT_nb','razao','sig']].head(25).to_string(index=False,float_format='%.4g'))
    a=x[(x.a_nb>0)&(x.a_en>0)].copy(); a['razao']=a.a_nb/a.a_en
    b=a[abs(np.log(a.razao))>.3]
    print('ramos alfa comparados',len(a),'| diferem >35%:',len(b))
    print(b[['nome','a_en','ua_en','ano_en','a_nb','ua_nb','razao','T_en']].to_string(index=False,float_format='%.4g'))
