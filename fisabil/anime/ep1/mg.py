import json,sys,re
d=json.load(open(sys.argv[1])); pat=re.compile(sys.argv[2])
for k,v in d.items():
    o=[]
    for w in v:
        if pat.search(w[0]): o.append(w[1]+':'+'/'.join(f'{a[0]}{a[1]}' for a in (w[2],w[4])))
    if o: print(k.split('/')[-2],k.split(':')[-1],' '.join(o))
