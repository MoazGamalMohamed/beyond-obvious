import glob,re,sys
from PIL import Image,ImageDraw
d,t0,st,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];per=int(sys.argv[5]) if len(sys.argv)>5 else 54
F=sorted(glob.glob(d+'/*.jpg'),key=lambda f:int(re.findall(r's(\d+)\.',f)[0]))
for k in range(0,len(F),per):
    c=6;I=F[k:k+per];S=Image.new('RGB',(330*c,187*((len(I)+c-1)//c)))
    for i,f in enumerate(I): x=Image.open(f).resize((326,183));n=int(re.findall(r's(\d+)\.',f)[0]);ImageDraw.Draw(x).text((3,3),f'{t0+st*n:.1f}',fill='white',stroke_width=2,stroke_fill='black');S.paste(x,((i%c)*330,(i//c)*187))
    S.save(f'{out}{k//per}.jpg',quality=86)
