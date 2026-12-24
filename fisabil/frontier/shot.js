// node shot.js bundle.html-entry out.jpg scale [evalArgs...]  -> one still per arg
const { chromium } = require('/opt/node22/lib/node_modules/playwright'), fs = require('fs'), http = require('http'), path = require('path'), es = require('esbuild');
(async () => {
  const [ent, outp, sc, ...a] = process.argv.slice(2); es.buildSync({ entryPoints: [ent], bundle: true, outfile: `/tmp/w/r/dist/${path.basename(ent, '.js')}.js`, format: 'iife', logLevel: 'error' });
  const srv = http.createServer((q, r) => { const p = q.url === '/' ? null : path.join('/tmp/w/r', decodeURIComponent(q.url.split('?')[0])); if (!p) { r.setHeader('content-type', 'text/html'); return r.end(`<style>@font-face{font-family:Cairo;src:url(/fonts/cairo.ttf);font-weight:200 1000}@font-face{font-family:Taj;src:url(/fonts/Tajawal-ExtraBold.ttf)}@font-face{font-family:Lalezar;src:url(/fonts/Lalezar-Regular.ttf)}</style><script src="/dist/${path.basename(ent, '.js')}.js"></script>`); } fs.existsSync(p) ? fs.createReadStream(p).pipe(r) : (r.statusCode = 404, r.end()); }).listen(0);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('console', m => /error|warn/i.test(m.type()) && !/GPU stall|GL Driver/.test(m.text()) && console.log('[page]', m.text().slice(0, 900))); p.on('pageerror', e => console.log('[err]', e.stack.slice(0, 900)));
  await p.goto(`http://localhost:${srv.address().port}/`); await p.evaluate(s => init(s), +sc);
  for (const [i, x] of a.entries()) { const t0 = Date.now(), d = await p.evaluate(x => frame(...x.split(',').map(Number)), x); fs.writeFileSync(outp.replace('.jpg', a.length > 1 ? `_${i}.jpg` : '.jpg'), Buffer.from(d.split(',')[1], 'base64')); console.log(x, Date.now() - t0, 'ms'); }
  await b.close(); srv.close();
})().catch(e => { console.log(e.message.slice(0, 1500)); process.exit(1); });
