// node layout.js [step] [from] [to] : goes through the lecture and reports writing that leaves the safe part of the picture or lies on other writing.
// Only writing is watched (not curves); a pair is reported once, with the time it was seen first and how long it lasted.
const { chromium } = require('playwright'); const [st = '.5', from = '0', to = '0'] = process.argv.slice(2), B = process.env.BUILD || '/home/user/work/eng/dist', X0 = 34, X1 = 1886, Y0 = 4, Y1 = 1068;
(async () => {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => console.log('[err]', e.message.slice(0, 500)));
  await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(s => LEC.init(s), .1); const S = await p.evaluate(() => LEC.list()), dur = await p.evaluate(() => LEC.dur), seen = new Map(), skip = /3d|goat/;
  const add = (k, t, sc, x) => { const o = seen.get(k); if (!o) seen.set(k, { t, e: t, n: 1, sc, x }); else { o.e = t; o.n++; if (x.v > o.x.v) o.x = x; } };
  for (let t = +from; t < (+to || dur); t += +st) {
    const s = S.find(q => t >= q[1] && t < q[2]); if (!s || skip.test(s[0]) || t < s[1] + .5) continue; const L = (await p.evaluate(t => LEC.layout(t), t)).filter(q => q[2] > .45 && q[3] > .3);
    for (const [n, b] of L) { const v = Math.max(X0 - b[0], b[2] - X1, Y0 - b[1], b[3] - Y1); if (v > 0) add('OUT ' + s[0] + ' ' + n, t, s[0], { v, w: `outside by ${Math.round(v)}  [${b}]  ${n}` }); }
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const a = L[i][1], b = L[j][1], w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), h = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); if (w > 5 && h > 5 && L[i][0].length + L[j][0].length > 3) { const small = Math.min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])), v = w * h / small; if (v > .03 || h > 14) add('HIT ' + s[0] + ' ' + L[i][0] + ' | ' + L[j][0], t, s[0], { v, w: `overlap ${Math.round(w)}x${Math.round(h)} at ${Math.round(Math.max(a[0], b[0]))},${Math.round(Math.max(a[1], b[1]))}  ${L[i][0]}  <>  ${L[j][0]}` }); } }
  }
  for (const o of [...seen.values()].sort((a, b) => a.t - b.t)) console.log(`${o.sc.padEnd(9)} ${o.t.toFixed(1)}-${o.e.toFixed(1)} (${o.n})  ${o.x.w}`); console.log(seen.size, 'reports'); await br.close();
})();
