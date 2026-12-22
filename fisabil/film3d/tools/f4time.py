"""plans for the 15 scenes: 1 s in, .51 s between lines, longer where the picture needs a beat."""
import json,sys
b=json.load(open('/tmp/film/F4W/best.json'));I=json.load(open('/home/user/beyond-obvious/fisabil/film3d/jobs/F4/index.json'))
sc=[];[sc.append(x[1]) for x in I if x[1] not in sc]
X={int(k):{int(a):b for a,b in v.items()} for k,v in json.load(open('/home/user/beyond-obvious/fisabil/film3d/jobs/F4/gaps.json')).items()}
for n,s in enumerate(sc,1):
    ids=[i for i,x in enumerate(I) if x[1]==s];q=[["gap",.8]]
    for j,i in enumerate(ids): q+=[["l",i,b[str(i)]],["gap",X.get(n,{}).get(j,.51) if j<len(ids)-1 else (2.5 if n==15 else 1.6)]]
    json.dump({"seq":q},open(f'/tmp/film/I{n:02d}/plan.json','w'))
