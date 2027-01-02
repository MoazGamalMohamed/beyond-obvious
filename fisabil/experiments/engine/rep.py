# rep.py FILE : reads pairs old ===> new (separated by lines of ====) from stdin; every old text must be there
import sys
p=sys.argv[1]; s=open(p).read()
for q in sys.stdin.read().strip('\n').split('\n====\n'):
    a,b=q.split(' ===> '); assert a in s,a[:80]; s=s.replace(a,b)
open(p,'w').write(s)
