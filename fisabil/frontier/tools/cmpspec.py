"""cmpspec.py OUT.jpg DIR:LINE:FROM ... : as recorded (ln0) | before (oldln) | now (ln), 1.6 s from FROM"""
import sys,numpy as np,soundfile as sf,librosa,json
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
A=[a.split(':') for a in sys.argv[2:]];n=len(A);C=2;R=(n+C-1)//C;F,ax=plt.subplots(R,C*3,figsize=(18,1.75*R));ax=np.array(ax).reshape(R,C*3)
for k,(d,i,t0) in enumerate(A):
    t0=max(0,float(t0));o=[o for o in json.load(open(f'/tmp/w/{d}/lines.json')) if o['i']==int(i)][0]
    for c,p in enumerate((f'/tmp/w/{d}/ln0',f'/tmp/w/oldln/{d}',f'/tmp/w/{d}/ln')):
        y,s=sf.read(f'{p}/{int(i):02d}.wav',dtype='float32');y=y[int(t0*s):int((t0+1.6)*s)];S=20*np.log10(np.abs(librosa.stft(y,n_fft=1024,hop_length=240))+1e-4);a=ax[k//C,(k%C)*3+c];a.imshow(S[:230],origin='lower',aspect='auto',cmap='magma',vmin=-45,vmax=35,extent=[t0,t0+len(y)/s,0,230*s/1024/1000])
        for q,(u,v) in enumerate(o['w']): a.plot([u,v],[10,10],lw=4,color=plt.cm.tab10(q));a.set_xlim(t0,t0+1.6)
        a.set_title(f'{d} {i} '+('recorded','before','now')[c],fontsize=8);a.set_yticks([]);a.tick_params(labelsize=6)
plt.tight_layout(pad=.3);plt.savefig(sys.argv[1],dpi=80)
