"""fit.py CODE line.. : swap in the now clean takes without moving anything else in the scene (the gaps take up the difference)"""
import json,sys,soundfile as sf
c=sys.argv[1];D='/tmp/film/'+c;P=json.load(open(D+'/plan.json'))['seq'];T={l['i']:l for l in json.load(open(D+'/final/timeline.json'))['lines']};best=json.load(open('/tmp/film/F1W/best.json'))
for i in map(int,sys.argv[2:]):
    n=next(k for k,s in enumerate(P) if s[0]=='l' and s[1]==i);old=T[i]['t1']-T[i]['t0'];x=sf.info(f"/tmp/film/F1W/t_{best[str(i)]}/line_{i:02d}.wav").duration
    P[n][2]=best[str(i)];d=old-x;after=P[n+1][1]+d
    if P[n+1][0]!='gap': sys.exit('no gap after')
    if after<.12 and P[n-1][0]=='gap': P[n-1][1]-=.12-after;after=.12
    P[n+1][1]=round(after,3);print(i,'was',round(old,2),'now',round(x,2),'before',round(P[n-1][1],2),'after',round(after,2))
json.dump({"seq":P},open(D+'/plan.json','w'))
