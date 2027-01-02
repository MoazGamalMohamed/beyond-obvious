# st.sh 106 [times] : bundle + two looks at every line -> st/e106.jpg
cd /home/user/inv; n=$1; npx esbuild src/e$n.js --bundle --outfile=out/e$n.js --format=iife --global-name=SH --alias:timeline=./tl$n.json --alias:three=./node_modules/three --log-level=error || exit 1
T=${2:-$(python3 -c "
import json
L=json.load(open('tl$n.json'))['lines'];print(' '.join(['0']+['%.2f'%(l['s']+q*(l['e']-l['s'])) for l in L.values() for q in (.3,.92)]))")}
rm -rf st/e$n; mkdir -p st/e$n; timeout 170 node stills.js e$n st/e$n/s ${SC:-.3} $T 2>&1 | grep -iE "err|dur|cap" ; cd st/e$n; montage $(ls s_*.jpg | sort -t_ -k2 -n) -tile ${TI:-8}x -geometry 240x+3+3 ../e$n.jpg
