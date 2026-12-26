# sheet.py N : all stills of film N (rs.sh fa fb fc) on two or three sheets, 8 in a row
import sys,glob
from PIL import Image
n=sys.argv[1];T=[]
for k in 'abc':
    for f in sorted(glob.glob(f'/tmp/s{n}_f{k}_[0-9].jpg')):
        im=Image.open(f);w,h=484,274
        for r in range(im.height//h):
            for c in range(4):
                t=im.crop((c*w,r*h,(c+1)*w,(r+1)*h))
                if t.resize((8,8)).convert('L').getextrema()[1]>3: T.append(t.resize((242,137)))
P=104
for p in range(0,len(T),P):
    S=T[p:p+P];o=Image.new('RGB',(1936,137*((len(S)+7)//8)))
    for i,t in enumerate(S): o.paste(t,((i%8)*242,(i//8)*137))
    o.save(f'/tmp/sheet{n}_{p//P}.jpg',quality=82);print(o.size,len(S))
