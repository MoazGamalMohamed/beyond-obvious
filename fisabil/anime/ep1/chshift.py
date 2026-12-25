# chshift.py OLD_TL NEW_TL PUBLISH.txt [OFF] : moves the chapter times (lines "m:ss title") by what the lines moved
import json,sys,re
o,n=[{l['i']:l for l in json.load(open(a))['lines']} for a in sys.argv[1:3]];p=sys.argv[3];off=float(sys.argv[4]) if len(sys.argv)>4 else 0
O=sorted((l['t0']+off,l['i']) for l in o.values());out=[];c=0
for s in open(p,encoding='utf8').read().split('\n'):
    m=re.match(r'^(\d+):(\d\d) (.+)$',s)
    if m and (int(m[1]),int(m[2]))!=(0,0):
        t=int(m[1])*60+int(m[2]);i=[i for a,i in O if a<=t+1.2]
        d=n[i[-1]]['t0']-o[i[-1]]['t0'] if i else 0;q=t+round(d)
        if q!=t: c+=1;s=f'{q//60}:{q%60:02d} {m[3]}'
    out.append(s)
open(p,'w',encoding='utf8').write('\n'.join(out));print('chapters moved',c)
