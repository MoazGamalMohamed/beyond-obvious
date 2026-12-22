"""plans for the 15 scenes: 1 s in, .51 s between lines, longer where the picture needs a beat."""
import json,sys
b=json.load(open('/tmp/film/F3W/best.json'));I=json.load(open('/home/user/beyond-obvious/fisabil/film3d/jobs/F3/index.json'))
sc=[];[sc.append(x[1]) for x in I if x[1] not in sc]
X={1:{3:.8,7:1.7},2:{1:.7},3:{0:1.3,1:.7},4:{1:1.2,7:.6},5:{0:.9,4:.95,5:.7,6:1.0},6:{2:.7,7:.7},7:{2:1.0,5:.8},8:{4:.7},9:{1:.6,10:.7,12:.9},10:{3:1.4,5:.8,8:.8},11:{0:.7,6:.7,7:.9,9:.8},12:{3:1.1,4:.8,10:.7,11:.8},13:{2:1.3,4:.6,7:.9},14:{0:.8,2:1.2,4:.7,5:1.3,7:1.2,8:1.0,9:.9},15:{0:.6,2:1.0,3:.9,4:1.1,6:.7,7:.7}}
for n,s in enumerate(sc,1):
    ids=[i for i,x in enumerate(I) if x[1]==s];q=[["gap",.8]]
    for j,i in enumerate(ids): q+=[["l",i,b[str(i)]],["gap",X.get(n,{}).get(j,.51) if j<len(ids)-1 else (2.5 if n==15 else 1.6)]]
    json.dump({"seq":q},open(f'/tmp/film/H{n:02d}/plan.json','w'))
