// main.js: the whole film 19 («أغرب طرد في العالم») as one function of time: frame(t) -> a finished 1920x1080 picture. Wide-screen (840 lines between black bars) until the wall falls; there the bars open to the full screen.
import * as L from './lib.js'; import * as S3 from './s3.js'; import * as C2 from './c2.js'; import * as A1 from './am1.js'; import * as A2 from './am2.js'; import * as A3 from './am3.js';
const { cl, lerp, ss, lin, io, out, back, elas, PI, TAU } = L, W = 1920, H = 1080; const MK = { ...A1, ...A2, ...A3 }; let f, J, TL, TF, last = -9, cur = ''; const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
const AMB = '#ffc93c', CY = '#7fe3ff', TEAL = '#5ff0dc', font = (s, n = 'Cairo', w = 800) => `${w} ${s}px ${n}`; const KS = 1, RX = () => 1860, LX = () => 60;
// ---------- text helpers (right to left, no vowel marks on screen) ----------
function txt(s, x, y, o = {}) {
  const { size = 60, fam = 'Cairo', w = 800, fill = '#fff', al = 'center', a = 1, st = 0, sc = '#06101c', rot = 0, k = 1, sh = .55 } = o; if (a <= .003 || k <= .003) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(k, k); g.font = font(size, fam, w); g.textAlign = al; g.direction = 'rtl'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round';
  g.shadowColor = `rgba(0,6,16,${sh})`; g.shadowBlur = size * .22; g.shadowOffsetY = size * .05; if (st) { g.lineWidth = st; g.strokeStyle = sc; g.strokeText(s, 0, 0); } g.fillStyle = fill; g.fillText(s, 0, 0); g.restore();
}
// comic title: thick outline, solid shadow
function big(s, x, y, o = {}) { const { size = 170, fill = '#fff', sc = '#7a2400', a = 1, k = 1, rot = 0, fam = 'Lalezar', d = 12 } = o; if (a <= 0 || k <= 0) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(k, k); g.font = font(size, fam, 400); g.textAlign = 'center'; g.direction = 'rtl'; g.lineJoin = 'round'; g.strokeStyle = g.fillStyle = sc; g.lineWidth = size * .13; for (let i = d; i >= 0; i -= 2) g.strokeText(s, -i * .5, i); g.fillStyle = fill; g.fillText(s, 0, 0); g.restore(); }
// small plate for a label: dark glass, one accent bar on the right
function tag(s, x, y, a = 1, o = {}) { if (a <= .003) return; const { col = CY, al = 'right' } = o, size = (o.size ?? 34) * (KS < 1 ? 1.16 : 1); g.save(); g.globalAlpha = a; g.font = font(size, 'Cairo', 700); g.direction = 'rtl'; const w = g.measureText(s).width, p = size * .55, h = size * 1.75, x0 = al === 'right' ? x - w - p * 2 : al === 'left' ? x : x - w / 2 - p; g.fillStyle = 'rgba(4,14,28,.62)'; g.beginPath(); g.roundRect(x0, y, w + p * 2, h, size * .34); g.fill(); g.fillStyle = col; g.beginPath(); g.roundRect(x0 + w + p * 2 - 6, y + h * .22, 6, h * .56, 3); g.fill(); g.fillStyle = '#f4fbff'; g.textAlign = 'right'; g.textBaseline = 'alphabetic'; g.fillText(s, x0 + w + p, y + h * .655); g.restore(); }
const fade = (t, a, b, u = .16, v = .16) => ss(a, a + u, t) * (1 - ss(b - v, b, t)), pop = (t, a) => t < a ? 0 : back(lin(a, a + .28, t), 1.7);
const num = n => Math.round(n).toLocaleString('en-US');
// an arrow bracket for a length
function span(x0, x1, y, a, col = '#fff') { if (a <= 0) return; g.save(); g.globalAlpha = a; g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 5; g.lineCap = 'round'; g.shadowColor = 'rgba(0,6,16,.6)'; g.shadowBlur = 8; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.moveTo(x0, y - 16); g.lineTo(x0, y + 16); g.moveTo(x1, y - 16); g.lineTo(x1, y + 16); g.stroke(); g.restore(); }
const P3 = (cam, x, y, z) => { cam.updateMatrixWorld(); const v = L.V(x, y, z).project(cam); return [W / 2 + v.x * W / 2 / KS, H / 2 - v.y * H / 2]; }, PS = (cam, x, y, z) => { const p = P3(cam, x, y, z), h = f.H / H; return [W / 2 + (p[0] - W / 2) * KS, KS < 1 ? H / 2 + (p[1] - H / 2) * KS : H / 2 + (p[1] - H / 2) * h]; };
// ---------- captions ----------
let CH = null; function chunks() {
  CH = []; for (const l of TL.lines) for (const x of l.words) x[0] = x[0].replace(/[\u064c-\u0652\u0670]/g, ''); g.font = font(58); for (const l of TL.lines) { let q = [], push = () => { if (q.length) CH.push({ who: l.who, w: q }); q = []; }; const wd = a => a.reduce((s, x) => s + g.measureText(x[0]).width + 23, 0); l.words.forEach((x, i) => { q.push(x); const rest = l.words.length - 1 - i; if ((/[.!،؟:]$/.test(x[0]) && q.length >= 3 && rest >= 2 && wd(l.words) > 1180) || (wd(q) > 1300 && rest >= 2)) push(); }); push(); }
  CH.forEach((x, i) => { x.a = x.w[0][1] - .08; const n = CH[i + 1]; x.b = Math.min(n ? n.w[0][1] - .08 : 1e9, x.w.at(-1)[2] + .55); });
}
function caps(t) {
  const x = CH.find(q => t >= q.a && t < q.b); if (!x) return; g.save(); const S = 58, sp = 21; g.font = font(S); g.direction = 'rtl'; g.textAlign = 'right'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round'; const ws = x.w.map(q => g.measureText(q[0]).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1), u = ss(x.a, x.a + .12, t); let X = W / 2 + tot / 2; const Y = 1036 + (1 - u) * 10; g.globalAlpha = u * (1 - ss(x.b - .1, x.b, t));
  x.w.forEach((q, i) => { const on = t >= q[1] - .03 && (i === x.w.length - 1 || t < x.w[i + 1][1] - .03) && t < q[2] + .25, past = t >= q[1] - .03, k = on ? 1 + .07 * Math.exp(-(t - q[1]) * 7) : 1; g.save(); g.translate(X - ws[i] / 2, Y); g.scale(k, k); g.textAlign = 'center'; g.lineWidth = 12; g.strokeStyle = 'rgba(3,10,22,.92)'; g.strokeText(q[0], 0, 0); g.fillStyle = x.who === 'A' ? TEAL : x.who === 'B' ? '#ffb27a' : on ? AMB : past ? '#ffffff' : 'rgba(255,255,255,.74)'; g.fillText(q[0], 0, 0); g.restore(); X -= ws[i] + sp; }); g.restore();
}
// ---------- what each shot writes on the picture ----------
const LAB = (t, T, s, y = 150) => tag(s, LX(), y, fade(t, T.a + .3, T.e + 1), { size: 34, al: 'left', col: AMB });
const NUM = (s, a, o = {}) => txt(s, o.x ?? W * .5, o.y ?? 320, { size: o.size ?? 130, fam: 'Lalezar', w: 400, fill: AMB, a, st: 18, k: o.k ?? 1 });
const OV = {
  anti19(t, T) { tag('المادة المضادة', RX(), 150, fade(t, T.m - .1, T.e + 1), { size: 48, col: CY }); tag('المادة', LX() + 200, 150, fade(t, T.m - .1, T.e + 1), { size: 48, al: 'left', col: AMB }); },
  title19(t, T) { txt('في العالم', W * .5, 830, { size: 110, fam: 'Lalezar', w: 400, fill: '#fff6dc', a: fade(t, T.a + .7, T.e + 1, .4), st: 14 }); },
  eq19(t, T) { tag('معادلة لها جوابان', RX(), 150, fade(t, T.q + .1, T.e + 1), { size: 44, col: CY }); NUM('1928', fade(t, T.y - .5, T.q - .1), { y: 930, size: 130 }); },
  begin19(t, T) { tag('بداية الكون', RX(), 150, fade(t, T.a + .4, T.e + 1), { size: 44, col: AMB }); LAB(t, T, 'رسم تخيلي'); },
  one19(t, T) { NUM('واحد من كل مليار', fade(t, T.o - .1, T.e + 1), { size: 110 }); },
  fac19(t, T) { tag('مصنع المادة المضادة', RX(), 150, fade(t, T.a + .4, T.e + 1), { size: 44, col: CY }); },
  lamp19(t, T) { tag('إنتاج سنة كاملة', RX(), 150, fade(t, T.y - .1, T.e + 1), { size: 44, col: AMB }); const off = T.e - .55, n = 5 * lin(T.l, off, t); if (t > T.l) NUM(Math.min(5, n).toFixed(1) + ' ثانية', fade(t, T.l, T.e + 1), { size: 130, y: 560, x: W * .2 }); },
  mag19(t, T) { tag('فراغ', LX(), 150, fade(t, T.v, T.e + 1), { size: 48, al: 'left', col: CY }); },
  noise19(t, T) { tag('المغناطيس يهتز... والإبرة أيضًا', RX(), 150, fade(t, T.d, T.e + 1), { size: 40, col: AMB }); },
  ton19(t, T) { NUM('1 طن', fade(t, T.t - .1, T.n - .3), { size: 150, x: W * .74 }); NUM('92 جسيمًا', fade(t, T.n - .1, T.e + 1), { size: 130, x: W * .74 }); },
  go19(t, T) { NUM('مارس 2026', fade(t, T.y - .1, T.e + 1), { size: 110, y: 225 }); },
  fall19(t, T) { const a = ss(T.x + .3, T.x + .7, t) * (1 - ss(T.r - .35, T.r - .05, t)); txt('سقط المستحيل', W / 2, 190, { size: 150, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14, k: .9 + .1 * ss(T.x + .3, T.x + 1.1, t) }); NUM('92 من 92', fade(t, T.r + .3, T.e + 1), { y: 190, size: 150 }); },
  month19(t, T) { const d = Math.min(30, 1 + Math.floor(29 * lin(T.a + .2, T.m + .6, t))); NUM(d < 30 ? 'اليوم ' + d : 'أكثر من 30 يومًا', fade(t, T.a + .2, T.e + 1), { y: 170, size: 120 }); },
  dream19(t, T) { tag('نحو 10 ساعات على الطريق', RX(), 60, fade(t, T.r, T.e + 1), { size: 44, col: CY }); },
  lab19(t, T) { tag('حتى اليوم: لا فرق', RX(), 60, fade(t, T.p + .3, T.e + 1), { size: 48, col: AMB }); },
  whale19(t, T) { const a = ss(T.w, T.w + .5, t); txt('في الفيلم القادم', W / 2, 90, { size: 46, w: 700, a, st: 8 }); txt('أبجدية الحيتان', W / 2, 200, { size: 120, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14 }); },
  click19(t, T) { const a = 1 - ss(T.e - .8, T.e - .3, t); txt('في الفيلم القادم', W / 2, 90, { size: 46, w: 700, a, st: 8 }); txt('أبجدية الحيتان', W / 2, 200, { size: 120, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14 }); }
};
let MKs = {}, GL = null;
window.init = async sc => { await Promise.all([S3.loadWall(), C2.loadTex(), ...['800 60px Cairo', '700 60px Cairo', '400 60px Lalezar', '700 60px ArefRuqaa', '400 60px ArefRuqaa'].map(q => document.fonts.load(q, 'ابجد 123'))]); J = { ...await (await fetch('/letters.json')).json(), ...await (await fetch('/letters2.json')).json() }; TL = await (await fetch('/timeline.json')).json(); TF = TL.shots.find(q => q.shot === 'fall19'); f = new L.Film(sc); f.size(840); chunks(); return [TL.E, CH.map(x => x.w.map(q => q[0]).join(' '))]; };
window.shotAt = t => TL.shots.findIndex((q, i) => t < q.e - 1e-4 || i === TL.shots.length - 1);
// dips to black around the big turns of the story: [time, seconds out, seconds in]
const DIP = () => { const S = Object.fromEntries(TL.shots.map(q => [q.shot, q])); return [[0, 0, .8], ...[['peek19', .12, .2], ['touch19', .25, .3], ['anti19', .12, .35], ['how19', .3, .35], ['wall19', .25, .3], ['title19', .3, .45], ['eq19', .3, .4], ['twin19', .25, .3], ['hug19', .25, .3], ['begin19', .35, .5], ['one19', .3, .5], ['you19', .3, .4], ['diff19', .3, .4], ['fac19', .3, .4], ['smash19', .25, .3], ['lamp19', .3, .4], ['nowall19', .3, .35], ['noise19', .3, .35], ['idea19', .3, .4], ['ton19', .25, .3], ['risk19', .25, .3], ['go19', .4, .5], ['month19', .3, .4], ['dream19', .3, .4], ['lab19', .3, .4], ['find19', .35, .45], ['wave19', .35, .45], ['whale19', .4, .6]].map(([q, a, b]) => [S[q].a, a, b]), [TL.E, 1.0, 0]]; }; let DP = null;
const one = (t, T, n) => { const r = MKs[n](t, T), fk = f.H === H ? H / 840 : 1, v0 = r.c.fov; if (fk > 1) r.c.fov = 2 * Math.atan(Math.tan(v0 * PI / 360) * fk) * 180 / PI; r.s.userData.look?.(r.c, f.H); GL = f.render(r.s, r.c, { ...r.o, seed: Math.round(t * 30) }); return [r, () => { r.c.fov = v0; }]; };
window.draw = t => {
  DP ??= DIP(); const i = shotAt(t), T = TL.shots[i], n = T.shot, full = t >= TF.a - 1e-6; f.size(full ? H : 840); f.fk = full ? H / 840 : 1; if (!MKs[n]) MKs[n] = MK[n](f, J); const tt = t;
  if (n !== cur) f.hasP = false; if (Math.abs(t - last - 1 / 30) > .02 || n !== cur) { MKs[n](tt, T); if (n === cur || t - T.a > .05) one(Math.max(T.a, tt - 1 / 30), T, n)[1](); } cur = n; last = t; const [r, undo] = one(tt, T, n);
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.imageSmoothingQuality = 'high'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.drawImage(GL, 0, full ? 0 : 120, W, full ? H : 840);
  OV[n]?.(t, T, r); undo(); g.setTransform(1, 0, 0, 1, 0, 0);
  const bar = full ? 120 * (1 - io(lin(TF.x - .02, TF.x + .55, t))) : 120; if (bar > .2) { g.fillStyle = '#000'; g.fillRect(0, 0, W, bar); g.fillRect(0, H - bar, W, bar); }
  let dk = 0; for (const [d, a, b] of DP) dk = Math.max(dk, t < d ? (a ? ss(d - a, d - .02, t) : 0) : b ? 1 - ss(d, d + b, t) : 0); if (dk > .002) { g.fillStyle = `rgba(0,0,0,${dk})`; g.fillRect(0, 0, W, H); }
  caps(t); return cv;
};
window.frame = (t, q = .93) => draw(t).toDataURL('image/jpeg', q);
