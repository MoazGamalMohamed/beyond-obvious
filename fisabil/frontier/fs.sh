#!/bin/bash
# full-size stills of the given frames, side by side
cd /tmp/w/r; rm -rf /tmp/w/ft; for i in "$@"; do OUT=/tmp/w/ft timeout 60 node render.js $i $((i+1)) >/dev/null & [ $(jobs -r | wc -l) -ge 3 ] && wait -n; done; wait
/tmp/w/v/bin/python - <<'P'
import glob;from PIL import Image as I
f=sorted(glob.glob('/tmp/w/ft/*.jpg'));n=3;o=I.new('RGB',(2001,376*-(-len(f)//n)))
for i,p in enumerate(f): o.paste(I.open(p).resize((666,375),I.LANCZOS),(i%n*667,i//n*376))
o.save('/tmp/w/t.jpg',quality=90);print(f)
P
