// node L/scan.js N... : calls every drawing around each line start (-.1 .. +.3) and every .5 s; prints errors only
const{chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');const{execSync}=require('child_process');
(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const n of process.argv.slice(2)){if(!fs.existsSync(`src/e${n}.js`))continue;execSync(`npx esbuild src/e${n}.js --bundle --outfile=out/s${n}.js --format=iife --global-name=SH --alias:timeline=./tl${n}.json --alias:three=./node_modules/three --log-level=error`);
const d=JSON.parse(fs.readFileSync(`tl${n}.json`));const T=[];for(const l of Object.values(d.lines))for(const q of[-.1,-.07,-.03,0,.05,.15,.3])T.push(l.s+q);for(let t=0;t<d.dur;t+=.8)T.push(t);
const p=await br.newPage();await p.goto('file:///home/user/inv/out/index.html');await p.addScriptTag({path:`out/s${n}.js`});await p.evaluate(s=>SH.init(s,'file:///home/user/inv/out'),.1);
const r=await p.evaluate(T=>{const E=[];for(const t of T.filter(t=>t>=0).sort((a,b)=>a-b))try{SH.frame(t,.3)}catch(e){E.push(t.toFixed(2)+' '+e.message)}return E},T);console.log(n,r.length?r.slice(0,4):'ok');await p.close();fs.unlinkSync(`out/s${n}.js`)}await br.close()})()
