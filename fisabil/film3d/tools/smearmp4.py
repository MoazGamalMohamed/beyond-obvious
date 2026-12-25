# smearmp4.py VIDEO : same smear test on a finished video, odd frames only
import sys,subprocess,numpy as np
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','crop=1920:760:0:0,scale=480:190:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,190,480)
def S(x):
    x=x.astype(np.float32); e=np.abs(np.diff(x,axis=1,prepend=x[:,:1]))+np.abs(np.diff(x,axis=0,prepend=x[:1])); return e[:168].reshape(7,24,20,24).mean((1,3))
s=[S(x) for x in a]; o=[]
for f in range(1,len(s)-1):
    m=np.minimum(s[f-1],s[f+1]); l=((m-s[f])*(m>2)).max()
    if l>5: o.append((f,round(float(l),1)))
print(sys.argv[1][10:15],len(a),sorted(o,key=lambda r:-r[1])[:20])
