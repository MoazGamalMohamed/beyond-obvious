# chkmix.py epN FILM_OR_MIX [offset] -> is every final clip (epN/final/NN.wav) really what plays at its place in the finished file? correlation per line; lists all below .5
# env TL=tl2.json VOD=final2 for films whose corrected voices live in another folder (1-4)
import sys,json,subprocess,os,numpy as np,soundfile as sf
import scipy.signal as ss
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'+sys.argv[1]; T=json.load(open(A+'/'+os.environ.get('TL','tl.json'))); V=os.environ.get('VOD','final'); off=float(sys.argv[3]) if len(sys.argv)>3 else 0
M=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[2],'-vn','-ac','1','-ar','8000','-f','f32le','-'],stdout=subprocess.PIPE).stdout,np.float32); bad=[];n=0;lo=1
for l in T['lines']:
    f=['%s/%s/%s.wav'%(A,V,q%l['i']) for q in ('%02d','%d')]; f=f[0] if os.path.exists(f[0]) else f[1]; c,sr=sf.read(f,dtype='float32')
    c=c if c.ndim==1 else c.mean(1); c=ss.resample_poly(c,1,sr//8000); s=int((l['t0']-off-.1)*8000)
    if s+800>=len(M) or s+len(c)<0: continue
    s=max(0,s); w=M[s:s+len(c)+1600]
    if len(w)<len(c): c=c[:max(800,len(w)-400)]
    k=ss.correlate(w,c,'valid',method='fft'); E=np.sqrt(np.maximum(ss.fftconvolve(w**2,np.ones(len(c)),'valid'),1e-9)*(c**2).sum()); r=float((k/E).max()); n+=1; lo=min(lo,r)
    if r<.5: bad.append((l['i'],round(r,2)))
print('lines',n,'lowest %.2f'%lo,'WRONG CLIP:' if bad else 'all in place',bad or '')
# case 1: VOD=finalF TL=tlF2.json chkmix.py ep1 FILM -66.92 (the opening is laid out by mkO.py; its line 16 is a later recording)
