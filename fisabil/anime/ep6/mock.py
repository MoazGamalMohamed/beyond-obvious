# mock.py out.json : a stand-in timeline from the text alone, so the shots can be tried before the voices exist
import json,sys,random
random.seed(4);J=json.load(open('/home/user/anim/ep6/full.json'))['lines'];t=.55;L=[]
SC=json.load(open('/home/user/anim/ep6/full.json'))['scene'];GAP={13:2.6,39:3.6,58:3.0,61:2.6,69:3.0,75:4.6,121:1.8,132:2.6}
for i,w,tts,show,_ in J:
    t+=GAP.get(i,.36+(.35 if i and SC[i]!=SC[i-1] else 0));W=[];s=t
    for k in show.split(): d=.09+.075*len(k);W.append([round(t,3),round(t+d,3)]);t+=d+.02+(.28 if k[-1] in '،؟!.:' else 0)
    t=W[-1][1]+.08;L.append(dict(i=i,who=w,show=show,t0=round(s,3),t1=round(t,3),words=W))
end=t+4.2;n=int(end*24)+3;env={k:[0]*n for k in 'YTFJH'};vis={k:[0]*n for k in 'YTFJH'}
for l in L:
    for f in range(int(l['t0']*24),int(l['t1']*24)): env[l['who']][f]=round(random.random(),2);vis[l['who']][f]=round(random.random(),2)
json.dump(dict(end=end,lines=L,env=env,vis=vis,mus0=0),open(sys.argv[1],'w'),ensure_ascii=False);print(end)
