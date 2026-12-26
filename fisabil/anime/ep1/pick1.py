# pick1.py N LINE TAKES : prints the take whose worst strict finding is mildest (takes without any finding first)
import sys,subprocess,re
n,l,t=sys.argv[1:4];b=[]
for k in t.split(','):
    o=subprocess.run(['python3','/tmp/strict.py',n,k],capture_output=True,text=True).stdout;v=[float(m[1]) for x in o.split('\n') if (m:=re.match(r'(-?[\d.]+) \| '+l+r' ',x))]
    b.append((v[0] if v else 9,k))
print(max(b)[1],file=sys.stdout);print(b,file=sys.stderr)
