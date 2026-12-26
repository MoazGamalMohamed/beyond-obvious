// BUILD=folder node film_scan.js : looks through the film at a tenth of its size, two pictures a second, four pages side by side, and prints {pieces, locked}: the number of 10 s pieces and those that show a picture or a paper cutting
const { chromium } = require('playwright'), B = process.env.BUILD, W = 4;
(async () => {
  const locked = []; let n = 0;
  await Promise.all(Array.from({ length: W }, async (_, i) => {
    const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => console.error('[err]', e.message.slice(0, 300)));
    await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(() => LEC.init(.1)); n = await p.evaluate(() => Math.ceil(Math.round(LEC.dur * 30) / 300));
    for (let k = i; k < n; k += W) if (await p.evaluate(k => { globalThis.LOCKED = 0; for (let i = 0; i <= 20 && !globalThis.LOCKED; i++) LEC.draw(Math.min(LEC.dur - .02, k * 10 + i / 2)); return !!globalThis.LOCKED; }, k)) locked.push(k);
    await br.close();
  }));
  console.log(JSON.stringify({ pieces: n, locked: locked.sort((a, b) => a - b) }));
})().catch(e => { console.error('[stop]', e.message.slice(0, 600)); process.exit(1); });
