// node work.js [shot shot ...]  -> /tmp/w/fr9/00000.jpg ...  Several of these can run side by side: each takes the next free shot (biggest first). Frames that exist are kept.
const { chromium } = require('/opt/node22/lib/node_modules/playwright'), fs = require('fs'), http = require('http'), path = require('path'); const O = process.env.OUT || '/tmp/w/fr8', LK = O + '/lock', only = process.argv.slice(2);
(async () => {
  fs.mkdirSync(LK, { recursive: true }); const TL = JSON.parse(fs.readFileSync(__dirname + '/timeline.json')), S = TL.shots, N = Math.ceil(TL.E * 30), own = i => S.findIndex((q, k) => i / 30 < q.e - 1e-4 || k === S.length - 1), F = S.map(() => []); for (let i = 0; i < N; i++) F[own(i)].push(i);
  const cost = { inside: 2.7, cathedral: 2.8, fall: 1.7, dawn: 1.6, dewback: 1.7, you: 1.8, virus: 1.6, roadend: 1.4, years: 1.3, surf: 1.3, storm: 1.2, balloon: 1.2, galaxy: 1.3, finale: 2, lab: 1, blood: 1.1, chip: 1.3, seadawn: 1.2 }, Q = S.map((q, k) => k).sort((a, b) => F[b].length * (cost[S[b].shot] ?? .6) - F[a].length * (cost[S[a].shot] ?? .6)).filter(k => !only.length || only.includes(S[k].shot));
  const srv = http.createServer((q, r) => { const p = q.url === '/' ? null : path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); if (!p) { r.setHeader('content-type', 'text/html'); return r.end(`<style>@font-face{font-family:Cairo;src:url(/fonts/cairo.ttf);font-weight:200 1000}@font-face{font-family:Lalezar;src:url(/fonts/Lalezar-Regular.ttf)}@font-face{font-family:ArefRuqaa;src:url(/fonts/ArefRuqaa-Regular.ttf);font-weight:400}@font-face{font-family:ArefRuqaa;src:url(/fonts/ArefRuqaa-Bold.ttf);font-weight:700}</style><script src="/dist/main.js"></script>`); } fs.existsSync(p) ? fs.createReadStream(p).pipe(r) : (r.statusCode = 404, r.end()); }).listen(0);
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const k of Q) {
    try { fs.mkdirSync(`${LK}/${S[k].shot}`); } catch { continue; } const L = F[k].filter(i => !fs.existsSync(`${O}/${String(i).padStart(5, '0')}.jpg`)); if (!L.length) continue; const t0 = Date.now();
    const p = await br.newPage(); p.on('pageerror', e => console.log('[err]', S[k].shot, e.message.slice(0, 300))); await p.goto(`http://localhost:${srv.address().port}/`); await p.evaluate(() => init(1));
    for (const i of L) { const f = `${O}/${String(i).padStart(5, '0')}.jpg`, d = await p.evaluate(t => frame(t, .95), i / 30); fs.writeFileSync(f + '.t', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(f + '.t', f); }
    await p.close(); console.log(new Date().toISOString().slice(11, 19), S[k].shot, L.length, 'frames', ((Date.now() - t0) / L.length | 0) + ' ms each');
  }
  console.log('done'); await br.close(); srv.close();
})().catch(e => { console.log('[stop]', e.message.slice(0, 600)); process.exit(1); });
