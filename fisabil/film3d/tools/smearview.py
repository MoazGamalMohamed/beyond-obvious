import sys,numpy as np
from PIL import Image,ImageDraw
D=sys.argv[1]; F=[int(x) for x in sys.argv[3].split(',')]
def L(f): return np.asarray(Image.open(f'{D}/c_{f:05d}.png').convert('L').resize((480,270),Image.BOX),np.float32)
def B(x): return x[:264].reshape(11,24,20,24).mean((1,3))
def S(x): return B(np.abs(np.diff(x,axis=1,prepend=x[:,:1]))+np.abs(np.diff(x,axis=0,prepend=x[:1])))
W=Image.new('RGB',(4*480,((len(F)+3)//4)*320))
for n,f in enumerate(F):
    s=np.minimum(S(L(f-1)),S(L(f+1)));l=(s-S(L(f)))*(s>2);y,x=np.unravel_index(l.argmax(),l.shape)
    cx,cy=min(max(x*96+48,320),1600),min(max(y*96+48,213),867)
    im=Image.open(f'{D}/c_{f:05d}.png').convert('RGB').crop((cx-320,cy-213,cx+320,cy+213)).resize((478,318));ImageDraw.Draw(im).text((5,5),str(f),fill=(255,0,0),font_size=30);W.paste(im,(n%4*480,n//4*320))
W.save(sys.argv[2])
