# breaths.py TMPD SCRIPT : a breath too short after . : ؟ ! is made longer inside the line itself (silence put in at the quietest point, 8 ms fades), and the word times after it are moved. Run it before ends.sh
import sys,re,json,glob,numpy as np,soundfile as sf
T,S=sys.argv[1:3]; txt={int(l.split('|')[0]):l.strip().split('|',2)[2].split() for l in open(S,encoding='utf8') if re.match(r'\d+\|',l)}
last={}
for j in range(10):
    for f in glob.glob(f'{T}/lines_{j}/lines.json'):
        for i in json.load(open(f)): last[int(i)]=f
for f in sorted(set(last.values())):
    d=json.load(open(f)); D=f.rsplit('/',1)[0]; ch=0
    for i,r in d.items():
        if last[int(i)]!=f: continue
        W=txt[int(i)]; w=r['w']
        if len(W)!=len(w): continue
        for k in range(len(W)-1):
            g=w[k+1][0]-w[k][1]; m=re.search(r'[.:؟!]$',W[k])
            if not m or g>=.24 or re.fullmatch(r'[A-Za-z][.]',W[k]): continue
            p=f'{D}/{int(i)}.wav'; x,sr=sf.read(p); n=int(.016*sr); a=int((w[k][1]-.08)*sr); b=int((w[k+1][0]+.08)*sr)
            e=np.convolve(x[a:b]**2 if x.ndim==1 else (x[a:b]**2).mean(1),np.ones(n)/n,'same')[n:-n]; c=a+n+int(np.argmin(e)); q=10*np.log10(e.min()+1e-12)
            if q>-42: print('NOT QUIET',i,W[k],round(q)); continue
            add=.46-max(g,0); h=int(.008*sr); y=x.copy(); fo=np.linspace(1,0,h); fi=fo[::-1]
            if x.ndim>1: fo,fi=fo[:,None],fi[:,None]
            y[c-h:c]*=fo; y[c:c+h]*=fi; y=np.concatenate([y[:c],np.zeros((int(add*sr),)+x.shape[1:]),y[c:]]); sf.write(p,y,sr,subtype=sf.info(p).subtype)
            for z in w[k+1:]: z[0]=round(z[0]+add,3); z[1]=round(z[1]+add,3)
            r['d']=round(r['d']+add,3); ch=1; print(i,W[k],'%.2f -> %.2f'%(g,w[k+1][0]-w[k][1]),round(q),'dB')
    if ch: json.dump(d,open(f,'w'),ensure_ascii=False)
