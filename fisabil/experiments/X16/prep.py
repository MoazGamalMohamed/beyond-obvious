# data of figure 1 of the paper (gwosc.org/events/GW150914) -> scenes/data.js, and the sound of the Hanford detector -> clips/chirp.wav. Usage: prep.py DIR_WITH_THE_FILES
import sys,json,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,resample_poly
D=sys.argv[1]; R=os.path.dirname(os.path.abspath(__file__)); g=lambda n:np.loadtxt(f'{D}/fig1-{n}.txt')
H,L,W=g('observed-H'),g('observed-L'),g('waveform-H'); t=np.arange(.25,.4599,.0003); r=lambda A:[round(float(v),3) for v in np.interp(t,A[:,0],A[:,1])]
x,s=sf.read(f'{D}/GW150914_H1_shifted.wav'); p=int(1.979*s); y=x[p-int(.75*s):p+int(.45*s)].copy(); y=sosfiltfilt(butter(4,[300,1100],'band',fs=s,output='sos'),y); n=len(y); q=np.arange(n)/s; y*=np.minimum(1,q/.12)*np.minimum(1,(q[-1]-q)/.2); y/=abs(y).max(); sf.write(R+'/clips/chirp.wav',resample_poly(y,48000,s)*.7,48000,subtype='PCM_16')
# picture of the sound: how strong each tone (25 to 400 Hz) is at each moment, from the whitened record before the tone was raised
w,s=sf.read(f'{D}/GW150914_H1_whitenbp.wav'); F=np.geomspace(25,400,56); T=np.arange(-.55,.25,.005); P=np.zeros((len(F),len(T)))
for i,f in enumerate(F):
    sg=5.5/(2*np.pi*f)
    for j,u in enumerate(T):
        k=np.arange(max(0,int((1.979+u-4*sg)*s)),int((1.979+u+4*sg)*s)); z=k/s-1.979-u; P[i,j]=abs((w[k]*np.exp(-z*z/2/sg/sg-2j*np.pi*f*z)).sum())**2/sg
P=P/P.max(); open(R+'/scenes/data.js','w').write('// made by prep.py from the files of figure 1 of the paper (strain x 1e21); step 0.3 ms from 0.25 s. SP: strength of each tone, 56 tones from 25 to 400 Hz, every 5 ms from -0.55 s\nexport const HH='+json.dumps(r(H))+',LL='+json.dumps(r(L))+',WW='+json.dumps(r(W))+',SP='+json.dumps((P*99).round().astype(int).tolist()).replace(' ','')+';\n')
print(len(t),'points; brightest tone %.0f Hz at %.3f s'%(F[P.max(1).argmax()],T[P.max(0).argmax()])); 
for u in (-.15,-.08,-.04,-.02,-.005): j=int(round((u+.55)/.005)); print(u,'%.0f Hz'%F[P[:,j].argmax()],round(P[:,j].max(),2))
