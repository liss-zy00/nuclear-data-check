import sys,re,pypdf
f,pad,w=sys.argv[1],sys.argv[2],int(sys.argv[3])
for i,p in enumerate(pypdf.PdfReader(f).pages):
    t=p.extract_text() or ''
    for m in re.finditer(pad,t): print(f'-- {f} p{i+1}:',t[max(0,m.start()-w):m.end()+w].replace('\n',' | '))
