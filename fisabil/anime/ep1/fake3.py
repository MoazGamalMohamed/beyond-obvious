# fake timeline with the lines in playing order, real lengths where a take exists
import json,math,os
import soundfile as sf
d=json.load(open('full.json'));L=[];t=.5;SC=d['scene']
for n,i in enumerate(d['order']):
    _,w,tts,sh,_n=d['lines'][i];ws=sh.split();D=None
    for wp in ('wf1','wf0'):
        p=f'{wp}/raw_{i:02d}.wav'
        if os.path.exists(p): D=sf.info(p).duration;break
    D=D or .42*len(ws)+.5
    if n and SC[i]!=SC[d['order'][n-1]]: t+=.4
    tot=sum(len(x)+1 for x in ws);c=0;W=[]
    for x in ws: W.append([round(t+c/tot*D,3),round(t+(c+len(x)+1)/tot*D,3)]);c+=len(x)+1
    L.append(dict(i=i,who=w,show=sh,t0=round(t,3),t1=round(t+D,3),words=W));t+=D+.28
e=t+8;n=int(e*24)+3;env={k:[0]*n for k in 'YNT'};vis={k:[.5]*n for k in 'YNT'}
for l in L:
    for f in range(int(l['t0']*24),int(l['t1']*24)): env[l['who']][f]=.5+.5*math.sin(f*1.3);vis[l['who']][f]=(f*.37)%1
L.sort(key=lambda l:l['i']);json.dump(dict(end=e,lines=L,env=env,vis=vis),open('tlf3.json','w'),ensure_ascii=False);print(e/60,'min')
