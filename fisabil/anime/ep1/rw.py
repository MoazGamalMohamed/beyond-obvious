# rw.py N 'LINE|spoken|shown' ... : rewords lines of film N in full.json and script.txt (same number of words)
import json,sys
n=sys.argv[1];p=f'/home/user/anim/ep{n}/full.json';J=json.load(open(p));s=open(f'/home/user/anim/ep{n}/script.txt').read()
for a in sys.argv[2:]:
    i,t,c=a.split('|');l=next(x for x in J['lines'] if x[0]==int(i))
    if len(t.split())!=len(l[2].split()) or len(t.split())!=len(c.split()): print('WORDS',i,len(l[2].split()),len(t.split()),len(c.split()))
    k=s.count(l[2]);s=s.replace(l[2],t).replace(l[3],c);print(i,'script',k,'|',l[3],'->',c);l[2]=t;l[3]=c
json.dump(J,open(p,'w'),ensure_ascii=False,indent=0);open(f'/home/user/anim/ep{n}/script.txt','w').write(s)
