import json,math
J=json.load(open('s1.json'))['lines'];t=2.6;L=[];
for i,w,tts,sh,_ in J:
    ws=sh.split();d=.33*len(ws)+.35;L.append(dict(i=i,who=w,show=sh,t0=t,t1=t+d,words=[[t+k*d/len(ws),t+(k+1)*d/len(ws)] for k in range(len(ws))]));t+=d+.3
e=t+2.6;n=int(e*24)+3;env={k:[0]*n for k in 'YNT'};vis={k:[.5]*n for k in 'YNT'}
for l in L:
    for f in range(int(l['t0']*24),int(l['t1']*24)): env[l['who']][f]=.5+.5*math.sin(f*1.3);vis[l['who']][f]=(f*.37)%1
json.dump(dict(end=e,lines=L,env=env,vis=vis),open('tlf.json','w'),ensure_ascii=False)
