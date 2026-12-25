# humv.py DIR.. : narrow steady tones in voice lines. For each line: strongest narrow line 1-3.4 kHz in the 25th percentile spectrum (level vs speech)
import sys,glob,numpy as np,soundfile as sf
from scipy.signal import stft,resample_poly
for d in sys.argv[1:]:
    r=[]
    for f in sorted(glob.glob(d+'/line_*.wav')):
        x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,16000,sr) if sr!=16000 else x
        q,t,Z=stft(x,16000,nperseg=2048,noverlap=1536);P=20*np.log10(abs(Z)+1e-9);s=np.percentile(P,25,axis=1)
        m=np.array([np.median(s[max(0,k-24):k+25]) for k in range(len(s))]);D=(s-m)*((q>1200)&(q<3400));k=D.argmax()
        r.append((D[k],q[k],s[k]-10*np.log10(np.mean(10**(P/10)))-0,f[-6:-4]))
    print(d.split('/')[-2],len(r),'lines; >12dB:',[(n,int(q),round(float(a),1),round(float(l),0)) for a,q,l,n in r if a>12])
