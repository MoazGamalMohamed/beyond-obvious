# opcut.py N "0 1 2" OUTDIR [pad0 pad1] : cut the given lines out of the finished mix, for a last listening check (TL=tl2.json for case 3)
import sys,json,os,soundfile as sf
N,ls,out=sys.argv[1:4];a,b=(float(x) for x in (sys.argv[4:6] or (.12,.25)));H=f'/home/user/anim/ep{N}/';os.makedirs(out,exist_ok=True)
L={l['i']:l for l in json.load(open(H+os.environ.get('TL','tl.json')))['lines']};S=sf.info(H+'mix.wav').samplerate
for i in map(int,ls.split()):
    l=L[i];x,_=sf.read(H+'mix.wav',start=max(0,int((l['t0']-a)*S)),stop=int((l['t1']+b)*S),dtype='float32');sf.write(f'{out}/raw_{i:02d}.wav',x,S,subtype='PCM_16')
