# sh.sh DIR : contact sheets of 24, 4 across
python3 - "$1" <<'P'
from PIL import Image
import glob,sys
d=sys.argv[1];F=sorted(glob.glob(d+'/*.jpg'));import os
for p in glob.glob(d+'_*.jpg'): os.remove(p)
for k in range(0,len(F),24):
    I=[Image.open(f).resize((480,270)) for f in F[k:k+24]];S=Image.new('RGB',(484*4,274*((len(I)+3)//4)))
    for i,x in enumerate(I): S.paste(x,((i%4)*484,(i//4)*274))
    S.save(f'{d}_{k//24}.jpg',quality=88)
print(len(F))
P
