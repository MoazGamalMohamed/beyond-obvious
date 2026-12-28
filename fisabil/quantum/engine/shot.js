// node shot.js OUT.jpg "116:.5,117,120:w3,=93.5" [scale] : contact sheet of finished pictures at given lines (id[:share|:wN]) or seconds (=t). COLS, TW, KEEP as wanted.
const { chromium } = require('playwright'), fs = require('fs'), { execSync } = require('child_process');
(async () => {
  const [o, list, sc = '.5'] = process.argv.slice(2), B = process.env.BUILD || '/home/user/work/eng/dist', D = fs.mkdtempSync('/tmp/sh_');
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), Q = list.split(','); let nx = 0;
  await Promise.all(Array.from({ length: Math.min(+(process.env.TH || 2), Q.length) }, async () => {
    const p = await br.newPage(); p.on('pageerror', e => console.log('[err]', e.message.slice(0, 500))); p.on('console', m => m.type() === 'error' && console.log('[c]', m.text().slice(0, 400)));
    await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(s => LEC.init(s), +sc);
    while (nx < Q.length) { const i = nx++, a = Date.now(); const d = await p.evaluate(s => { const [id, f] = s.split(':'); const t = s[0] === '=' ? +s.slice(1) : LEC.at(id, f ? (f[0] === 'w' || f === 'e' ? f : +f) : .98); return LEC.frame(t, .92); }, Q[i]).catch(e => (console.log(Q[i], e.message.slice(0, 600)), null)); const fn = `${D}/${String(i).padStart(3, '0')}.jpg`; if (d) fs.writeFileSync(fn, Buffer.from(d.split(',')[1], 'base64')); else execSync(`ffmpeg -v error -y -f lavfi -i color=red:s=${Math.round(1920 * sc)}x${Math.round(1080 * sc)} -frames:v 1 ${fn}`); if (process.env.V) console.log(Q[i], Date.now() - a, 'ms'); }
  }));
  await br.close(); const n = Q.length, c = +(process.env.COLS || Math.min(3, n)); if (process.env.KEEP) execSync(`mkdir -p ${process.env.KEEP}; cp ${D}/* ${process.env.KEEP}`);
  execSync(`ffmpeg -v error -y -framerate 1 -i ${D}/%03d.jpg -vf "scale=${process.env.TW || 640}:-2,tile=${c}x${Math.ceil(n / c)}:padding=6" -frames:v 1 -q:v 3 ${o}`); fs.rmSync(D, { recursive: true });
})();
