"""burstchk.py file.wav:LINE ... (LINES=full.json): is the sound that comes back after the line (burst.py) part of the line? Both listeners read the clip with and without it."""
import json,os,sys,soundfile as sf,librosa
from leak import Ear,ear,heard,runs
from burst import burst
def main(items,J):
    ears=[Ear(0),Ear(1)];R=[]
    for w,i in items:
        x,s=sf.read(w,dtype='float32');x=x if x.ndim==1 else x.mean(1);b=burst(x,s)
        if not b or b[3]<=-22: continue
        exp=[p for _,ph in ear.g2p_line(J[i][2]) if ph for p in ph];y=librosa.resample(x,orig_sr=s,target_sr=16000);z=y[:int((b[0]+.06)*16000)];d=[[runs(exp,heard(e,e.emit(q)))[3]*len(exp) for q in (y,z)] for e in ears];t=[' '.join(p for p,_ in heard(e,e.emit(y))[-6:]) for e in ears]
        extra=sum(a[1]-a[0] for a in d)<=.7;R.append((w,i,b,extra));print('EXTRA' if extra else 'word ',w.split('/')[-2],i,J[i][1],'%.2f-%.2f'%b[1:3],'with %.1f/%.1f without %.1f/%.1f'%(d[0][0],d[1][0],d[0][1],d[1][1]),'|',t[0],'|',t[1],'|',J[i][3],flush=True)
    return R
if __name__=='__main__':
    J={l[0]:l for l in json.load(open(os.environ.get('LINES','full.json')))['lines']};main([(q.rsplit(':',1)[0],int(q.rsplit(':',1)[1])) for q in sys.argv[1:]],J)
