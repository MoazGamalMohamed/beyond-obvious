# khhead.py N LINE A B [dB=4] : a خ at the very start of a line that both listeners hear as ق: its noise was too short (the voice starts in the middle of it).
# Takes the noise A..B (seconds in epN/final/LINE.wav) of another خ of the same clip, puts it before the line and lifts the weak start; only final/vo.wav changes
# (length, pictures and captions stay). Then: cd epN; sound.py tl.json final; join film and teaser again; listen (opcut.py + hear.sh).
import sys,json,shutil,os,soundfile as sf,numpy as np
N,i,A,B=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);g=10**(float(sys.argv[5] if len(sys.argv)>5 else 4)/20);D=f'ep{N}/final'
f,sr=sf.read(f'{D}/{i:02d}.wav');inf=sf.info(f'{D}/vo.wav');vo,_=sf.read(f'{D}/vo.wav');t0=[l for l in json.load(open(f'ep{N}/tl.json'))['lines'] if l['i']==i][0]['t0']
if not os.path.exists(f'{D}/vo_kh.wav'): shutil.copy(f'{D}/vo.wav',f'{D}/vo_kh.wav')
q=int(t0*sr);m=max(range(q-2400,q+2400),key=lambda k:float(np.dot(vo[k:k+9600],f[:9600])));k0=m
n=f[int(A*sr):int(B*sr)].copy()*g;F=int(.012*sr);n[:F]*=np.linspace(0,1,F)
h=f[:int(.052*sr)].copy();G=np.ones(len(h))*g;c1=int(.040*sr);G[c1:]=np.linspace(g,1,len(h)-c1);c=int(.018*sr);L=len(n)-c;w=np.linspace(0,1,c)
o=np.zeros(L+len(h));o[:len(n)]=n;o[L:L+c]=n[L:]*np.sqrt(1-w)+h[:c]*G[:c]*np.sqrt(w);o[L+c:]=h[c:]*G[c:]
assert np.abs(vo[k0-L:k0]).max()<.01,'the line before is too close';vo[k0-L:k0]+=o[:L];vo[k0:k0+len(h)]=o[L:];sf.write(f'{D}/vo.wav',vo,sr,subtype=inf.subtype);print('ok',round(k0/sr-t0,4))
