# desm.py FILES : pitch, brightness, length of each voice sample
import sys,numpy as np,soundfile as sf
for F in sys.argv[1:]:
    y,s=sf.read(F,dtype='float32');y=y if y.ndim==1 else y[:,0];h=1024;m=len(y)//h
    P=np.abs(np.fft.rfft(y[:m*h].reshape(m,h)*np.hanning(h),axis=1))**2;f=np.fft.rfftfreq(h,1/s)
    lo=P[:,(f>300)&(f<3000)].sum(1);hi=P[:,(f>4500)&(f<9000)].sum(1);b=10*np.log10(np.sort(hi)[-max(3,m//12):].mean()/np.sort(lo)[-m//3:].mean()+1e-9)
    w=int(.04*s);e=[]
    for i in range(0,len(y)-w,w//2):
        x=y[i:i+w]-y[i:i+w].mean()
        if (x**2).mean()<1e-4: continue
        a=np.correlate(x,x,'full')[w-1:];l0,l1=int(s/400),int(s/70);k=l0+a[l0:l1].argmax()
        if a[k]>.5*a[0]: e.append(s/k)
    print(F.split('/')[-1],'bright %.1f'%b,'pitch %.0f'%(np.median(e) if e else 0),'len %.1f'%(len(y)/s))
