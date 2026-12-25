# redraw.py PREFIX LETTER FILM(F4) CAP [skip=scene.shot,...]; EXTRA="scene.shot ..." adds shots without a grip : one run that draws again only the shots named in grips.json
import json,re,sys,math,glob,os
pre,let,film,cap=sys.argv[1:5]; skip=set(sys.argv[5].split(',')) if len(sys.argv)>5 else set()
R='/home/user/beyond-obvious/fisabil/film3d/'; G=json.load(open('/home/user/film3d/grips.json')); base={j['code']:j for j in json.load(open(R+f'jobs/{film}/render_list.json'))}; J=[]; out=[]
for k in sorted(set(G)|set(os.environ.get('EXTRA','').split())):
    sc,sh=k.split('.'); m=re.match(r'f%s(\d\d)_'%pre,sc)
    if not m or k in skip: continue
    code=let+m[1]; L=json.load(open(f'/tmp/film/{code}/final/timeline.json'))
    class T:pass
    T.k=L.get('knocks',[]);T.dur=L['end'];T.lines=L['lines'];T.w=staticmethod(lambda i,k=0:L['lines'][i]['words'][k]['t0']);T.we=staticmethod(lambda i,k=-1:L['lines'][i]['words'][k]['t1'])
    s=open('/home/user/film3d/'+sc+'.py').read();b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')];ns={'live':lambda f:f}
    for q in re.findall(r'live\((\w+)\)',b): ns[q]=q
    exec(b,ns);Q=ns['shots'](T);t=[x['t0'] for x in Q]+[T.dur]
    for i,x in enumerate(Q):
        if x['f']==sh:
            a=max(0,math.ceil(t[i]*24-1e-6*24)); z=min(math.ceil(t[i+1]*24-2.4e-5),base[code]['frames'])
            J.append({**base[code],"from":a,"to":z,"shards":max(1,round((z-a)/60))}); out.append((code,sh,a,z))
json.dump({"cap":int(cap),"jobs":J},open('/tmp/hh/redraw.json','w')); json.dump(out,open(f'/tmp/hh/redraw_{film}.json','w'))
print(len(J),'shots',sum(z-a for *_,a,z in out),'frames',sum(j['shards'] for j in J),'shards')
