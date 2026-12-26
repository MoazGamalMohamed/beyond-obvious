# muf.py N [dir] : finds muffled clips (little sound over 4 kHz) of film N; dir = final or voice folder with NNN_K.wav
import sys,json,glob,os,numpy as np,soundfile as sf
n=int(sys.argv[1]);b='/home/user/anim';L=json.load(open(f'{b}/ep{n}/full.json'))['lines'];who={l[0]:l[1] for l in L};txt={l[0]:l[3] for l in L};R=[]
fs=glob.glob(f'{b}/voice/ep{n}b/v/[0-9]*_[0-9]*.wav') if len(sys.argv)>2 else glob.glob(f'{b}/ep{n}/final/[0-9]*.wav')
for F in fs:
    q=os.path.basename(F)[:-4].split('_');i=int(q[0])
    y,s=sf.read(F,dtype='float32');y=y if y.ndim==1 else y[:,0];h=1024;m=len(y)//h
    if m<4 or i not in who: continue
    P=np.abs(np.fft.rfft(y[:m*h].reshape(m,h)*np.hanning(h),axis=1))**2;f=np.fft.rfftfreq(h,1/s)
    lo=P[:,(f>300)&(f<3000)].sum(1);hi=P[:,(f>4500)&(f<9000)].sum(1);o=np.sort(hi)[-max(3,m//12):].mean()
    R.append((10*np.log10(o/np.sort(lo)[-m//3:].mean()+1e-9),i,q[1] if len(q)>1 else '-',who[i]))
by={}
for r in R: by.setdefault(r[3],[]).append(r[0])
print({k:(round(float(np.median(v)),1),len(v)) for k,v in by.items()})
for r in sorted(R)[:int(os.environ.get('K','16'))]: print(f'{r[0]:.1f} line {r[1]} take {r[2]} {r[3]} | {txt[r[1]]}')
