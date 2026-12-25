# stl.sh BUNDLE CASE TL OUT "line numbers" fracs scale : stills of every shot that starts inside the named lines (and the pause after them)
cd /home/user/anim; IDS=$(python3 - "$2/$3" "$5" <<'P'
import json,sys
L=sorted(json.load(open(sys.argv[1]))['lines'],key=lambda l:l['t0']);w=set(map(int,sys.argv[2].split()));r=[]
for i,l in enumerate(L):
    if l['i'] in w: r.append(f"{(l['t0']-.15 if i else -1):.3f}:{(L[i+1]['t0'] if i+1<len(L) else 1e9)-.15:.3f}")
print(' '.join(r))
P
); cat > /tmp/stl_$$.js <<'J'
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const [,,B,tl,out,rs,fr,sc]=process.argv;const b=await chromium.launch({args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:800,height:450}});p.on('console',m=>{const t=m.text();if(!/GPU stall|LookAt/.test(t))console.log(t.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://127.0.0.1:8123/page.html');await p.addScriptTag({url:'/out/'+B+'.js'});const r=await p.evaluate(([s,t])=>boot(s,t),[+sc,tl]);fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});const R=rs.split(' ').map(x=>x.split(':').map(Number));for(const [k,[s,e]] of r.shots.entries()){if(!R.some(([a,c])=>s>=a&&s<c))continue;for(const q of fr.split(',')){const t=s+(e-s)*q;try{const u=await p.evaluate(f=>shoot(f,.85),Math.round(t*24));fs.writeFileSync(`${out}/s${String(k).padStart(3,'0')}_${q}.jpg`,Buffer.from(u.split(',')[1],'base64'));}catch(er){console.log('FAIL',k,String(er).slice(0,500))}}}console.log('n',r.shots.length);await b.close()})()
J
NODE_PATH=$(npm root -g) node /tmp/stl_$$.js "$1" "$3" "$4" "$IDS" "$6" ${7:-.4}; bash sheet.sh $4
