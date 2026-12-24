// node render.js FROM TO [step]  -> /tmp/w/fr/00000.jpg ...  (skips frames that exist)
const { chromium } = require('/opt/node22/lib/node_modules/playwright'), fs = require('fs'), http = require('http'), path = require('path');
(async () => {
  const [a, b, step = 1] = process.argv.slice(2).map(Number); const O = process.env.OUT || '/tmp/w/fr'; fs.mkdirSync(O, { recursive: true });
  const srv = http.createServer((q, r) => { const p = q.url === '/' ? null : path.join('/tmp/w/r', decodeURIComponent(q.url.split('?')[0])); if (!p) { r.setHeader('content-type', 'text/html'); return r.end(`<style>@font-face{font-family:Cairo;src:url(/fonts/cairo.ttf);font-weight:200 1000}@font-face{font-family:Lalezar;src:url(/fonts/Lalezar-Regular.ttf)}</style><script src="/dist/main.js"></script>`); } fs.existsSync(p) ? fs.createReadStream(p).pipe(r) : (r.statusCode = 404, r.end()); }).listen(0);
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => console.log('[err]', e.stack.slice(0, 500))); await p.goto(`http://localhost:${srv.address().port}/`); await p.evaluate(() => init(1));
  const t0 = Date.now(); let n = 0; for (let i = a; i < b; i += step) { const f = `${O}/${String(i).padStart(5, '0')}.jpg`; if (fs.existsSync(f)) continue; const d = await p.evaluate(t => frame(t, .95), i / 30); fs.writeFileSync(f + '.t', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(f + '.t', f); if (++n % 25 === 0) console.log(i, ((Date.now() - t0) / n | 0) + ' ms/frame'); }
  console.log('done', a, b, n, ((Date.now() - t0) / 1000 | 0) + ' s'); await br.close(); srv.close();
})().catch(e => { console.log(e.message.slice(0, 800)); process.exit(1); });
