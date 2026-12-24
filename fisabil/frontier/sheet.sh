#!/bin/bash
# sheet.sh entry scale cols args...  -> /tmp/w/t.jpg
E=$1;S=$2;N=$3;shift 3;rm -f /tmp/w/t_*.jpg; timeout 150 node shot.js src/$E.js /tmp/w/t.jpg $S "$@" && /tmp/w/v/bin/python - $N <<'P'
import glob,sys;from PIL import Image as I
n=int(sys.argv[1]);f=sorted(glob.glob('/tmp/w/t_*.jpg'),key=lambda p:int(p.split('_')[-1][:-4]));a=[I.open(x) for x in f];w,h=a[0].size;o=I.new('RGB',(w*n,h*-(-len(a)//n)))
for i,x in enumerate(a):o.paste(x,(i%n*w,i//n*h))
o.save('/tmp/w/t.jpg',quality=90)
P
