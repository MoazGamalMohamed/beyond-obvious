# at.sh OUT.jpg "shot:f,f;shot:f"  -> film pictures at shares of a shot
cd /tmp/w/r4; T=$(node -e "
const T=JSON.parse(require('fs').readFileSync('timeline.json')).shots;console.log('$2'.split(';').flatMap(q=>{const [n,f]=q.split(':'),s=T.find(x=>x.shot==n);return f.split(',').map(x=>(s.a+(s.e-s.a)*x).toFixed(2))}).join(','))"); COLS=${COLS:-3} TW=${TW:-640} timeout 110 node film.js $1 ${SC:-.33} $T
