import glob,shutil,os,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageFilter
def go(a):
    n,p=a; im=Image.open(p).convert('RGB'); h,s,v=[np.asarray(c).astype(int) for c in im.convert('HSV').split()]
    H,W=h.shape; X=np.arange(W)[None,:]; hh=(h+40)%256-40
    if n=='z1':
        m=(hh>-20)&(hh<22)&(s>48)&(s<160)&(v>60)&(X<W*.525)&(X>W*.30); h2=np.where(m,19,h); s2=np.where(m,np.clip(s*1.9,0,215),s)
    else:
        m=(hh>-40)&(hh<9)&(s<175)&(s>50)&(v>60); h2=np.where(m,12+(hh-9)*.08,h); s2=np.where(m,np.clip(s*1.12,0,255),s)
    a=Image.merge('HSV',[Image.fromarray(c.astype('uint8')) for c in (h2,s2,v)]).convert('RGB')
    im.paste(a,(0,0),Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5 if n=='z1' else 4))); im.save(f'/tmp/cut/{n}/'+os.path.basename(p),quality=95)
J=[]
for n in ('z1','z4','z5'):
    B='/tmp/v2/orig_'+n
    if not os.path.exists(B): shutil.copytree('/tmp/cut/'+n,B)
    J+=[(n,p) for p in sorted(glob.glob(B+'/*.jpg'))[:16]]
Pool(2).map(go,J)
im=Image.new('RGB',(1920,1080))
for i,n in enumerate(['z4/000','z1/010','z5/000','z4/012']): im.paste(Image.open(f'/tmp/cut/{n}.jpg').resize((960,540)),((i%2)*960,(i//2)*540))
im.save('/tmp/v2/z45.jpg')
