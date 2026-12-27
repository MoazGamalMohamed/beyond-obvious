# fake.py OUT : stand-in timeline in playing order with the real pauses (picks.json) and real lengths where a take exists
import json,sys,random,os,soundfile as sf
random.seed(4);H='/home/user/anim/ep2/';J=json.load(open(H+'full.json'));pk=json.load(open(H+'picks.json'));t=pk['lead'];L=[]
for i in J['order']:
    _,w,tts,show,_n=J['lines'][i];t+=pk['gap'].get(str(i),pk['g']);p=f"{H}w{pk['take'].get(str(i),0)}/raw_{i:02d}.wav";s=t;W=[];ks=show.split();q=[.09+.075*len(k)+(.28 if k[-1] in '،؟!.:' and n<len(ks)-1 else 0) for n,k in enumerate(ks)]
    d=sf.info(p).duration if os.path.exists(p) else sum(q)+.1;z=d/sum(q)
    for a,k in zip(q,ks): W.append([round(t,3),round(t+a*z-.02,3)]);t+=a*z
    t=s+d;L.append(dict(i=i,who=w,show=show,t0=round(s,3),t1=round(t,3),words=W))
end=t+pk['tail'];n=int(end*24)+3;env={k:[0]*n for k in 'YTARN'};vis={k:[0]*n for k in 'YTARN'}
for l in L:
    for f in range(int(l['t0']*24),int(l['t1']*24)): env[l['who']][f]=round(random.random(),2);vis[l['who']][f]=round(random.random(),2)
L.sort(key=lambda l:l['i']);json.dump(dict(end=end,lines=L,env=env,vis=vis,mus0=0),open(sys.argv[1],'w'),ensure_ascii=False);print('film',round(end/60,2),'min')
