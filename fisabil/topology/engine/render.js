// node render.js OUTDIR [scale] [from] [to]  (seconds): draws the lecture into pieces of 10 s (OUTDIR/p0000.mp4 ...), 30 frames a second. Every piece starts with its own key frame and has the same settings,
// so join.sh puts them together without encoding again. Several can run side by side: each takes the next free piece; a finished piece is kept, a broken one is drawn again. TAKE=ids limits the pieces.
const { chromium } = require('playwright'), fs = require('fs'), { spawn } = require('child_process');
const [O, sc = '1', from = '0', to = '0'] = process.argv.slice(2), B = process.env.BUILD || '/home/user/work/eng/dist', FPS = 30, SEG = 300, CRF = process.env.CRF || '16', id = n => String(n).padStart(4, '0');
(async () => {
  fs.mkdirSync(O + '/lock', { recursive: true });
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const open = async () => { const p = await br.newPage(); p.on('pageerror', e => console.log('[err]', e.message.slice(0, 500))); await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(s => LEC.init(s), +sc); return p; };
  let p = await open(); const dur = await p.evaluate(() => LEC.dur), N = Math.round(dur * FPS), last = Math.ceil(Math.min(N, +to ? +to * FPS : N) / SEG), take = process.env.TAKE ? process.env.TAKE.split(',').map(Number) : null; let done = 0;
  for (let k = Math.floor(+from * FPS / SEG); k < last; k++) {
    if (take && !take.includes(k)) continue; const f = `${O}/p${id(k)}.mp4`; if (fs.existsSync(f)) continue; try { fs.mkdirSync(`${O}/lock/${id(k)}`); } catch { continue; }
    const a = k * SEG, b = Math.min(N, a + SEG), t0 = Date.now(), W = Math.round(1920 * +sc), H = Math.round(1080 * +sc);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', FPS, '-i', '-', '-vf', `scale=${W}:${H}:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p`, '-c:v', 'libx264', '-preset', process.env.PRE || 'fast', '-crf', CRF, '-maxrate', '20M', '-bufsize', '25M', '-g', '150', '-bf', '2',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-threads', '2', '-video_track_timescale', '15360', f + '.t.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
    await p.evaluate(() => { globalThis.LOCKED = 0; }); const keep = `${O}/fr/${id(k)}`; let slow = fs.existsSync(keep);      // slow pages (3D): their frames are kept until the piece is finished, so that a restart of the computer does not lose them
    for (let i = a; i < b; i++) {
      const jpg = `${keep}/${i}.jpg`; let buf;
      if (slow && fs.existsSync(jpg)) buf = fs.readFileSync(jpg); else {
        const t1 = Date.now(), d = await p.evaluate(t => { const f = LEC.frame(t, .95); if (globalThis.LOCKED) throw new Error('this build has no picture ' + globalThis.LOCKED); return f; }, i / FPS); buf = Buffer.from(d.slice(d.indexOf(',') + 1), 'base64');
        if (Date.now() - t1 > 700) { if (!slow) { fs.mkdirSync(keep, { recursive: true }); slow = true; } fs.writeFileSync(jpg + '.t', buf); fs.renameSync(jpg + '.t', jpg); }
      }
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); const code = await new Promise(r => ff.on('close', r)); if (code) { console.log('[ffmpeg]', k, code); continue; } fs.renameSync(f + '.t.mp4', f); if (slow) fs.rmSync(keep, { recursive: true, force: true });
    console.log(new Date().toISOString().slice(11, 19), 'piece', k, `${b - a} frames, ${(Date.now() - t0) / (b - a) | 0} ms each`); if (++done % 25 === 0) { await p.close(); p = await open(); }      // a fresh page now and then keeps the memory small
  }
  await br.close(); console.log('done');
})().catch(e => { console.log('[stop]', e.message.slice(0, 600)); process.exit(1); });
