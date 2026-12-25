import json,sys,numpy as np,soundfile as sf
from scipy.signal import stft
from PIL import Image,ImageDraw
R=[]
for a in sys.argv[2:]:
    c,i=a.split(':');D=f'/tmp/film/{c}/final/';l=[x for x in json.load(open(D+'timeline.json'))['lines'] if x['i']==int(i)][0]
    for f in ('vo_hum','vo'):
        v,s=sf.read(D+f+'.wav',start=int(l['t0']*48000-4000),stop=int((l['t1']+.4)*48000));v=v[::3]
        q,t,Z=stft(v,16000,nperseg=512,noverlap=448);P=(np.clip((20*np.log10(abs(Z[:200])+1e-7)+95)/60,0,1)*255).astype(np.uint8)[::-1]
        I=Image.fromarray(P).resize((740,200));d=ImageDraw.Draw(I);k=740/(len(v)/16000)
        for w in l['words']: d.line([((w['t0']-l['t0']+.083)*k,0),((w['t0']-l['t0']+.083)*k,12)],fill=255,width=3);d.line([((w['t1']-l['t0']+.083)*k,188),((w['t1']-l['t0']+.083)*k,200)],fill=255,width=3)
        d.text((3,3),f'{a} {f}',fill=255);R.append(np.pad(np.asarray(I),((0,6),(0,6)),constant_values=255))
n=len(R)//2;Image.fromarray(np.vstack([np.hstack(R[2*i:2*i+2]) for i in range(n)])).save(sys.argv[1])
