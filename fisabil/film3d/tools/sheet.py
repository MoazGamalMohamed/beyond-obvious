import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/c_*.png'));w=Image.new('RGB',(1920,360*((len(f)+2)//3)))
for i,p in enumerate(f): w.paste(Image.open(p).convert('RGB').resize((640,360)),(i%3*640,i//3*360))
w.save('/tmp/film/K1/st.jpg')
