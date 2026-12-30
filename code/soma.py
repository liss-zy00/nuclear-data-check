import re,numpy as np
for f,B in (('dados/nubase2020.txt',119),):
    for L in open(f,encoding='latin-1'):
        if L[0]=='#' or len(L)<B: continue
        raw=L[B:].strip(); 
        if 'IS=' in raw[:3]: raw=';'.join(raw.split(';')[1:])
        s=0;lim=False;su=0;main={}
        for p in raw.split(';'):
            if re.search(r'[?<>~#]',p): lim=True; continue
            q=re.match(r'\s*(B-|B\+|EC|e\+|A|SF|IT|p|n|2p|2n|2B-|2B\+)=([\d.]+(?:e[+-]?\d+)?)(?: ([\d.]+))?$',p.strip())
            if q: main[q[1]]=float(q[2]); d=len(q[2].split('.')[1]) if '.' in q[2] and 'e' not in q[2] else 0; su+=(float(q[3])*(1 if '.' in q[3] else 10.**-d)) if q[3] else 0
        if 'B+' in main: main.pop('EC',0); main.pop('e+',0)
        s=sum(main.values())
        if main and ((not lim and abs(s-100)>max(1.5,2*su)) or s>100+max(1.5,2*su)): print(L[:8],L[11:17].strip(),'soma',round(s,3),'|',raw)
