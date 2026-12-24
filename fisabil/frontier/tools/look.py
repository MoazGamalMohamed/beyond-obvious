import sys,os
from PIL import Image as I
f=[]
for q in sys.argv[1:]: a,b,n=map(int,q.split(','));f+=[int(a+(b-a)*i/max(1,n-1)) for i in range(n)]
f=[x for x in f if os.path.exists(f'/tmp/w/fr/{x:05d}.jpg')];o=I.new('RGB',(2000,282*-(-len(f)//4)))
for i,p in enumerate(f): o.paste(I.open(f'/tmp/w/fr/{p:05d}.jpg').resize((500,281)),(i%4*500,i//4*282))
o.save('/tmp/w/t.jpg',quality=88);print(f)
