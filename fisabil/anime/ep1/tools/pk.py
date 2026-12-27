import sys,glob,numpy as np
from PIL import Image
for p in sorted(sum([glob.glob(d+'/*.jpg') for d in sys.argv[1:]],[])):
    x=np.asarray(Image.open(p).convert('RGB').resize((160,90)),np.float32)/255
    mx=x.max(-1);mn=x.min(-1);d=mx-mn+1e-6;r,g,bb=x[...,0],x[...,1],x[...,2]
    h=np.where(mx==r,((g-bb)/d)%6,np.where(mx==g,(bb-r)/d+2,(r-g)/d+4))*60;s=d/(mx+1e-6)
    pk=((h>300)&(h<350)&(s>.28)&(mx>.6)).mean();lb=((h>180)&(h<250)&(s>.25)&(mx>.5)).mean();ye=((h>38)&(h<65)&(s>.5)&(mx>.6)).mean();pu=((h>250)&(h<=300)&(s>.3)&(mx>.4)).mean()
    if pk>.01 or pu>.05: print(p,f'pk{pk:.3f} lb{lb:.3f} ye{ye:.3f} pu{pu:.3f}')
