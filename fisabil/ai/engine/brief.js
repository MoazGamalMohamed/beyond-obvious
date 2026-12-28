// node brief.js [seconds] [workers] : writing that is complete for less than the given time (default 1.3 s) before it disappears (pages shared among the workers)
const { chromium } = require('playwright'); const need = +(process.argv[2] || 1.3), N = +(process.argv[3] || 3), st = .25, B = process.env.BUILD;
(async () => {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), out = []; let nx = 0, S = null;
  await Promise.all(Array.from({ length: N }, async () => { const p = await br.newPage(); p.on('pageerror', e => console.log('[err]', e.message.slice(0, 300))); await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(s => LEC.init(s), .1); S = S || await p.evaluate(() => LEC.list());
    while (nx < S.length) { const s = S[nx++], M = new Map(); if (/3d|goat/.test(s[0])) continue; const all = await p.evaluate(([a, b, st]) => { const r = []; for (let t = a; t < b; t += st) r.push([t, LEC.layout(t).map(q => [q[0], q[2], q[3]])]); return r; }, [s[1] + .55, s[2], st]);
      for (const [t, L] of all) for (const [n, a, f] of L) { if (a < .3) continue; const o = M.get(n) || { z: t, full: null }; o.z = t; if (f > .97 && o.full === null) o.full = t; M.set(n, o); }
      for (const [n, o] of M) { const d = o.full === null ? 0 : o.z + st - o.full; if (d < need) out.push([o.z, `${s[0].padEnd(9)} until ${o.z.toFixed(1)}  complete for ${d.toFixed(2)} s  ${n.slice(0, 110)}`]); } } }));
  out.sort((a, b) => a[0] - b[0]).forEach(o => console.log(o[1])); console.log(out.length, 'short'); await br.close();
})();
