# widen.py IN.flac OUT.flac END:GAP:ADD ... : a hurried take, its short breaths made longer (cut at the quietest point, 10 ms fades, silence put in)
import sys,soundfile as sf,numpy as np
p,o=sys.argv[1:3];x,r=sf.read(p);out=[];last=0;f=int(.01*r);w=int(.02*r)
for a in sys.argv[3:]:
    end,g,add=map(float,a.split(':'));i=int((end-g-.12)*r);j=int((end+.08)*r)
    e=np.convolve(x[i:j]**2,np.ones(w)/w,'same');m=i+int(np.argmin(e));print(round(m/r,2),'s',round(10*np.log10(e.min()+1e-12)),'dB')
    s=x[last:m].copy();s[-f:]*=np.linspace(1,0,f)
    if last:s[:f]*=np.linspace(0,1,f)
    out+=[s,np.zeros(int(add*r))];last=m
s=x[last:].copy();s[:f]*=np.linspace(0,1,f);sf.write(o,np.concatenate(out+[s]),r,subtype=sf.info(p).subtype)
