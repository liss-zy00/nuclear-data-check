"""Procura erros de virgula e valores impossiveis: NUBASE2020 x IAEA/ENSDF x NUBASE2016, todos os modos de decaimento (estado fundamental)."""
import re,numpy as np,pandas as pd
from compara import U
def le(f,dy):
    T0,BR=(69,119) if dy==2020 else (60,110)
    out={}
    for L in open(f,encoding='latin-1'):
        if L[0]=='#' or len(L)<80 or L[7]!='0': continue
        try: A,z=int(L[:3]),int(L[4:7])
        except ValueError: continue
        s=L[T0:]; m=re.match(r'\s*([\d.]+)\s*([a-zA-Z]{1,2})\s+([\d.]+)?',s)
        t=ut=np.nan
        if m and m[2] in U:
            t=float(m[1])*U[m[2]]; ut=float(m[3])*U[m[2]] if m[3] else np.nan
        br={}
        for p in L[BR:].strip().split(';'):
            q=re.match(r'\s*([A-Za-z0-9+-]+)\s*=\s*([\d.]+(?:e[+-]?\d+)?)(?:\s+([\d.]+))?',p)
            if q: 
                v=q[2].split('e'); dec=len(v[0].split('.')[1]) if '.' in v[0] else 0; ex=10.**int(v[1]) if len(v)>1 else 1
                br[q[1]]=(float(q[2]),(float(q[3])*(1 if '.' in q[3] else 10.**-dec)*ex) if q[3] else np.nan)
        out[(A,z)]=(L[11:16].strip(),t,ut,br,L[BR:].strip())
    return out
n20,n16=le('dados/nubase2020.txt',2020),le('dados/nb2016.txt',2016)
print('lidos',len(n20),len(n16),'| exemplo 191Pb',n20[(191,82)],n16.get((191,82)))
e=pd.read_csv('dados/ground_states.csv',low_memory=False); num=lambda v: pd.to_numeric(v,errors='coerce')
M={'A':'A','B-':'B-','EC+B+':'B+','EC':'EC','SF':'SF','P':'p','N':'n','B-N':'B-n','B-2N':'B-2n','ECP':'B+p','EC+B+P':'B+p','ECA':'B+A','2P':'2p','B-A':'B-A','B+P':'B+p','EC+B+A':'B+A'}
print('nomes de modo na IAEA:',pd.concat([e.decay_1,e.decay_2,e.decay_3]).value_counts().head(25).to_dict())
rows=[]
for r in e.itertuples(index=False):
    d=r._asdict() if hasattr(r,'_asdict') else {}
    k=(int(r.z+r.n),int(r.z)); 
    if k not in n20: continue
    nm,t,ut,br,raw=n20[k]; T=num(r.half_life_sec); uT=num(r.unc_hls)
    if T>0 and t>0: rows.append((nm,'meia-vida',T,uT,t,ut,str(e.loc[0,'z']) and raw[:60]))
    vals=list(r); cols=list(e.columns)
    for i in '123':
        md=str(vals[cols.index('decay_'+i)]).strip(); v=num(vals[cols.index(f'decay_{i}_%')]); uv=num(vals[cols.index('unc_'+i)])
        b=br.get(M.get(md,md))
        if v>0 and b: rows.append((nm,M.get(md,md),v,uv,b[0],b[1],raw[:90]))
t=pd.DataFrame(rows,columns='nome modo iaea u_iaea nubase u_nubase linha'.split()); t['razao']=t.nubase/t.iaea; t.to_csv('results/all_comparisons.csv',index=False)
lg=np.log10(t.razao); print('comparacoes',len(t))
vir=t[(abs(lg)>.7)&(abs(lg-lg.round())<.035)]
pd.set_option('display.width',240,'display.max_colwidth',70)
print('\nCANDIDATOS A VIRGULA\n',vir.to_string(index=False,float_format='%.4g'))
sg=(t.nubase-t.iaea).abs()/np.hypot(t.u_nubase.fillna(0),t.u_iaea.fillna(0)); br=t[(t.modo!='meia-vida')&(abs(lg)>.5)&~t.index.isin(vir.index)]
print('\nOUTROS RAMOS QUE DIFEREM >3x\n',br.to_string(index=False,float_format='%.4g'))
print('\nNUBASE2016 -> 2020 com mudanca de ~10x')
for k,(nm,t2,u2,b2,raw) in n20.items():
    if k in n16:
        _,t1,u1,b1,_r=n16[k]
        L=[('T',t1,t2)]+[(m,b1[m][0],b2[m][0]) for m in b2 if m in b1]
        for m,a,b in L:
            if a>0 and b>0 and abs(np.log10(b/a))>.7: print(nm,m,'%.4g -> %.4g'%(a,b))
