// main.js: the whole film 23 («حاسوب يصحح نفسه») as one function of time: frame(t) -> a finished 1920x1080 picture. Wide-screen (840 lines between black bars) until the wall falls; there the bars open to the full screen.
import * as L from './lib.js'; import * as S3 from './s3.js'; import * as C2 from './c2.js'; import * as A1 from './sc1.js'; import * as A2 from './sc2.js'; import * as A3 from './sc3.js';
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
const NX = (t, a) => { txt('في الفيلم القادم', W / 2, 90, { size: 46, w: 700, a, st: 8 }); txt('أسرع من الصوت', W / 2, 200, { size: 116, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14 }); };
const OV = {
  bubble23(t, T) { LAB(t, T, 'رسم مبسط'); },
  idea23(t, T) { tag('بيتر شور، 1995', RX(), 150, fade(t, T.i - .1, T.e + 1), { size: 44, col: AMB }); },
  years23(t, T) { const n = Math.round(lerp(1995, 2024, lin(T.a + .3, T.k + .3, t))); NUM(String(n), fade(t, T.a + .1, T.e + 1), { size: 150, x: W * .20, y: 850 }); },
  cold23(t, T) { tag('أبرد من الفضاء بأكثر من مئة مرة', RX(), 150, fade(t, T.s, T.e + 1), { size: 44, col: CY }); },
  teams23(t, T) { const i = t < T.s2 - .3 ? 0 : t < T.s3 - .3 ? 1 : 2; NUM(['9 حبات', '25 حبة', '49 حبة'][i], fade(t, T.s1 - .1, T.e + 1), { size: 120, y: 260, k: 1 + .12 * Math.exp(-Math.max(0, t - [T.s1, T.s2, T.s3][i]) * 6) }); },
  half23(t, T) { LAB(t, T, 'الأخطاء في كل فحص'); },
  fall23(t, T) { const a = ss(T.x + .2, T.x + .6, t) * (1 - ss(T.e - .5, T.e - .1, t)); txt('سقط المستحيل', W / 2, 190, { size: 150, fam: 'Lalezar', w: 400, fill: '#fff6dc', a, st: 14, k: .9 + .1 * ss(T.x + .2, T.x + 1.0, t) }); },
  live23(t, T) { NUM('2.4 مرة', fade(t, T.m + .1, T.e + 1), { size: 120, x: W * .5, y: 250 }); },
  ion23(t, T) { tag('أكتوبر 2026', RX(), 150, fade(t, T.a + .3, T.e + 1), { size: 48, col: AMB }); },
  five23(t, T) { NUM('5 في المليون', fade(t, T.f, T.e + 1), { size: 140, y: 250 }); LAB(t, T, 'نتيجة أولية'); },
  one23(t, T) { NUM('73 حبة لسر واحد', fade(t, T.n - .1, T.e + 1), { size: 110, y: 170 }); },
  dream23(t, T) { tag('لم يُصنع بعد', RX(), 150, fade(t, T.d, T.e + 1), { size: 46, col: CY }); },
  jet23(t, T) { NX(t, ss(T.p, T.p + .5, t)); },
  calm23(t, T) { NX(t, 1 - ss(T.e - .8, T.e - .3, t)); }
};
let MKs = {}, GL = null;
window.init = async sc => { await Promise.all([S3.loadWall(), C2.loadTex(), ...['800 60px Cairo', '700 60px Cairo', '400 60px Lalezar', '700 60px ArefRuqaa', '400 60px ArefRuqaa'].map(q => document.fonts.load(q, 'ابجد 123'))]); J = { ...await (await fetch('/letters.json')).json(), ...await (await fetch('/letters2.json')).json() }; TL = await (await fetch('/timeline.json')).json(); TF = TL.shots.find(q => q.shot === 'fall23'); f = new L.Film(sc); f.size(840); chunks(); return [TL.E, CH.map(x => x.w.map(q => q[0]).join(' '))]; };
window.shotAt = t => TL.shots.findIndex((q, i) => t < q.e - 1e-4 || i === TL.shots.length - 1);
// dips to black around the big turns of the story: [time, seconds out, seconds in]
const DIP = () => { const S = Object.fromEntries(TL.shots.map(q => [q.shot, q])); return [[0, 0, .8], ...[['sorry23', .22, .28], ['bubble23', .3, .4], ['warm23', .3, .4], ['copy23', .3, .4], ['look23', .3, .4], ['wall23', .3, .4], ['title23', .3, .4], ['idea23', .3, .4], ['share23', .3, .4], ['guards23', .3, .4], ['ask23', .22, .28], ['wrong23', .3, .4], ['find23', .3, .4], ['thanks23', .22, .28], ['slip23', .3, .4], ['grow23', .3, .4], ['years23', .3, .4], ['cold23', .3, .4], ['teams23', .3, .4], ['half23', .3, .4], ['live23', .3, .4], ['ion23', .3, .4], ['five23', .3, .4], ['awake23', .22, .28], ['one23', .3, .4], ['dream23', .3, .4], ['cure23', .3, .4], ['fallb23', .3, .4], ['care23', .3, .4], ['near23', .22, .28], ['jet23', .3, .4], ['calm23', .3, .4]].map(([q, a, b]) => [S[q].a, a, b]), [TL.E, 1.0, 0]]; }; let DP = null;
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
