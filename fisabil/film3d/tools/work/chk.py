import sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import fftconvolve
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','48000','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout,np.float32);print(len(x)/48000)
for c,t in [q.split(':') for q in sys.argv[2:]]:
    a,_=sf.read(f'/tmp/film/{c}/sound.wav',dtype='float32');k=a.mean(1)[48000*4:48000*8];lo=int((float(t)-.5)*48000)+192000;w=x[lo:lo+len(k)+48000];r=fftconvolve(w,k[::-1],'valid');print(c,'late ms',round((lo+int(r.argmax())-192000)/48-float(t)*1000,1))
