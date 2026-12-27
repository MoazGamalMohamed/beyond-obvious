// The secret letter of cases 2 and 3: a REAL cipher. Every sign hides one Arabic letter; the counts said in case 3 are true of it (58 letters, 17 signs: alif 13, lam 10, mim 6, ta 4, ha 4).
export const MSG = [['الكتب', 'في'], ['الدار', 'القديمة'], ['خلف', 'الباب'], ['الأحمر', 'تحت'], ['السلم', 'المفتاح'], ['عند', 'الحمامة']];
export const QUIZ = ['الدليل', 'لا', 'ينام'];
export const base = c => 'أإآ'.includes(c) ? 'ا' : c;
const INK = '#33285e', TAU = 6.2832;
const L = (g, p) => { g.beginPath(); p.forEach((q, i) => g[i ? 'lineTo' : 'moveTo'](q[0], q[1])); g.stroke(); }, O = (g, x, y, r, f) => { g.beginPath(); g.arc(x, y, r, 0, TAU); f ? g.fill() : g.stroke(); }, A = (g, x, y, r, a, b) => { g.beginPath(); g.arc(x, y, r, a, b); g.stroke(); };
// unit box: about -24..24
export const SIGN = {
  'ا': g => { g.beginPath(); for (let i = 0; i <= 130; i++) { const a = i * .1, r = 2 + i * .168; g[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); } g.stroke(); },                      // spiral
  'ل': g => { for (const y of [-11, 9]) { g.beginPath(); g.moveTo(-24, y); g.bezierCurveTo(-14, y - 18, -8, y + 18, 2, y); g.bezierCurveTo(10, y - 16, 16, y + 14, 24, y); g.stroke(); } },                 // waves
  'م': g => { g.beginPath(); g.moveTo(0, -25); g.bezierCurveTo(26, 4, 17, 24, 0, 24); g.bezierCurveTo(-17, 24, -26, 4, 0, -25); g.stroke(); A(g, 0, 8, 8, .3, 2.2); },                                      // drop
  'ب': g => { g.beginPath(); g.moveTo(24, -12); g.quadraticCurveTo(2, 26, -18, 0); g.quadraticCurveTo(2, -26, 24, 12); g.stroke(); O(g, -7, -4, 2.6, 1); },                                              // fish
  'ن': g => { for (let i = 0; i < 6; i++) { const a = i * TAU / 6; O(g, Math.cos(a) * 14, Math.sin(a) * 14, 8); } O(g, 0, 0, 4.6, 1); },                                                                 // flower
  'ت': g => { O(g, -12, 0, 11); L(g, [[-1, 0], [25, 0]]); L(g, [[14, 0], [14, 11]]); L(g, [[22, 0], [22, 9]]); },                                                                                        // key
  'ح': g => { g.beginPath(); g.moveTo(-25, 0); g.quadraticCurveTo(0, -26, 25, 0); g.quadraticCurveTo(0, 26, -25, 0); g.stroke(); O(g, 0, 0, 7, 1); },                                                     // eye
  'ف': g => { L(g, [[-24, 21], [-6, -20], [4, 2], [11, -9], [25, 21], [-24, 21]]); },                                                                                                                  // mountains
  'د': g => { O(g, 0, 0, 9.5); for (let i = 0; i < 8; i++) { const a = i * TAU / 8; L(g, [[Math.cos(a) * 16, Math.sin(a) * 16], [Math.cos(a) * 24, Math.sin(a) * 24]]); } },                              // sun
  'ي': g => { g.beginPath(); g.moveTo(-20, 22); g.quadraticCurveTo(-20, -18, 20, -22); g.quadraticCurveTo(24, 14, -10, 14); g.stroke(); L(g, [[-20, 22], [8, -8]]); },                                     // leaf
  'ر': g => { L(g, [[-23, 0], [22, 0]]); L(g, [[8, -14], [23, 0], [8, 14]]); O(g, -20, 0, 4, 1); },                                                                                                    // arrow
  'ة': g => { L(g, [[-20, -14], [-14, 20], [14, 20], [20, -14], [-20, -14]]); A(g, 20, 2, 9, -1.2, 1.7); L(g, [[-6, -20], [-6, -26]]); L(g, [[6, -20], [6, -26]]); },                                       // cup
  'ك': g => { L(g, [[-13, -25], [-13, 25]]); L(g, [[13, -25], [13, 25]]); for (const y of [-14, 0, 14]) L(g, [[-13, y], [13, y]]); },                                                                    // ladder
  'ق': g => { g.beginPath(); g.moveTo(-20, 16); g.quadraticCurveTo(-13, 10, -13, -4); g.arc(0, -6, 13, Math.PI, 0); g.quadraticCurveTo(13, 10, 20, 16); g.closePath(); g.stroke(); O(g, 0, 22, 3.6, 1); },   // bell
  'خ': g => { g.beginPath(); g.moveTo(-24, 6); g.quadraticCurveTo(0, 30, 24, 6); g.closePath(); g.stroke(); L(g, [[0, 5], [0, -25]]); g.beginPath(); g.moveTo(3, -22); g.quadraticCurveTo(22, -14, 18, 0); g.lineTo(3, 0); g.stroke(); },   // boat
  'س': g => { g.beginPath(); g.moveTo(-14, 22); g.bezierCurveTo(30, 20, -30, -2, 8, -8); g.bezierCurveTo(26, -12, 14, -28, 0, -22); g.stroke(); O(g, -2, -21, 4, 1); },                                       // snake
  'ع': g => { g.beginPath(); g.arc(0, -7, 16, Math.PI, 0); g.closePath(); g.stroke(); g.beginPath(); g.moveTo(0, -7); g.lineTo(0, 16); g.arc(-6, 16, 6, 0, Math.PI); g.stroke(); L(g, [[0, -23], [0, -27]]); },          // umbrella
};
export const sign = (g, ch, x, y, s = 1, o = {}) => { g.save(); g.translate(x, y); g.rotate(o.rot || 0); g.scale(s, s); g.lineCap = g.lineJoin = 'round'; g.lineWidth = o.lw || 5.4; g.strokeStyle = g.fillStyle = o.col || INK; SIGN[base(ch)](g); g.restore(); };
// positions of every sign, right to left, in a box around (0,0): [letter, x, y, index, word]
export const layout = (rows = MSG, px = 47, gap = 30, py = 104) => { const P = []; let n = 0, wd = 0; rows.forEach((r, j) => { const w = r.reduce((a, q) => a + [...q].length * px, 0) + (r.length - 1) * gap; let x = w / 2 - px / 2; r.forEach(q => { for (const c of q) { P.push([c, x, (j - (rows.length - 1) / 2) * py, n++, wd]); x -= px; } x -= gap; wd++; }); }); return P; };
export const count = ch => MSG.flat().join('').split('').filter(c => base(c) == ch).length;
