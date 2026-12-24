# design2.py OUT NAMES : like design.py, but tries new seeds until the voice has the pitch its role needs (median pitch in Hz between lo and hi)
import sys,os,torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,*a,**k: f if f else (lambda g:g)
torch.set_num_threads(int(os.environ.get('TH','4')))
from voxcpm import VoxCPM
import soundfile as sf
import sys,re,os,torch,numpy as np,soundfile as sf
src=open('design.py').read();i=src.index('D={') if 'D={' in src else src.index('D = {');j=src.index('\n}\no=')
ns={};exec(src[i:j+2],ns);D=ns['D']
R=dict(m=(85,150),t=(120,200),b=(65,122),f=(165,290),k=(230,420),y=(110,190),j=(150,260))
T={'36A':'m','36S':'b','36R':'f','36D':'j','36M':'m','36E':'t','35F':'t','35K':'f','35W':'t','35E':'f','35S':'m','35D':'b','35L':'m','33S':'m','33K':'f','33C':'f','33H':'m','33X':'t','33L':'f','33B':'b','32B':'f','32C':'f','32D':'j','32P':'m','32A':'b','32V':'t','32R':'b','31S':'m','31C':'f','31W':'f','31K':'b','31M':'k','31E':'f','31I':'t','31O':'b','30R':'m','30B':'b','30L':'t','30J':'j','30H':'k','30P':'t','30K':'f','29N':'f','29D':'b','29G':'f','29Z':'k','28M':'j','28H':'j','28C':'b','28G':'f',**dict.fromkeys('8Q 9O 11X 12I 12P 14H 16D 17G 18K 19H 22W 23P 24R 25O 26P 27P'.split(),'t'),**dict.fromkeys('11F 10H 13B 14P 16M 17L 21E 23L 25S'.split(),'f'),**dict.fromkeys('8G 10Z 13D 15N 24K 25N 26R 27N'.split(),'k'),**dict.fromkeys('12S 11W 11G 19M 23S 20N'.split(),'y'),**dict.fromkeys('9W 13O 14M 15R 16K 17R 18E 19G 20A 21J 22B 23N 24D 8A 25K 26H 26O 27G 27L'.split(),'b')}
def f0(x,s):
    n=int(.04*s);F=[];r=np.sqrt(np.mean(x**2))
    for i in range(0,len(x)-n,n//2):
        w=x[i:i+n]
        if np.sqrt(np.mean(w**2))<r*.5: continue
        w=w-w.mean();a=np.correlate(w,w,'full')[n-1:];lo,hi=int(s/420),int(s/60);k=lo+np.argmax(a[lo:hi])
        if a[k]>.45*a[0]: F.append(s/k)
    return float(np.median(F)) if F else 0
o=sys.argv[1];N=sys.argv[2].split(',');m=None
for n in N:
    lo,hi=R[T.get(n,'m')]
    for s in range(1,9):
        p=f'{o}/{n}_{s}.wav'
        if not os.path.exists(p):
            if m is None:
                m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False)
            torch.manual_seed(77*s+sum(map(ord,n)));d,t=D[n];w=m.generate(text=f"({d}){t}",cfg_value=2.0,inference_timesteps=10,normalize=False,max_len=260);sf.write(p,w,m.tts_model.sample_rate)
        x,sr=sf.read(p);x=x if x.ndim==1 else x.mean(1);f=f0(x,sr);ok=lo<=f<=hi and 3<=len(x)/sr<=11
        print(n,s,'%.0f Hz'%f,'%.1f s'%(len(x)/sr),'OK' if ok else '',flush=True)
        if ok: open(f'{o}/ok.txt','a').write(f'{n} {s} {f:.0f}\n');break
