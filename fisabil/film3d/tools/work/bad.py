import wave,sys,glob,numpy as np
n=0
for f in sorted(sum((glob.glob(f'/tmp/film/{c}/final/line_*.wav') for c in sys.argv[1:]),[])):
    with wave.open(f) as w: x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; r=np.sqrt((x**2).mean())
    n+=1; k=(np.abs(x)>.97).mean()
    if r>.45 or r<.03 or k>.002: print(f[10:],round(r,2),round(k,3),round(len(x)/w.getframerate(),2))
print('checked',n)
