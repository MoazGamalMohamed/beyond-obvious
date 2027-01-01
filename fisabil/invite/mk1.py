import json,os,subprocess
V=1.12;os.makedirs('fin1',exist_ok=True)
R=json.load(open('lines1/lines.json'));F={str(l[0]):l for l in json.load(open('full.json'))['lines']};t=.1;L={};G={'104':.35,'110':.3,'111':.3}
for i in sorted(k for k in R if k[0]=='1'):
    r=R[i];assert len(r['w'])==len(F[i][3].split()),i
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'lines1/{i}.wav','-af',f'atempo={V}','-ar','48000',f'fin1/{i}.wav'],check=True);r=dict(d=r['d']/V,w=[[a/V,b/V] for a,b in r['w']])
    L[i]=dict(s=round(t,3),e=round(t+r['d'],3),show=F[i][3],who='L',w=[[round(t+a,3),round(t+b,3)] for a,b in r['w']]);t+=r['d']+G.get(i,.2)
dur=round(t-.2+.65,2);json.dump(dict(lines=L,dur=dur),open('tl1.json','w'),ensure_ascii=False)
json.dump(dict(end=dur,lines=[dict(i=int(i),who='L',show=l['show'],t0=l['s'],t1=l['e'],words=l['w']) for i,l in L.items()]),open('mix1.json','w'),ensure_ascii=False);print(dur,[(i,l['s'],round(l['e']-l['s'],2)) for i,l in L.items()])
