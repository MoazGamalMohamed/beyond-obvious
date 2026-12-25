// node starts.js [FROM TO] : does any page break? Draws (very small) every page at the first moments, at every frame of its first half second (30 a second, as render.js does) and round the start and the end of each of its lines, and prints each error with its page and time. TMPD = folder of tl.json
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [from = 0, to = 1e9] = process.argv.slice(2).map(Number), B = process.env.BUILD || '/home/user/work/eng/dist', LN = Object.values(JSON.parse(fs.readFileSync(process.env.TMPD + '/tl.json')).lines).map(l => [l.s, l.e]), br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage();
  await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(() => LEC.init(.1));
  const S = (await p.evaluate(() => LEC.list())).filter(x => x[2] > from && x[1] < to && !/3d/.test(x[0])); let n = 0, bad = 0;
  for (const [name, a, b] of S) {
    const T = new Set([a + 1e-4, a + 1e-3, b - 1e-3]); for (let k = Math.ceil(a * 30); k < a * 30 + 15 && k / 30 < b; k++) T.add(k / 30); for (const l of LN) for (const u of l) for (const d of [-.02, -.001, .001, .02]) if (u + d > a && u + d < b) T.add(u + d);
    const E = await p.evaluate(T => { const E = []; for (const t of T) { try { LEC.draw(t); } catch (e) { E.push([t, String(e).slice(0, 160)]); LEC.init(.1); } } return E; }, [...T]); n += T.size; if (E.length) bad++; for (const [t, e] of E.slice(0, 3)) console.log(name.padEnd(12), t.toFixed(3), e);
  }
  console.log(`${S.length} pages, ${n} moments, ${bad} pages with errors`); await br.close();
})();
