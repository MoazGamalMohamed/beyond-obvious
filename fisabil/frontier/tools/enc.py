# enc.py RN  -> writes /tmp/w/encN.sh (stretches cut at scene starts, 3 side by side) and prints the names for join4
import json,math,sys
n=sys.argv[1];d=json.load(open(f'/tmp/w/r{n}/timeline.json'));S=d if isinstance(d,list) else d.get('shots') or d['S']
st=[math.ceil(s['a']*30-1e-6) for s in S];tot=int(sys.argv[2]);st[0]=0;seg=[];a=0
for i,x in enumerate(st[1:]+[tot]):
    nx=(st[2:]+[tot,tot])[i]
    if x==tot or nx-a>640: seg.append((a,x-a)); a=x
seg=[s for s in seg if s[1]>0];nm='ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:len(seg)];J=[[],[],[]]
for q,(f,c) in sorted(zip(nm,seg),key=lambda z:-z[1][1]): min(J,key=lambda j:sum(k[2] for k in j)).append((q,f,c))
o=f'cd /tmp/w; mkdir -p out/fr{n}; rm -f /tmp/w/out/fr{n}/seg_*.log\n'+''.join('( '+'; '.join(f'bash tools/seg4.sh fr{n} {q} {f} {c}' for q,f,c in j)+' ) &\n' for j in J)+'wait\n'
open(f'/tmp/w/enc{n}.sh','w').write(o);print(' '.join(nm),sum(c for _,c in seg),[c for _,c in seg])
