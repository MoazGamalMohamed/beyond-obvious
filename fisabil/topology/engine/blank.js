// node blank.js [FROM TO] : how long does the board stay empty? Draws the lecture very small twice a second and prints every span of 2 s or more (env MIN) in which nothing stands below the header, with the line that is being said.
// A teacher wipes the board while he speaks, so one or two seconds are natural; longer spans need an earlier cue. Reads BUILD/index.html, BUILD/main.js and TMPD/tl.json, like starts.js.
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [from = 0, to = 1e9] = process.argv.slice(2).map(Number), MIN = +(process.env.MIN || 2), B = process.env.BUILD || '/home/user/work/eng/dist', L = Object.entries(JSON.parse(fs.readFileSync(process.env.TMPD + '/tl.json')).lines).map(([k, v]) => [v.s, k]).sort((a, b) => a[0] - b[0]);
  const br = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await br.newPage({ viewport: { width: 200, height: 120 } }); await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' });
  const E = await p.evaluate(async ([from, to]) => {
    await LEC.init(.1); const c = document.querySelector('canvas'), g = c.getContext('2d', { willReadFrequently: true }), W = c.width, H = c.height, y0 = Math.round(H * .17), end = Math.min(to, LEC.dur), F = [], T = [];
    for (let t = from + .01; t < end; t += .5) { try { LEC.draw(t); } catch (e) { await LEC.init(.1); continue; } const d = g.getImageData(0, y0, W, H - y0).data, a = new Uint8Array(d.length / 4); for (let i = 0; i < a.length; i++) a[i] = (d[4 * i] * 3 + d[4 * i + 1] * 6 + d[4 * i + 2]) / 10; F.push(a); T.push(t); }
    const n = F[0].length, base = new Uint8Array(n), s = F.filter((_, i) => i % Math.max(1, Math.floor(F.length / 240)) === 0), v = new Uint8Array(s.length); for (let i = 0; i < n; i++) { for (let k = 0; k < s.length; k++) v[k] = s[k][i]; v.sort(); base[i] = v[Math.floor(s.length * .12)]; }
    return F.map((a, j) => { let m = 0; for (let i = 0; i < n; i++) if (a[i] - base[i] > 9) m++; return [T[j], m / n]; });
  }, [from, to]);
  let i = 0, k = 0; while (i < E.length) { let j = i; while (j < E.length && E[j][1] < +(process.env.THR || .0011)) j++; if (j > i) { const a = E[i][0], b = j < E.length ? E[j][0] : E[E.length - 1][0]; if (b - a >= MIN) { k++; const l = L.filter(x => x[0] <= a + .3).pop(); console.log(`${a.toFixed(1)} - ${b.toFixed(1)}  ${(b - a).toFixed(1)} s empty, line ${l ? l[1] : ''}`); } i = j; } else i++; }
  console.log(`${E.length} moments, ${k} empty spans of ${MIN} s or more`); await br.close();
})();
