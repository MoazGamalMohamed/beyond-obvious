// Render a 3D what-if episode: node render.js EP.js OUT.mp4  (SHARD=k/K renders only the k-th of K frame ranges) | node render.js EP.js --stills OUTDIR t1 t2 ...
// Serves this folder on a local port, drives headless Chromium (software WebGL), steps the episode clock frame by
// frame and pipes JPEG screenshots into ffmpeg. Sound is added afterwards by audio.py.
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');
const ROOT = __dirname;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const [, , EP, OUT, ...rest] = process.argv;

(async () => {
  const srv = http.createServer((q, r) => {
    const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  }).listen(0);
  const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGE', e.message));
  await p.goto(`http://127.0.0.1:${port}/index.html?ep=${EP}`);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  await p.evaluate(() => document.fonts.ready);
  const { dur, fps, meta } = await p.evaluate(() => ({ dur: window.EP.dur, fps: window.EP.fps, meta: window.EP.meta || {} }));
  if (OUT !== '--stills') fs.writeFileSync(OUT + '.json', JSON.stringify(Object.assign({ dur, fps }, meta)));
  if (OUT === '--stills') {
    const dir = rest[0]; fs.mkdirSync(dir, { recursive: true });
    for (const t of rest.slice(1)) {
      await p.evaluate(tt => window.renderFrame(tt), +t);
      await p.screenshot({ path: path.join(dir, `t${(+t).toFixed(2)}.jpg`), type: 'jpeg', quality: 90, timeout: 180000 });
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n = Math.round(dur * fps), t0 = Date.now();
    const [sk, sK] = (process.env.SHARD || '0/1').split('/').map(Number), i0 = Math.round(sk * n / sK), i1 = Math.round((sk + 1) * n / sK);
    for (let i = i0; i < i1; i++) {
      await p.evaluate(tt => window.renderFrame(tt), i / fps);
      const buf = await p.screenshot({ type: 'jpeg', quality: 93, timeout: 180000 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 60 === 0) console.log(`frame ${i}/${n}  ${((Date.now() - t0) / 1000).toFixed(0)} s`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close();
})();
