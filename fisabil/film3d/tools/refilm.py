# refilm.py FILM.mp4 OUT.mp4 CODE.. : new scene sounds (sound.wav) under a finished film. Each scene's place is found from the PICTURE (first frames of the scene's full.mp4); the picture is copied untouched.
import sys,subprocess,numpy as np,soundfile as sf
F,O,*C=sys.argv[1:]
def fr(f,t,n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.4f}','-i',f,'-frames:v',str(n),'-vf','scale=96:54','-pix_fmt','gray','-f','rawvideo','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout,np.uint8).reshape(-1,54*96).astype(float)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',F],capture_output=True,text=True).stdout)
y=np.zeros((int(dur*48000),2),np.float32);v=0;end=0
for c in C:
    b,_=sf.read(f'/tmp/film/{c}/sound.wav',dtype='float32');k=max(0,round((v-.7)*24));A=fr(F,k/24+.002,60);B=fr(f'/tmp/film/{c}/full.mp4',0,12);e=[np.abs(A[j:j+12]-B).mean() for j in range(len(A)-12)];j=int(np.argmin(e))
    first=k+j+(1 if k else 0) if False else k+j;t=first/24;o=int(t*48000);n=min(len(b),len(y)-o);y[max(o,0):o+n]=0;y[o:o+n]+=b[:n]
    print(c,'picture at',round(t,3),'err',round(min(e),2),'gap to the last sound ms',round((o-end)/48));end=o+n;v=t+len(b)/48000;assert min(e)<1.5
p=subprocess.run(['ffmpeg','-v','error','-y','-i',F,'-f','f32le','-ac','2','-ar','48000','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',O],input=y.tobytes());print('mux',p.returncode)
