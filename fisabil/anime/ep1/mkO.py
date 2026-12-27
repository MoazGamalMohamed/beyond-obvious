# the voices of the opening (case 1) laid out at the times of tlO2.json; line 16 = the later recording
import soundfile as sf,numpy as np,json,subprocess,re
from scipy.signal import fftconvolve
b,S=sf.read('mixO2.wav',dtype='float32');b=b.mean(1);T=json.load(open('tlO2.json'));L={l['i']:l for l in T['lines']};best=None
F="highpass=f=80,equalizer=f=2600:t=q:w=0.8:g=2,acompressor=threshold=-22dB:ratio=2.2:attack=10:release=150:makeup=3"
for k in (40,41,42):
    for n in ('16','116'):
        src=f'wo{k}/raw_{n}.wav';r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',src,'-af','aresample=48000,'+F+',apad=pad_dur=1.2,ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1]);d=f'finalO/t{k}_{n}.wav'
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'aresample=48000,{F},volume={-14.5-I}dB,alimiter=limit=0.84:level=false:attack=3:release=60','-ar','48000','-ac','1',d],check=True);x,_=sf.read(d,dtype='float32')
        seg=b[int((L[16]['t0']-.3)*S):int((L[16]['t1']+.3)*S)]
        if len(x)<len(seg): c=fftconvolve(seg,x[::-1],'valid');q=int(np.argmax(np.abs(c)));z=c[q]/np.sqrt((x**2).sum()*(seg[q:q+len(x)]**2).sum()+1e-9);print(d,round(len(x)/S,3),'corr %.2f'%z,round(L[16]['t0']-.3+q/S,3));best=max(best or (0,),(z,d))
print('line',L[16]['t1']-L[16]['t0'],best);vo=np.zeros(int(T['end']*S)+10,np.float32)
for i,l in L.items():
    x,_=sf.read(best[1] if i==16 else f'final/{i:02d}.wav',dtype='float32');a=int(l['t0']*S);x=x[:len(vo)-a];vo[a:a+len(x)]+=x
    if abs(len(x)/S-(l['t1']-l['t0']))>.01: print('length differs',i,len(x)/S,l['t1']-l['t0'])
sf.write('finalO/vo.wav',vo,S,subtype='PCM_16')
