import glob,sys,os,numpy as np,soundfile as sf
def hf(y,s):
    h=1024;m=len(y)//h;P=np.abs(np.fft.rfft(y[:m*h].reshape(m,h)*np.hanning(h),axis=1))**2;f=np.fft.rfftfreq(h,1/s)
    lo=P[:,(f>300)&(f<3000)].sum(1);hi=P[:,(f>4500)&(f<9000)].sum(1);return 10*np.log10(np.sort(hi)[-max(3,m//12):].mean()/np.sort(lo)[-m//3:].mean()+1e-9)
def f0(y,s):
    n=int(.04*s);o=[]
    for i in range(0,len(y)-n,n//2):
        x=y[i:i+n];
        if np.sqrt(np.mean(x**2))<.03: continue
        x=x-x.mean();a=np.correlate(x,x,'full')[n-1:];a/=a[0];l,h=int(s/330),int(s/70);k=l+np.argmax(a[l:h])
        if a[k]>.5:o.append(s/k)
    return np.median(o) if o else 0
def hum(y,s):
    n=int(.02*s);e=np.array([np.sqrt(np.mean(y[i:i+n]**2)) for i in range(0,len(y)-n,n)]);return 20*np.log10(np.percentile(e,8)/np.percentile(e,90)+1e-6)
for F in sys.argv[1:]:
    y,s=sf.read(F,dtype='float32');y=y if y.ndim==1 else y[:,0];print(os.path.basename(F),'bright %.0f pitch %.0f quiet %.0f len %.1f'%(hf(y,s),f0(y,s),hum(y,s),len(y)/s))
