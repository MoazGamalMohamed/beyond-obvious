import subprocess,sys,numpy as np
a,b=map(float,sys.argv[1:3]); W,H=160,90
p=subprocess.run(['ffmpeg','-v','error','-threads','2','-ss',str(a),'-to',str(b),'-i','/home/user/anim/film.mp4','-an','-vf',f'fps=2,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
f=np.frombuffer(p,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255
for i,x in enumerate(f):
    mx=x.max(-1);mn=x.min(-1);d=mx-mn+1e-6;r,g,bb=x[...,0],x[...,1],x[...,2]
    h=np.where(mx==r,((g-bb)/d)%6,np.where(mx==g,(bb-r)/d+2,(r-g)/d+4))*60;s=d/(mx+1e-6)
    pk=((h>300)&(h<350)&(s>.28)&(mx>.6)).mean();lb=((h>180)&(h<250)&(s>.25)&(mx>.5)).mean();ye=((h>38)&(h<65)&(s>.5)&(mx>.6)).mean();pu=((h>250)&(h<=300)&(s>.3)&(mx>.4)).mean()
    print(f'{a+i/2:.1f} {pk:.3f} {lb:.3f} {ye:.3f} {pu:.3f}')
