"""NUBASE2016 -> 2020: modos que mudaram de nome ou sumiram, e meias-vidas que saltaram (todos os estados)."""
import re,math
U=dict(ys=1e-24,zs=1e-21,**{'as':1e-18},fs=1e-15,ps=1e-12,ns=1e-9,us=1e-6,ms=1e-3,s=1,m=60,h=3600,d=86400,y=3.15576e7,ky=3.15576e10,My=3.15576e13,Gy=3.15576e16,Ty=3.15576e19,Py=3.15576e22,Ey=3.15576e25,Zy=3.15576e28,Yy=3.15576e31)
def le(f,T,B):
    o={}
    for L in open(f,encoding='latin-1'):
        if L[0]=='#' or len(L)<70: continue
        m=re.match(r'\s*([\d.]+)#?\s*([a-zA-Z]{1,2})\s',L[T:T+12]); t=float(m[1])*U[m[2]] if m and m[2] in U and '#' not in L[T:T+10] else None
        br={a:float(b) for a,b in re.findall(r'(?:^|;)\s*([A-Za-z0-9+-]+)\s*=\s*([\d.]+(?:e[+-]?\d+)?)',L[B:].strip())}
        o[(L[:3],L[4:8],L[11:17].strip())]=(t,br,L[B:].strip()[:80],L[T:T+18].strip())
    return o
a=le('dados/nb2016.txt',60,110); b=le('dados/nubase2020.txt',69,119)
print(len(a),len(b),len(set(a)&set(b)))
P={'EC','B+','B-','A','p','n','SF','IT','2p','2n','e+'}
print('\nMODO QUE TROCOU'); 
for k in sorted(set(a)&set(b)):
    x,y=a[k][1],b[k][1]
    for m in x:
        if m in P and x[m]>=1 and m not in y and not re.search(r'(^|;)'+re.escape(m)+r'\s*[~<> ?]',b[k][2]): 
            if m in('EC','B+') and ('B+' in y or 'EC' in y) and not('B-' in x and 'B-' not in y): continue
            print(k[2],'|',a[k][2],'->',b[k][2])
            break
print('\nMEIA-VIDA MUDOU > 8x')
for k in sorted(set(a)&set(b)):
    t,u=a[k][0],b[k][0]
    if t and u and abs(math.log10(u/t))>.9: print(k[2],a[k][3],'->',b[k][3],'| %.3g x'%(u/t))
