import sys,numpy as np,soundfile as sf
for f in sys.argv[2:]:
    x,s=sf.read(f,dtype='float32');x=x if x.ndim==1 else x.mean(1);h=int(.01*s);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);p=np.percentile(e,95);on=np.where(e>p*10**(-34/20))[0]
    a=max(0,on[0]*h-int(.05*s));b=min(len(x),(on[-1]+1)*h+int(.14*s));y=x[a:b].copy();n=int(.03*s);y[-n:]*=np.linspace(1,0,n);y[:n//3]*=np.linspace(0,1,n//3)
    # inner pauses never longer than .5 s
    import os;o=sys.argv[1]+'/'+os.path.basename(f);sf.write(o,y,s);q=e[on[0]:on[-1]]<p*10**(-34/20);r=m=0
    for v in q: r=r+1 if v else 0;m=max(m,r)
    print(os.path.basename(f),round(len(x)/s,2),'->',round(len(y)/s,2),'longest pause',m/100)
