import sys,glob
from PIL import Image
d,o=sys.argv[1:3];c=int(sys.argv[3]) if len(sys.argv)>3 else 3
F=sorted(glob.glob(d+'/*.jpg'));I=[Image.open(f) for f in F];w,h=I[0].size;S=Image.new('RGB',(w*c+4*c,(h+4)*((len(I)+c-1)//c)))
for i,x in enumerate(I): S.paste(x,((i%c)*(w+4),(i//c)*(h+4)))
S.save(o,quality=88)
