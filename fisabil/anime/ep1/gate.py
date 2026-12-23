# [LINES=full.json VD=vf WP=wf] gate.py k -> cut silence, master level, write w<k>/line_NN.wav + timeline.json
import json,sys,os,subprocess
import numpy as np, soundfile as sf
E=os.environ.get;J=json.load(open(E('LINES','s1.json')))['lines'];VD=E('VD','v');k=sys.argv[1];w=E('WP','w')+k;os.makedirs(w,exist_ok=True);L=[]
for i,who,tts,show,_ in J:
    p=f'{VD}/{i:03d}_{k}.wav'
    if not os.path.exists(p): continue
    y,s=sf.read(p);y=y if y.ndim==1 else y.mean(1);e=np.sqrt(np.convolve(y**2,np.ones(int(.02*s))/int(.02*s),'same'));th=max(.006,e.max()*.03);ix=np.where(e>th)[0];a=max(0,ix[0]-int(.04*s));b=min(len(y),ix[-1]+int(.12*s));y=y[a:b].copy();n=int(.012*s);y[:n]*=np.linspace(0,1,n);y[-n*4:]*=np.linspace(1,0,n*4)
    # squeeze inner pauses longer than .42 s
    e=np.sqrt(np.convolve(y**2,np.ones(int(.03*s))/int(.03*s),'same'));q=e<th;out=[];j=0;mx=int(.36*s);st=0
    while j<len(y):
        if q[j]:
            m=j
            while m<len(y) and q[m]: m+=1
            if m-j>mx and m<len(y): out.append(y[st:j+mx//2]);st=m-mx//2
            j=m
        else: j+=1
    out.append(y[st:]);y=np.concatenate(out);sf.write(f'{w}/raw_{i:02d}.wav',y,s)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{w}/raw_{i:02d}.wav','-ar','24000','-ac','1',f'{w}/line_{i:02d}.wav']);L.append({"i":i,"tts":tts,"text":tts})
json.dump({"lines":L},open(f'{w}/timeline.json','w'),ensure_ascii=False)
