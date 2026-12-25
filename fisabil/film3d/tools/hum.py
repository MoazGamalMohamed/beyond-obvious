# hum.py FILES : steady narrow tones 1-3 kHz: per 1 s window, peak above the local median (dB) that keeps the same frequency
import sys,subprocess,numpy as np
from scipy.signal import stft
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout,np.int16)/32768.
    q,t,Z=stft(x,16000,nperseg=2048,noverlap=1024);P=20*np.log10(abs(Z)+1e-9)
    n=16;out=[]
    for i in range(0,P.shape[1]-n,n):
        s=np.percentile(P[:,i:i+n],20,axis=1)  # floor under the voice
        b=(q>1000)&(q<3500);m=np.array([np.median(s[max(0,k-20):k+21]) for k in range(len(s))]);d=(s-m)*b
        k=d.argmax();out.append((i*1024/16000,q[k],d[k],s[k]))
    o=np.array(out);h=o[(o[:,2]>14)&(o[:,3]>-90)]
    print(f.split('/')[-1],f'{len(h)}/{len(o)} s with a tone',dict(zip(*[a.tolist() for a in np.unique(np.round(h[:,1]/50)*50,return_counts=True)])), 'median level dB',round(float(np.median(h[:,3])),1) if len(h) else '')
