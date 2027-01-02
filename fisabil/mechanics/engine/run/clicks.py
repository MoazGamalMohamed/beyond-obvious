# clicks.py MIX.wav FILM.mp4 : largest difference between the mix and the sound in the film, 10 ms windows
import subprocess,numpy as np,sys
g=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,'f4').reshape(-1,2)
a,b=g(sys.argv[1]),g(sys.argv[2]); n=min(len(a),len(b))//480*480
d=np.abs(a[:n]-b[:n]).max(1).reshape(-1,480).max(1); i=np.argsort(-d)[:4]
print(sys.argv[2],[(round(float(k)/100,2),round(float(20*np.log10(d[k]+1e-9)),1)) for k in i])
