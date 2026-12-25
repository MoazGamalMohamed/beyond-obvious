"""taa.py DIR ... : for every word in ة that is not before a pause, do the listeners hear the t (غابتِن كهذه) or a stop (غابه كهذه)? prints those where neither hears it"""
import sys,re,json,os,soundfile as sf,librosa
sys.path.insert(0,'/tmp/w/tools')
from gop import Ear;from leak import heard
L=lambda t:re.sub('[^\u0621-\u064a]','',t);es=[Ear(0),Ear(1)]
for d in sys.argv[1:]:
    F={o[0]:o for o in json.load(open(f'/tmp/w/{d}/full.json'))['lines']} if os.path.exists(f'/tmp/w/{d}/full.json') else {};bad=n=0
    for o in json.load(open(f'/tmp/w/{d}/lines.json')):
        s=o['show']
        for i,w in enumerate(s[:-1]):
            if L(w)[-1:]!='ة' or re.search(r'[.!?؟…،:]',w): continue
            n+=1;y,sr=sf.read(f"/tmp/w/{d}/ln/{o['i']:02d}.wav",dtype='float32');a=max(0,o['w'][i][0]-.05);b=min(len(y)/sr,o['w'][i+1][0]+.22);z=librosa.resample(y[int(a*sr):int(b*sr)],orig_sr=sr,target_sr=16000);h=[]
            for e in es: h.append(' '.join(p for p,_ in heard(e,e.emit(z))))
            nx=L(s[i+1])[:1];ok=[bool(re.search(r'\bt\b',' '.join(x.split()[max(1,len(L(w))-3):]))) for x in h]
            if not any(ok): bad+=1;print(d,o['i'],w,s[i+1],'|',h[0],'|',h[1],'|',(F[o['i']][2].split()[i:i+1] if o['i'] in F else ''),flush=True)
    print(d,n,'words,',bad,'without t',flush=True)
