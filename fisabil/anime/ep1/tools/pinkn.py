import subprocess,sys,numpy as np
F=sys.argv[1];a,b=map(float,sys.argv[2:4]); W,H=160,90
p=subprocess.run(['ffmpeg','-v','error','-threads','1','-skip_frame','nokey','-ss',str(a),'-to',str(b),'-i',F,'-an','-vsync','0','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
f=np.frombuffer(p,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255
n=0
for i,x in enumerate(f):
    mx=x.max(-1);mn=x.min(-1);d=mx-mn+1e-6;r,g,bb=x[...,0],x[...,1],x[...,2]
    h=np.where(mx==r,((g-bb)/d)%6,np.where(mx==g,(bb-r)/d+2,(r-g)/d+4))*60;s=d/(mx+1e-6)
    pk=((h>300)&(h<350)&(s>.28)&(mx>.6)).mean();pu=((h>250)&(h<=300)&(s>.3)&(mx>.4)).mean()
    if pk>.02 or pu>.05: print(f'{a}+{i} pink {pk:.3f} purple {pu:.3f}');n+=1
print(a,'frames',len(f),'flagged',n)
