#!/bin/bash
cd /tmp/w/r; ./sheet.sh main .4 4 "$@" && /tmp/w/v/bin/python -c "
from PIL import Image as I
a=I.open('/tmp/w/t.jpg');a.resize((2000,int(a.height*2000/a.width))).save('/tmp/w/t.jpg',quality=88)"
