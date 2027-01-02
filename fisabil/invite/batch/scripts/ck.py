"""ck.py SET [MAX] : best take of every line (a reworded line counts only its takes >= 4) -> L/SET/pick.json; lecture lines -> L/SET/ln (trim, level, word times), clock tl1NN.json, mix1NN.json, voices fin1NN/"""
import json,os,re,subprocess as sp,sys,glob
S=sys.argv[1];D=f'L/{S}';J=json.load(open(f'L/{S}.json'))['lines'];RW={'e106_111':[703,804,909,1002],'e112_117':[1201,1210,1304,1403,1404,1506,1602,1701,1703]}
try: [RW.__setitem__(k,sorted({*RW.get(k,[]),*v})) for k,v in json.load(open("L/rw.json")).items()] #(json.load(open('L/rw.json')))
except FileNotFoundError: pass
b={}
for f in sorted(glob.glob(D+'/best_*/best.json')):
    for k,v in json.load(open(f)).items():
        t=int(re.search(r'_(\d+)\.wav',v[0])[1])
        if int(k) in RW.get(S,[]) and t<4: continue
        if k not in b or v[1]<b[k][1]: b[k]=v
miss=[l[0] for l in J if str(l[0]) not in b];print('missing',miss);print('weak',sorted([(k,v[1]) for k,v in b.items() if v[1]>4],key=lambda x:-x[1]))
lec=[l for l in J if l[1]=='L' and str(l[0]) in b];json.dump({'lines':lec},open(D+'/lec.json','w'),ensure_ascii=False);json.dump({k:os.path.abspath(v[0]) for k,v in b.items()},open(D+'/pick.json','w'))
e=dict(os.environ,HOWPUZZLE='/home/user/src_0bsr3w/fisabil/papers/engine/voice',HF_HUB_OFFLINE='1',TH=os.environ.get('TH','2'))
r=sp.run(['/tmp/w/vv/bin/python','/home/user/src_0bsr3w/fisabil/papers/engine/lines.py',D+'/lec.json',D+'/pick.json',D+'/ln'],env=e,capture_output=True,text=True);print(r.stdout[-1500:],r.stderr[-800:] if r.returncode else '')
R=json.load(open(D+'/ln/lines.json'));V=1.12;N={}
for l in lec: N.setdefault(l[0]//100,[]).append(l)
full={}
for l in J: full.setdefault(l[0]//100,[]).append(l[0])
for n,LL in N.items():
    if len(LL)<len(full[n]): print('skip',n,'missing lines');continue
    o=f'fin1{n:02d}';os.makedirs(o,exist_ok=True);t=.1;L={}
    for l in LL:
        i=l[0];r=R[str(i)];assert len(r['w'])==len(l[3].split())
        sp.run(['ffmpeg','-v','error','-y','-i',f'{D}/ln/{i}.wav','-af',f'atempo={V}','-ar','48000',f'{o}/{i}.wav'],check=True)
        d=r['d']/V;L[i]=dict(s=round(t,3),e=round(t+d,3),show=l[3],who='L',w=[[round(t+a/V,3),round(t+c/V,3)] for a,c in r['w']]);t+=d+.2
    dur=round(t-.2+.65,2);json.dump(dict(lines=L,dur=dur),open(f'tl1{n:02d}.json','w'),ensure_ascii=False)
    json.dump(dict(end=dur,lines=[dict(i=i,who='L',show=l['show'],t0=l['s'],t1=l['e'],words=l['w']) for i,l in L.items()]),open(f'mix1{n:02d}.json','w'),ensure_ascii=False);print('clock',100+n,dur)
