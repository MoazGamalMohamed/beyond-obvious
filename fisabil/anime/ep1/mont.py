# mont.py OUT.jpg COLS WIDTH files... : contact sheet of pictures
import sys,math
from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:];I=[Image.open(f).convert('RGB') for f in F];h=round(w*I[0].height/I[0].width)
S=Image.new('RGB',(c*w,math.ceil(len(I)/c)*h))
for i,m in enumerate(I): S.paste(m.resize((w-3,h-3)),((i%c)*w,(i//c)*h))
S.save(o,quality=85)
