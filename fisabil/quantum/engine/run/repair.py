# repair.py MIX FILM : prints  max_dB  share of windows above -30 dB
import subprocess,numpy as np,sys
g=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,'f4').reshape(-1,2)
a,b=g(sys.argv[1]),g(sys.argv[2]); L=min(len(a),len(b)); n=L//480*480
d=np.abs(a[:n]-b[:n]).max(1).reshape(-1,480).max(1)+1e-9; k=int(d.argmax())
print(round(float(20*np.log10(d[k])),1),round(float((d>.0316).mean()),5),round(k/100,2),abs(len(a)-len(b))<4800)
