"""rw.py SET FILE.json : {id: [spoken, shown]} reworded lines (same number of words) -> SET.py, SET.json; notes them in rw.json so that only takes >= 4 count, and puts them first in the queue"""
import re,sys,json,subprocess,os
S,N=sys.argv[1],json.load(open(sys.argv[2]));p=f'L/{S}.py';s=open(p).read()
for i,(a,b) in N.items():
    m=re.search(r"\(%s,'(.)','([^']*)','([^']*)'"%i,s);assert os.environ.get('FREE') or len(m[3].split())==len(b.split())==len(a.split()),(i,m[3],b);s=s.replace(m[0],f"({i},'{m[1]}','{a}','{b}'")
open(p,'w').write(s);r=json.load(open('L/rw.json')) if os.path.exists('L/rw.json') else {};r[S]=sorted({*r.get(S,[]),*map(int,N)});json.dump(r,open('L/rw.json','w'))
print(subprocess.run(['python3','L/mk.py',S],capture_output=True,text=True));q=open('L/queue').read();open('L/queue','w').write(f"{S} 4,5,6 {','.join(N)}\n"+q)
