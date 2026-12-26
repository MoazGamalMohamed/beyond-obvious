"""shotfr.py scene.py:CODE .. : first and last frame of every shot"""
import json,sys,re
for a in sys.argv[1:]:
    f,c=a.split(':');L=json.load(open(f'/tmp/film/{c}/final/timeline.json'));s=open('/home/user/film3d/'+f).read()
    class T:
        k=L['knocks'];dur=L['end']
        w=staticmethod(lambda i,k=0:L['lines'][i]['words'][k]['t0']);we=staticmethod(lambda i,k=-1:L['lines'][i]['words'][k]['t1'])
    b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')];ns={'live':lambda f:f}
    for n in re.findall(r'live\((\w+)\)',b): ns[n]=n
    exec(b,ns);S=ns['shots'](T);t=[x['t0'] for x in S]+[T.dur]
    print(c,' '.join('%s %d:%d'%(x['f'],round(p*24),round(q*24)) for x,p,q in zip(S,t,t[1:])))
