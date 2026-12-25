import os,re,sys
n=sorted({int(re.findall(r'\d+',f)[-1]) for f in os.listdir(sys.argv[1]) if f.startswith('c_')})
r=[];s=p=n[0]
for x in n[1:]+[10**9]:
    if x-p>2: r.append((s,p)); s=x
    p=x
print(len(n),r)
