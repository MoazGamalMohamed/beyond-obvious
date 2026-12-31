// p1.js: lines 101-108: problem 1: two errors on the board of nine, side by side or one above the other
import * as B from 'board'; import { K, M, A, on, at, ss, cl, line, ring, alpha } from 'board';
import { fade, w, linT, pb, hold, gist, tx, nine9, path, cross, tick, L0, PHI, TGT, BAD, GREY } from './kit.js';
const P = 1;
const know = () => { const b = on('102', -.05), id = b ? '102' : '101'; pb(P, b ? 1 : 0); const s = b && on(id, 'w6');
  nine9({ X: b ? s ? [5, 8] : [5, 6] : [5, 6], h: b ? fade(id, s ? 'w8' : 'w4') : 0, l: 0, b: { num: b ? 1 : fade('101', 'w6') } });
  if (!b) { tx(A`لوح التسعة`, 350, id, 'w3', 116, K.y); tx(A`نرقّم صفًّا بعد صفّ`, 570, id, 'w6', 104); tx(A`خطأ {m|X}`, 790, id, 'w15', 116, BAD); tx(A`على كيوبتين معًا`, 970, id, 'w18', 104, BAD); }
  else { tx(A`أوّلًا: {m|5} و{m|6}`, 340, id, 'w2', 108, BAD); tx(A`ثانيًا: {m|5} و{m|8}`, 510, id, 'w7', 108, BAD); tx(A`أيّ المربّعات يضيء؟`, 760, id, 'w10', 96); tx(A`هل تعود الحالة؟`, 960, id, 'w16', 104, K.y); hold('102', '103', 1130, 870, 78, { bg: 1 }); } };
const above = (j, s) => s.k === 'Z' && s.q.includes(4) && s.q.includes(5);
const first = () => { pb(P, 2); const id = '103', t = B.T, bl = on(id, 'w9') && !on(id, 'w18') ? .5 + .5 * Math.sin(t * 9) : 0; nine9({ X: [5, 6], b: { x: .25, hot: (j, s) => above(j, s) ? fade(id, 'w9') : 0, lit: (j, s) => above(j, s) ? bl * .8 : 0 } }); tx(A`المربّعات البرتقاليّة`, 340, id, 'w4', 96, PHI); tx(A`مربّع فوقهما معًا`, 560, id, 'w12', 104, K.y); tx(A`يتغيّر مرّتين`, 780, id, 'w15', 108); tx(A`فيبقى مظلمًا`, 960, id, 'w18', 108, GREY); };
const ends = () => { const b = on('105', -.05), id = b ? '105' : '104'; pb(P, 2);
  nine9({ X: [5, 6], l: b ? 1 : fade(id, 'w1'), fix: b ? [8, 9] : [5, 6], fa: fade(id, b ? 'w8' : 'w9'), b: { x: b ? 1 : .25, hot: (j, s) => b && s.k === 'X' && s.q.length === 4 && s.q.includes(8) ? fade(id, 'w17') : 0 } });
  if (!b) { tx(A`يضيء مربّعان`, 350, id, 'w1', 112, K.y); tx(A`تحت {m|5} وتحت {m|6}`, 540, id, 'w4', 100); tx(A`نقلب {m|5} و{m|6}`, 780, id, 'w9', 108, TGT); tx(A`عادت الحالة`, 970, id, 'w12', 112, TGT); }
  else { tx(A`أو نقلب {m|8} و{m|9}`, 350, id, 'w8', 108, TGT); tx(A`وهذا صحيح أيضًا`, 540, id, 'w11', 100); tx(A`الأربعة: مربّع أزرق`, 770, id, 'w15', 96, L0); tx(A`مثبّت لا يغيّر الحالة`, 960, id, 'w20', 92, TGT); } };
const second = () => { const b = on('107', -.05), id = b ? '107' : '106'; pb(P, 2);
  nine9({ X: [5, 8], l: b ? 1 - fade(id, 'w3') : fade(id, 'w4'), fix: [2], fa: b ? 1 : fade(id, 'w15'), b: { x: .25 }, under: () => { if (b) path([2, 5, 8], { p: linT(w(id, 3), w(id, 11)), c: K.y, w: 20, a: .75 }); } });
  if (!b) { tx(A`يضيء مربّع واحد`, 350, id, 'w4', 108, K.y); tx(A`أقرب حافّة: العليا`, 600, id, 'w10', 100); tx(A`نقلب {m|2} أو {m|3}`, 850, id, 'w15', 108, TGT); }
  else { tx(A`اكتملت سلسلة`, 350, id, 'w2', 112, BAD); tx(A`من الأعلى إلى الأسفل`, 540, id, 'w7', 88); tx(A`ضاعت الحالة`, 780, id, 'w12', 116, BAD); tx(A`ولا مربّع يضيء!`, 970, id, 'w14', 104, K.y); } };
const sum = () => { gist(P, '108'); const id = '108'; nine9({ X: [2, 5, 8], b: { x: .25, hit: { 1: 0, 4: 1, 7: 1 }, lit: () => 0 }, under: () => path([2, 5, 8], { c: K.y, w: 20, a: .75 * fade(id, 'w14') }) }); tx(A`خطأ واحد: نصحّحه دائمًا`, 480, id, 'w3', 82, TGT); tx(A`خطآن على طريق`, 720, id, 'w10', 108, BAD); tx(A`من حافّة إلى حافّة`, 900, id, 'w17', 100, BAD); };
export const scenes = [{ n: 'know1', from: '101', f: know }, { n: 'first1', from: '103', f: first }, { n: 'ends1', from: '104', f: ends }, { n: 'second1', from: '106', f: second }, { n: 'sum1', from: '108', f: sum }];
