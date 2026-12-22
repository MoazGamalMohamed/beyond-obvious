"""plans for the 14 scenes: 1 s in, .51 s between lines, longer where the picture needs a beat."""
import json,sys
b=json.load(open('/tmp/film/F2W/best.json'));I=json.load(open('/home/user/beyond-obvious/fisabil/film3d/jobs/F2/index.json'))
sc=[];[sc.append(x[1]) for x in I if x[1] not in sc]
X={2:{5:1.2,8:.8},3:{7:1.2,14:.7},4:{1:.9},5:{3:.9,7:.7},6:{8:.9,5:.7},7:{0:.8},8:{4:1.0,12:.7},9:{8:.9,14:.8},10:{1:.9,6:.8,11:.9},11:{3:.8,9:.9,11:.9,15:1.0},12:{2:.9,9:1.3,11:.8,12:.9},13:{0:.8,3:.8,1:.7},14:{4:1.2,6:1.2,7:.9}}
for n,s in enumerate(sc,1):
    ids=[i for i,x in enumerate(I) if x[1]==s];q=[["gap",.8]]
    for j,i in enumerate(ids): q+=[["l",i,b[str(i)]],["gap",X.get(n,{}).get(j,.51) if j<len(ids)-1 else 1.6]]
    json.dump({"seq":q},open(f'/tmp/film/G{n:02d}/plan.json','w'))
