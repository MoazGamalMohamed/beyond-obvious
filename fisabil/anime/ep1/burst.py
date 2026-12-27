"""burst.py DIR... : a short sound that comes back after the line has already ended (quiet 0.13 s or more, then up to 0.45 s of sound, then the end of the clip)"""
import sys,glob,os,numpy as np,soundfile as sf
def burst(x,s):
    x=x if x.ndim==1 else x.mean(1);k=int(.01*s);e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1));t=max(.0035,np.percentile(e,95)*.05);on=e>t;i=len(on)-1
    while i>=0 and not on[i]: i-=1
    b=i;
    while True:                      # the last run of sound (holes under 0.06 s belong to it)
        j=i
        while j>=0 and on[j]: j-=1
        g=j
        while g>=0 and not on[g]: g-=1
        if g<0 or j-g>=13: break
        if j-g>=6 and False: break
        i=g
    return None if g<0 or (b-j)>45 else ((g+1)*.01,(j+1)*.01,(b+1)*.01,20*np.log10(e[j+1:b+1].max()/np.percentile(e,95)))
if __name__=='__main__':
    for d in sys.argv[1:]:
        for f in sorted(glob.glob(d+'/raw_*.wav')) if os.path.isdir(d) else [d]:
            r=burst(*sf.read(f,dtype='float32'))
            if r and r[3]>-22: print(f.split('/')[-2]+'/'+os.path.basename(f),'speech ends %.2f, comes back %.2f-%.2f, %.0f dB'%r)
