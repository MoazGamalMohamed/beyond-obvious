"""mkb.py N GAPS_JSON : chosen takes of the lecture Short N (3 or 4) -> lines1/, then the clock tl N.json, mixN.json and the voices finN/"""
import json,os,subprocess,sys
V=1.12;n=sys.argv[1];G=json.loads(sys.argv[2]) if len(sys.argv)>2 else {};D=f'fin{n}';os.makedirs(D,exist_ok=True)
R=json.load(open(f'lines{n}/lines.json'));F={str(l[0]):l for l in json.load(open('fullb.json'))['lines']};t=.1;L={}
for i in sorted(R):
    r=R[i];assert len(r['w'])==len(F[i][3].split()),(i,len(r['w']))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'lines{n}/{i}.wav','-af',f'atempo={V}','-ar','48000',f'{D}/{i}.wav'],check=True);r=dict(d=r['d']/V,w=[[a/V,b/V] for a,b in r['w']])
    L[i]=dict(s=round(t,3),e=round(t+r['d'],3),show=F[i][3],who='L',w=[[round(t+a,3),round(t+b,3)] for a,b in r['w']]);t+=r['d']+G.get(i,.2)
dur=round(t-.2+.65,2);json.dump(dict(lines=L,dur=dur),open(f'tl{n}.json','w'),ensure_ascii=False)
json.dump(dict(end=dur,lines=[dict(i=int(i),who='L',show=l['show'],t0=l['s'],t1=l['e'],words=l['w']) for i,l in L.items()]),open(f'mix{n}.json','w'),ensure_ascii=False);print(dur,[(i,l['s'],round(l['e']-l['s'],2)) for i,l in L.items()])
