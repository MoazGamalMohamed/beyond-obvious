import numpy as np;from PIL import Image
z=np.load('sk/all.npz');v=z['v'].reshape(-1,2,3).astype(np.float32);print(v.min((0,1)),v.max((0,1)));m=v.mean(1)
def im(a,b,w=700):
    x=m[:,a];y=m[:,b];s=w/94000;H=np.histogram2d(y*s,x*s,bins=(int(135000*s),w),range=((0,135000*s),(0,w)))[0];return (255*np.log1p(H)/np.log1p(H).max()).astype(np.uint8)
A=[im(0,1),im(0,2),im(1,2)];Image.fromarray(np.concatenate(A,1)).save('sk/look.jpg')
