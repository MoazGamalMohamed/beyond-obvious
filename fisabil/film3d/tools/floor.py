# floor.py VOICE [MIX]: level of the noise inside the pauses of the lines, against speech and (with MIX, same clock) against everything else in the mix. 1-4 kHz.
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt
def rd(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout,np.int16)/32768.
S=butter(4,[1000,4000],'band',fs=16000,output='sos')
def lev(x,n=800): 
    y=sosfilt(S,x);y=y[:len(y)//n*n].reshape(-1,n);return 10*np.log10((y**2).mean(1)+1e-12)
v=rd(sys.argv[1]);b=lev(v);sp=np.percentile(b[b>-90],85)
p=(b>-85)&(b<sp-22)
p&=np.roll(p,1)&np.roll(p,-1)
print(sys.argv[1].split('/')[-3],'speech',round(sp,1),'pause noise',round(np.median(b[p]),1),'p90',round(np.percentile(b[p],90),1),'rel',round(np.median(b[p])-sp,1),f'{p.sum()*.05:.0f}s',end=' ')
if len(sys.argv)>2:
    m=lev(rd(sys.argv[2]));n=min(len(m),len(b));g=np.median((m[:n]-b[:n])[b[:n]>sp-3]);q=p[:n];r=m[:n][q]-(b[:n][q]+g)
    print('gain',round(g,1),'mix above noise: median',round(np.median(r),1),'share where noise is <6 dB under the mix',round(np.mean(r<6),2),end='')
print()
