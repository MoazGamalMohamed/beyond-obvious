# dhput.py epN TL VOD CLEANDIR [skip lines] : puts the cleaned clips (dehum.py) into VOD/NN.wav and VOD/vo.wav at the same place; old ones kept in VOD/pre_dh/
import sys,json,os,shutil,numpy as np,soundfile as sf
E,TL,V,O=sys.argv[1:5];skip=set(map(int,sys.argv[5:]));T={l['i']:l for l in json.load(open(f'{E}/{TL}'))['lines']};D=f'{E}/{V}';B=D+'/pre_dh';os.makedirs(B,exist_ok=True)
if not os.path.exists(B+'/vo.wav'): shutil.copy(D+'/vo.wav',B+'/vo.wav')
vo,S=sf.read(D+'/vo.wav',dtype='float32');n=0;low=[];R=json.load(open(O+'/log.json')) if os.environ.get('ENV') else {}  # ENV=1 (film not drawn yet): the mouth stays shut where a stray syllable was cut
for f in sorted(os.listdir(O)):
    if not f.startswith('raw_') or not f.endswith('.wav'): continue
    i=int(f[4:-4])
    if i in skip or os.path.exists(f'{B}/{i:02d}.wav'): continue
    y,s=sf.read(f'{D}/{i:02d}.wav',dtype='float32');z,_=sf.read(f'{O}/{f}',dtype='float32');assert s==S and len(y)==len(z),i
    c=int(T[i]['t0']*S);best=(-1,0)
    for a in range(c-400,c+401):
        w=vo[a:a+len(y)][::7] if a>=0 else None
        if w is None or len(w)<len(y[::7]): continue
        r=float((w*y[::7]).sum()/np.sqrt((w*w).sum()*(y[::7]**2).sum()+1e-12))
        if r>best[0]: best=(r,a)
    r,a=best
    if r<.97: low.append((i,round(r,3)));continue
    k=float((vo[a:a+len(y)]*y).sum()/(y*y).sum());vo[a:a+len(y)]+=k*(z-y);shutil.copy(f'{D}/{i:02d}.wav',f'{B}/{i:02d}.wav');sf.write(f'{D}/{i:02d}.wav',z,S,subtype='PCM_16');n+=1
sf.write(D+'/vo.wav',vo,S,subtype='PCM_16');print(E,'clips replaced',n,'not found in vo.wav:',low)
if R:
    J=json.load(open(f'{E}/{TL}'))
    for l in J['lines']:
        for a,b,_ in R.get(str(l['i']),{}).get('stray',[]):
            for f in range(max(0,int((l['t0']+a-.03)*24)),int((l['t0']+b+.06)*24)+1):
                for e in ('env','vis'):
                    if f<len(J[e][l['who']]): J[e][l['who']][f]=0
    json.dump(J,open(f'{E}/{TL}','w'),ensure_ascii=False);print('mouths shut at',sum(len(v['stray']) for v in R.values()),'places')
