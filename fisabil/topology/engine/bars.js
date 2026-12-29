// node bars.js : which 10 s pieces of the film show a fraction, a root or an h-bar inside an Arabic line (a rule in the outline of an A item)? Reads BUILD and TMPD like blank.js; prints the numbers of the pieces and the lines.
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const B = process.env.BUILD, L = Object.entries(JSON.parse(fs.readFileSync(process.env.TMPD + '/tl.json')).lines).map(([k, v]) => [v.s, k]).sort((a, b) => a[0] - b[0]);
  const br = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await br.newPage({ viewport: { width: 200, height: 120 } }); await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' });
  const E = await p.evaluate(async () => {
    await LEC.init(.05); const out = [], R = /\{m\|[^`]*\\(frac|tfrac|dfrac|sqrt|hbar|overline|underline)/; let bad = 0;
    for (let t = .05; t < LEC.dur; t += .25) { let l; try { l = LEC.layout(t); } catch (e) { bad++; await LEC.init(.05); continue; } if (l.some(q => R.test(q[0]) && q[2] > .004)) out.push(t); }
    return { out, bad, dur: LEC.dur };
  });
  const s = new Set(); for (const t of E.out) for (const d of [-.25, 0, .25]) s.add(Math.floor(Math.max(0, t + d) / 10)); const l = new Set(E.out.map(t => L.filter(x => x[0] <= t + .1).pop()?.[1]));
  console.log(JSON.stringify({ pieces: [...s].filter(k => k * 10 < E.dur).sort((a, b) => a - b), lines: [...l], bad: E.bad, dur: E.dur })); await br.close();
})();
