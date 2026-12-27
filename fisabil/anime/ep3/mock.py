# mock.py out.json : a stand-in timeline from the text alone, so the shots can be tried before the voices exist
import json,sys,random
random.seed(4);D=json.load(open('/home/user/anim/ep3/full.json'));J=[D['lines'][i] for i in D['order']];t=.55;L=[]
SC=json.load(open('/home/user/anim/ep3/full.json'))['scene'];GAP={15:2.6,16:.7,83:1.6};PV=None
for i,w,tts,show,_ in J:
    t+=GAP.get(i,.36+(.35 if PV is not None and SC[i]!=SC[PV] else 0));PV=i;W=[];s=t
    for k in show.split(): d=.09+.075*len(k);W.append([round(t,3),round(t+d,3)]);t+=d+.02+(.28 if k[-1] in '،؟!.:' else 0)
    t=W[-1][1]+.08;L.append(dict(i=i,who=w,show=show,t0=round(s,3),t1=round(t,3),words=W))
L.sort(key=lambda l:l['i']);end=t+4.2;n=int(end*24)+3;env={k:[0]*n for k in 'YTK'};vis={k:[0]*n for k in 'YTK'}
for l in L:
    for f in range(int(l['t0']*24),int(l['t1']*24)): env[l['who']][f]=round(random.random(),2);vis[l['who']][f]=round(random.random(),2)
json.dump(dict(end=end,lines=L,env=env,vis=vis,mus0=0),open(sys.argv[1],'w'),ensure_ascii=False);print(end)
