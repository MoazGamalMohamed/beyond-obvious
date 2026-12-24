"""tamspec.py [LINES=full.json] OUT.png IN/raw_NN.wav ... : a picture of the sound around every word in ة that stands in the middle of a phrase, so the eye can decide whether a -tu / -ti was said.
The listeners imagine a "-tu" out of grammar habit; the picture does not. Clean = the last bright vowel (a) runs into the next sound or into a pause. A spoken -tu = dark gap, thin burst, a second short bright vowel.
Yellow line = the last a of the word, blue line = the first sound of the next word (as the second listener lines them up)."""
import os,re,sys,json,torchaudio
sys.path.insert(0,'/home/user/anim/ep1');from gop import *
from PIL import Image,ImageDraw,ImageFont
J={l[0]:l for l in json.load(open(os.environ.get('LINES','full.json')))['lines']};e=Ear(1);ims=[];F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def stem(ps):
    q=list(ps)
    while q and q[-1] in('h','t','i','u') and len(q)>2: q.pop()
    return q
for f in sys.argv[2:]:
    i=int(re.search(r'raw_(\d+)',f)[1]);l=J[i];S=l[3].split(' ');x,_=librosa.load(f,sr=16000);E=e.emit(x);W=[(w,[ear.fold(p) for p in ps]) for w,ps in ear.g2p_line(l[2])]
    H=[n for n in range(len(W)-1) if n<len(S) and re.sub(r'[^\u0621-\u064a]','',S[n]).endswith('ة') and not re.sub('[ًٌٍَُِْ]','',W[n][0]).endswith('ت')]
    if not H: continue
    W=[(w,stem(ps) if n in H else ps) for n,(w,ps) in enumerate(W)];q=[e.ix.get(p) or e.ix.get(ear.base(p)[0]) for _,ps in W for p in ps];al,s=torchaudio.functional.forced_align(E[None],torch.tensor([q]),blank=0);sp=torchaudio.functional.merge_tokens(al[0],s[0],blank=0);u=len(x)/16000/len(E)
    D=librosa.amplitude_to_db(np.abs(librosa.stft(np.pad(x,(4800,8000)),n_fft=256,win_length=128,hop_length=16)),ref=np.max)[:104]
    for n in H:
        k=sum(len(ps) for _,ps in W[:n+1]);ta,tn=[(sp[j].start+sp[j].end)/2*u for j in (k-1,k)];t0=ta-.17;d=D[:,int((t0+.3)*1000):int((t0+.3+.72)*1000)][::-1];im=Image.fromarray(np.uint8(np.clip((d+58)/58,0,1)*255)).convert('RGB').resize((470,190),Image.LANCZOS);c=Image.new('RGB',(480,226),(20,20,40));c.paste(im,(5,5));g=ImageDraw.Draw(c)
        for t,co in ((ta,(255,220,60)),(tn,(90,200,255))): X=5+(t-t0)/.72*470;g.line((X,5,X,195),fill=co)
        g.text((6,202),f"{'/'.join(f.split('/')[-2:])[:-4]}  {' '.join(W[n][1][-3:])} | {' '.join(W[n+1][1][:4])}",fill=(255,255,255),font=F);ims.append(c)
c=3;o=Image.new('RGB',(480*c,226*((len(ims)+c-1)//c)));[o.paste(q,(480*(k%c),226*(k//c))) for k,q in enumerate(ims)];o.save(sys.argv[1]);print(len(ims))
