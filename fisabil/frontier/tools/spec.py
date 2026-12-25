import sys,soundfile as sf,numpy as np,librosa,json
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
Q=[q.split(':') for q in sys.argv[2:]];R=(len(Q)+1)//2
fig,ax=plt.subplots(R,2,figsize=(18,2.1*R));ax=ax.ravel()
for a,(d,i) in zip(ax,Q):
    o=[o for o in json.load(open(f'/tmp/w/{d}/lines.json')) if o['i']==int(i)][0]
    y,s=sf.read(f'/tmp/w/{d}/ln/{int(i):02d}.wav',dtype='float32');y=librosa.resample(y,orig_sr=s,target_sr=16000);S=librosa.amplitude_to_db(np.abs(librosa.stft(y,n_fft=512,hop_length=128)),ref=np.max)
    a.imshow(S,origin='lower',aspect='auto',extent=[0,len(y)/16000,0,8],vmin=-65,vmax=0,cmap='magma');a.set_ylim(0,6);a.set_title(f'{d} {i}',fontsize=8);a.set_yticks([])
    for p,q in o['w']: a.plot([p,q],[5.6,5.6],lw=4)
plt.tight_layout();plt.savefig(sys.argv[1],dpi=55)
