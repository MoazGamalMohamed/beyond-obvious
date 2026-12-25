// node ends.js [OUT.jpg PART PARTS] : last moment of every board page. Prints writings that are still being written when their page leaves, or were finished less than .9 s before; with OUT it makes a contact sheet of these moments (part PART of PARTS). COLS, TW as in shot.js
const { chromium } = require('playwright'), fs = require('fs'), { execSync } = require('child_process');
(async () => {
  const [o, part = 0, parts = 1] = process.argv.slice(2), B = process.env.BUILD || '/home/user/work/eng/dist', br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage();
  p.on('pageerror', e => console.log('[err]', e.message.slice(0, 500))); await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(() => LEC.init(.5));
  const S = await p.evaluate(() => LEC.list()), n = Math.ceil(S.length / parts), Q = S.slice(part * n, (+part + 1) * n), D = fs.mkdtempSync('/tmp/en_'); let k = 0;
  for (const [name, a, b] of Q) {
    const t = b - .06, [L, E] = await p.evaluate(([t, u]) => [LEC.layout(t), LEC.layout(u)], [t, Math.max(a, b - .9)]), late = new Set(E.filter(x => x[3] < .97 && x[0].length > 12).map(x => x[0])); const T = L.filter(x => x[3] > .01 && x[2] > .1 && x[3] >= .97 && late.has(x[0])); let f = 0; for (const x of L) if (x[3] > .01 && x[2] > .1 && x[3] < .97) console.log(name.padEnd(10), t.toFixed(1), 'written to', x[3], ' ', x[0].slice(0, 90));
    if (T.length) { for (let u = b - .8; u < b && !f; u += .1) { const G = await p.evaluate(u => LEC.layout(u), u); if (T.every(x => G.some(y => y[0] === x[0] && y[3] >= .97))) f = u; } console.log(name.padEnd(10), t.toFixed(1), `${(b - (f || b)).toFixed(1)} s to read`, ' ', T.map(x => x[0].slice(0, 50)).join(' | ')); }
    if (o) fs.writeFileSync(`${D}/${String(k++).padStart(3, '0')}.jpg`, Buffer.from((await p.evaluate(t => LEC.frame(t, .92), t)).split(',')[1], 'base64'));
  }
  await br.close(); if (o) { const c = +(process.env.COLS || 4); console.log(Q.map(([x, a, b], i) => `${i + 1}:${x}@${b.toFixed(0)}`).join(' ')); execSync(`ffmpeg -v error -y -framerate 1 -i ${D}/%03d.jpg -vf "scale=${process.env.TW || 480}:-2,tile=${c}x${Math.ceil(k / c)}:padding=6" -frames:v 1 -q:v 3 ${o}`); } fs.rmSync(D, { recursive: true });
})();
