// main.js: the whole film 22 («فيلم السماء») as one function of time: frame(t) -> a finished 1920x1080 picture. Wide-screen (840 lines between black bars) until the wall falls; there the bars open to the full screen.
import * as L from './lib.js'; import * as S3 from './s3.js'; import * as C2 from './c2.js'; import * as A1 from './ru1.js'; import * as A2 from './ru2.js'; import * as A3 from './ru3.js';
const { cl, lerp, ss, lin, io, out, back, elas, bump, PI, TAU } = L, W = 1920, H = 1080; const MK = { ...A1, ...A2, ...A3 }; let f, J, TL, TF, last = -9, cur = ''; const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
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
const NX = (t, a) => { txt('في الفيلم القادم', W / 2, 90, { size: 46, w: 700, a, st: 8 }); txt('حاسوب يصحح نفسه', W / 2, 200, { size: 116, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14 }); };
const OV = {
  mirror22(t, T) { const n = Math.min(45, Math.round(45 * lin(T.f - .3, T.n + .3, t))); NUM(n < 45 ? num(n) : '45 قمرًا', fade(t, T.f - .3, T.e + 1), { size: 130, x: W * .19, y: 330 }); LAB(t, T, 'نظرة واحدة', 900); },
  car22(t, T) { tag('نحو 3 أطنان', RX(), 150, fade(t, T.k + .2, T.e + 1), { size: 44, col: AMB }); },
  screens22(t, T) { const n = Math.min(1500, Math.round(1500 * Math.pow(lin(T.a + .2, T.s + .3, t), 1.6) / 10) * 10); NUM(n < 1500 ? num(n) : '1,500 شاشة', fade(t, T.a + .3, T.e + 1), { size: 140, y: 320 }); },
  tiles22(t, T) { const n = Math.min(1000, Math.round(1000 * Math.pow(lin(T.a + .25, T.e - .3, t), 1.25) / 5) * 5); NUM(num(n), fade(t, T.a + .2, T.e + 1), { size: 130, x: W * .84, y: 250 }); LAB(t, T, 'رسم مبسط'); },
  comp22(t, T) { LAB(t, T, 'رسم مبسط'); },
  erase22(t, T) { LAB(t, T, 'رسم مبسط'); },
  alert22(t, T) { tag('حتى 7 ملايين تنبيه كل ليلة', RX(), 150, fade(t, T.m - .1, T.e + 1), { size: 44, col: AMB }); },
  start22(t, T) { tag('30 يونيو 2026', RX(), 150, fade(t, T.y, T.e + 1), { size: 48, col: AMB }); },
  fall22(t, T) { const a = ss(T.x + .2, T.x + .6, t) * (1 - ss(T.e - .5, T.e - .1, t)); txt('سقط المستحيل', W / 2, 190, { size: 150, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14, k: .9 + .1 * ss(T.x + .2, T.x + 1.0, t) }); },
  many22(t, T) { const n = Math.min(11000, Math.round(11000 * lin(T.s, T.k + .3, t) / 50) * 50); NUM(n < 11000 ? num(n) : '11,000', fade(t, T.s, T.e + 1), { size: 150, x: W * .5, y: 250 }); LAB(t, T, 'رسم مبسط'); },
  tower22(t, T) { tag('عرضها نحو 700 متر', RX(), 150, fade(t, T.b, T.d - .1), { size: 44, col: AMB }); tag('يوم كامل: 1.88 دقيقة', RX(), 150, fade(t, T.d + .1, T.e + 1), { size: 44, col: CY }); },
  name22(t, T) { tag('فيرا روبين', RX(), 150, fade(t, T.s - .1, T.e + 1), { size: 52, col: AMB }); },
  gal22(t, T) { tag('المادة المظلمة', RX(), 150, fade(t, T.h, T.e + 1), { size: 48, col: CY }); LAB(t, T, 'رسم مبسط'); },
  dark22(t, T) { NUM('؟', fade(t, T.k - .1, T.e + 1), { size: 260, y: 470 }); },
  qc22(t, T) { NX(t, ss(T.n, T.n + .5, t)); },
  fix22(t, T) { NX(t, 1 - ss(T.e - .8, T.e - .3, t)); }
};
let MKs = {}, GL = null;
window.init = async sc => { await Promise.all([S3.loadWall(), C2.loadTex(), ...['800 60px Cairo', '700 60px Cairo', '400 60px Lalezar', '700 60px ArefRuqaa', '400 60px ArefRuqaa'].map(q => document.fonts.load(q, 'ابجد 123'))]); J = { ...await (await fetch('/letters.json')).json(), ...await (await fetch('/letters2.json')).json() }; TL = await (await fetch('/timeline.json')).json(); TF = TL.shots.find(q => q.shot === 'fall22'); f = new L.Film(sc); f.size(840); chunks(); return [TL.E, CH.map(x => x.w.map(q => q[0]).join(' '))]; };
window.shotAt = t => TL.shots.findIndex((q, i) => t < q.e - 1e-4 || i === TL.shots.length - 1);
// dips to black around the big turns of the story: [time, seconds out, seconds in]
const DIP = () => { const S = Object.fromEntries(TL.shots.map(q => [q.shot, q])); return [[0, 0, .8], ...[['boil22', .3, .4], ['burst22', .3, .4], ['passed22', .22, .28], ['needle22', .3, .4], ['wall22', .3, .4], ['title22', .3, .4], ['mirror22', .3, .4], ['car22', .3, .4], ['smile22', .22, .28], ['screens22', .3, .4], ['wide22', .3, .4], ['jump22', .3, .4], ['tons22', .3, .4], ['next22', .22, .28], ['tiles22', .3, .4], ['comp22', .3, .4], ['erase22', .3, .4], ['alert22', .3, .4], ['start22', .3, .4], ['many22', .3, .4], ['dizzy22', .22, .28], ['tower22', .3, .4], ['three22', .3, .4], ['tens22', .3, .4], ['name22', .3, .4], ['gal22', .3, .4], ['dark22', .3, .4], ['reel22', .3, .4], ['gift22', .3, .4], ['ready22', .22, .28], ['qc22', .3, .4], ['fix22', .3, .4]].map(([q, a, b]) => [S[q].a, a, b]), [TL.E, 1.0, 0]]; }; let DP = null;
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
