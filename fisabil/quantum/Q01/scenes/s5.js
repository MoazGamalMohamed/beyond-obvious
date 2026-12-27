// s5.js: section 5, to the sphere and the three closing ideas (lines 501-506, 9502). Two complex amplitudes and one
// constraint; the global phase changes no measurement; so how many real numbers really describe a qubit? -> a point on the
// Bloch sphere (next lecture). Then the three take-aways: unit vector with two complex amplitudes; measurement gives one of
// two answers with probability = squared amplitude; superposition is not ignorance (amplitudes add before squaring).
import * as B from 'board'; import { K, M, A, put, line, dot, ring, alpha, lerp, cl, ss, io, TAU, PI, num, rrect } from 'board';
import { page, wr, fade, pop, term, linT, w, bloch, PH, A0, A1, DETC } from './kit.js';

// ---- 501-502, 9502: count the real numbers -> a point on a sphere ----
const count = () => {
  page(5 - 1, A`نريد: كم عددًا يصف الكيوبت`);   // step index 4 (last chain link "to the sphere")
  alpha(.5, () => put(M`|\psi\rangle=\alpha|0\rangle+\beta|1\rangle`, 760, 280, 92, { al: 'c', c: K.w }));
  const h = fade('502', 'w1', 0);
  if (h < .01) { // 501: two complex, one constraint, global phase irrelevant
    wr(A`عددان مُركّبان`, 1850, 300, 80, '501', 'w3', { c: A0 });
    wr(A`الطور الكلّيّ لا يُغيّر القياس`, 1850, 460, 68, '501', 'w10', { c: K.s });
  } else {       // 502: how many real numbers? -> a point on a sphere
    const g = fade('502', 'w10');
    alpha(fade('502', 'w1'), () => put(M`4-2=2`, 1760, 300, 92, { al: 'r', c: K.y }));
    if (fade('502', 'w1') > .5) put(A`أربعة أعداد، قيدان`, 1760, 420, 54, { al: 'r', c: K.s });
    bloch(760, 700, 210, { th: 1.05, ph: .6, a: g });
    term(A`كرة بلوخ`, M`\mathrm{Bloch\ sphere}`, 1760, 620, 80, '502', 'w12', { f2: 0, id2: '9502', c: K.y });
  }
};

// a numbered take-away line
const idea3 = (nm, m, id, f, y, c = K.w) => { const a = fade(id, f); if (a <= 0) return; alpha(a, () => { put(nm, 250, y, 74, { al: 'c', c: K.y }); ring(250, y - 22, 46, { c: K.y, w: 3 }); put(m, 1780, y, 68, { al: 'r', c }); }); };

// ---- 503-506: the three closing ideas ----
const close = () => {
  page(5 - 1, null);
  wr(A`نجمع اليوم في ثلاث`, 960, 180, 88, '503', 'w1', { al: 'c', c: K.y });
  idea3(M`1`, A`الكيوبت متّجه طوله واحد، سعتاه عددان مُركّبان`, '504', 'w1', 420, A0);
  idea3(M`2`, A`القياس يُعطي أحد جوابين، احتماله مُربّع السعة`, '505', 'w1', 620, A1);
  idea3(M`3`, A`التراكب ليس جهلًا: السعات تُجمع قبل التربيع`, '506', 'w1', 820, PH);
  const h = fade('506', 'w10'); if (h > 0) alpha(h, () => put(A`وعلى هذا نبني كلّ ما يأتي`, 960, 1000, 64, { al: 'c', c: K.w }));
};

export const s5 = [{ n: 'count', from: '501', f: count }, { n: 'close', from: '503', f: close }];
