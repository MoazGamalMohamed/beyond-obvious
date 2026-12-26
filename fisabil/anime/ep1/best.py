# best.py N : chosen takes (last line of /tmp/chN.txt) against strict.py; prints lines whose chosen take is below -2 and what the other takes give
import sys,re,subprocess,ast
n=sys.argv[1];D=ast.literal_eval(open(f'/tmp/ch{n}.txt').read().strip().split('\n')[-1]);T=sorted(D)
S={}
for k in T:
    for l in subprocess.run(['python3','/tmp/strict.py',n,str(k)],capture_output=True,text=True).stdout.split('\n'):
        m=re.match(r'(-?[\d.]+) \| (\d+) (\w) \| (.*?) \| (.*)',l)
        if m: S[(int(m[2]),k)]=(float(m[1]),m[3],m[5],m[4])
import os
have=lambda i,k: os.path.exists(f'/home/user/anim/voice/ep{n}b/v/{i:03d}_{k}.wav')
sel={i:k for k in T for i in D[k]};out=[]
for i,k in sorted(sel.items()):
    a=S.get((i,k),(0,'','',''))[0]
    alt={q:S.get((i,q),(0,))[0] for q in T if q!=k and have(i,q)}
    if a<-2 or any(v>a+1.5 for v in alt.values()):
        print(i,S[(i,k)][1],'take',k,a,'others',alt,'|',S[(i,k)][3][:60],'|',S[(i,k)][2][:90])
