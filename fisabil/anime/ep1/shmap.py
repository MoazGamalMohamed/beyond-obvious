import re,sys
N=sys.argv[1]; S='/home/user/anim/src/'; want=[int(x) for x in sys.argv[2:]]
c={}
for f in 'abcd':
    s=open(S+f'c{N}{f}.js').read()
    ms=list(re.finditer(r'^  (sh|two|cuts)\((\d+),',s,re.M))
    for m in ms:
        n=int(m.group(2)); k=m.group(1)
        if k=='cuts':
            q=re.match(r'\s*\[([^\]]*)\]',s[m.end():]); c[n]=c.get(n,0)+len(q.group(1).split(','))+1
        else: c[n]=c.get(n,0)+(1 if k=='sh' else 2)
if 11 in c and N!='x': c[11]+=1
i=0
for n in sorted(c):
    if n in want or not want: print(n,list(range(i,i+c[n])),end='  ')
    i+=c[n]
print()
