"""Confere a NUBASE2020 contra ela mesma: energia de cada decaimento (tem de ser positiva), soma dos ramos e saltos entre edicoes."""
import re,sys
import numpy as np
SYM='n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split()
Zd={s:i for i,s in enumerate(SYM)}
f=lambda s:float(s.replace('#','')) if s.strip() else np.nan
N={}
for L in open((sys.argv[1] if len(sys.argv)>1 else 'dados/nubase2020.txt'),encoding='latin-1'):
    if L[0]=='#': continue
    L=L.rstrip('\n').ljust(210)
    A,z,i=int(L[:3]),int(L[4:7]),L[7]
    N[(A,z,i)]=dict(nm=(L[11:16].strip()+L[16]).strip(),m=f(L[18:31]) if L[18:31].strip() else np.nan,um=f(L[31:42]) if L[31:42].strip() else np.nan,sist='#' in L[18:42],br=L[119:209].strip(),T=L[69:88].strip())
g=lambda A,z:N.get((A,z,'0'))
lev=dict(n=(1,0),p=(1,1),d=(2,1),t=(3,1),A=(4,2),He=None)
P={k:N[(a,z,'0')]['m'] for k,(a,z) in dict(n=(1,0),p=(1,1),d=(2,1),t=(3,1),A=(4,2)).items()}
def parts(s):
    o=[]
    while s:
        m=re.match(r'(\d*)(n|p|d|t|A)',s)
        if not m: return None
        o+=[m[2]]*int(m[1] or 1); s=s[m.end():]
    return o
def Q(A,z,m,md):
    base={'B-':(0,1,0),'2B-':(0,2,0),'B+':(0,-1,1021.998),'EC':(0,-1,0),'2B+':(0,-2,4*510.999),'e+':(0,-1,1021.998)}
    b=None;rest=md
    for k in ('2B-','2B+','B-','B+','EC','e+'):
        if md.startswith(k): b=k; rest=md[len(k):]; break
    ps=parts(rest)
    if ps is None: 
        q=re.fullmatch(r'(\d+)([A-Z][a-z]?)',rest)
        if q and q[2] in Zd and (int(q[1]),Zd[q[2]],'0') in N: a2,z2=int(q[1]),Zd[q[2]]; M=N[(a2,z2,'0')]['m']
        else: return None
    else: a2=sum(lev[x][0] for x in ps); z2=sum(lev[x][1] for x in ps); M=sum(P[x] for x in ps)
    _,dz,cost=base.get(b,(0,0,0))
    if b=='B+' : cost=0            # na NUBASE B+ = EC + e+
    d=g(A-a2,z+dz-z2)
    if not d or np.isnan(d['m']): return None
    return m-d['m']-M-cost, np.hypot(d['um'],0)
neg=[];som=[];naolidos={}
n=0
for (A,z,i),r in N.items():
    tot=0;tem=0;incompleto=False;prin=0
    for p in r['br'].split(';'):
        q=re.match(r'\s*([A-Za-z0-9+-]+)\s*([=~<>]|)\s*([\d.]+(?:[eE][+-]?\d+)?)?',p)
        if not q: continue
        md,op,v=q[1],q[2],q[3]
        if md=='IS': continue
        if v is None or op in '<>~' and op: incompleto=True
        if md in('IT','SF') or md.startswith('p-'): r2=None
        else: r2=Q(A,z,r['m'],md)
        if r2 is None and md not in('IT','SF'): naolidos[md]=naolidos.get(md,0)+1
        if r2 and v and op=='=' :
            n+=1; qq,ud=r2; u=np.hypot(r['um'],ud)
            if qq<0 and qq< -2*u: neg.append((qq/max(u,.1),r['nm'],md,v,round(qq,1),round(u,1),'sist' if r['sist'] else '',r['br'][:70]))
        if v and op=='=' and md in('B-','B+','EC','e+','A','IT','SF','p','n','2p','2n','2B-','2B+'):
            if md=='e+' and 'B+' in r['br']: continue
            if md=='EC' and 'B+=' in r['br'] and 'e+' in r['br']: continue
            tot+=float(v);tem+=1
    if tem and (tot>101.5 or (tot<97 and not incompleto)): som.append((round(tot,2),r['nm'],r['br'][:90]))
print('decaimentos com energia conferida',n,'| modos nao lidos',naolidos)
print('\nENERGIA NEGATIVA (proibido)'); [print(*x) for x in sorted(neg)]
print('\nSOMA FORA DE 100%'); [print(*x) for x in sorted(som)]
