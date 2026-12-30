"""Planta erros conhecidos e ve se coerencia.py os acusa."""
import re,runpy,io,contextlib
src=open('code/coerencia.py',encoding='utf-8').read()
raw=open('dados/nubase2020.txt',encoding='latin-1').read()
def roda(txt):
    open('dados/_plantado.txt','w',encoding='latin-1').write(txt)
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(compile(src.replace('dados/nubase2020.txt','dados/_plantado.txt'),'x','exec'),{'__name__':'x'})
    return b.getvalue()
for alvo,de,para in [('164Ho','B+=39 1','B-=39 1'),('208Pb','IS=52.4','A=0.5'),('60Co','B-=100','A=100'),('56Fe','IS=','B-=')]:
    L=[l for l in raw.split('\n') if l[11:17].strip()==alvo][0]; print(alvo,'linha:',L[119:].strip()[:50])
    N=L[:119]+L[119:].replace(de,para,1); o=roda(raw.replace(L,N)); e=o.split('ENERGIA')[1].split('SOMA')[0]
    print('   plantado',N[119:].strip()[:40],'-> acusado:',alvo in e, [x for x in e.split('\n') if alvo in x][:1])
