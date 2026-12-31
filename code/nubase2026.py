"""NUBASE2026: beta-delayed neutron branches with no energy to happen, and 2020 upper limits that became values."""
import re
def read(f):
    o={}
    for L in open(f,encoding='latin-1'):
        if L[0]=='#' or len(L)<119: continue
        m=L[18:31].replace('#','').strip()
        o[(int(L[:3]),int(L[4:7]),L[7])]=(L[11:18].replace(' ',''),float(m) if m else None,L[119:].strip())
    return o
def branches(s):
    r={}
    for p in s.split(';'):
        m=re.match(r'\s*([\w+-]+)\s*([=<])\s*([\d.]+(?:e[+-]?\d+)?)',p)
        if m: r[m[1]]=(m[2],float(m[3]),p)
    return r
old,new=read('dados/nubase2020.txt'),read('dados/nubase2026.txt')
print('closed channels, Q(B-n) in keV')
for (A,Z,i),(nm,M,s) in new.items():
    b=branches(s).get('B-n'); d=new.get((A-1,Z+1,'0'))
    if b and b[0]=='=' and M is not None and d and d[1] is not None:
        q=M-d[1]-new[(1,0,'0')][1]
        if q<0: print(' ',nm,b[2],round(q))
n=h=0
for k,(nm,_,s) in new.items():
    o=branches(old[k][2]) if k in old else {}
    for md,(op,v,p) in branches(s).items():
        if op=='=' and md in o and o[md][0]=='<':
            n+=1; half=abs(v/o[md][1]-.5)<.06; h+=half
            print(' ',nm,o[md][2],'->',p)
print(n,'limits became values;',h,'of them are half the old limit')
