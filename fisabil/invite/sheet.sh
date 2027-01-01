# sheet.sh BUNDLE N [times] : two looks at every line, as one picture st/BUNDLE.jpg
cd /home/user/inv; sh b.sh $1 $2 || exit 1; T=${3:-$(python3 -c "
import json
L=json.load(open('tl$2.json'))['lines'];print(' '.join(['0']+['%.2f'%(l['s']+q*(l['e']-l['s'])) for l in L.values() for q in (.25,.88)]))")}
rm -rf st/$1; mkdir -p st/$1; timeout 150 node stills.js $1 st/$1/s ${SC:-.4} $T 2>&1 | grep -iE "err|dur" ; cd st/$1; montage $(ls s_*.jpg | sort -t_ -k2 -n) -tile 9x -geometry 220x+3+3 ../$1.jpg
