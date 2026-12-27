// s4.js: section 4, test it on the computer (lines 401-404). Photon-by-photon with an open-source program: one splitter
// gives 1/2 and 1/2; two coherent splitters always give 0; recording the path gives 1/2 again. Scanning the phase, the
// measured points fall exactly on the theory curve cos^2(phi/2). The independent calculation confirms the board.
import * as B from 'board'; import { K, M, A, put, line, dot, ring, alpha, lerp, cl, ss, io, TAU, PI, num, rrect } from 'board';
import * as SIM from 'sim';
import { page, wr, fade, pop, linT, w, probBar, PH, A0, A1, DETC } from './kit.js';
import { fringePlot } from './s3.js';

const v = (x, d) => (x === undefined || x === null ? d : x);

// ---- 401-402: the three test cases, each a pair of probability bars ----
const cases = () => {
  page(4, A`نريد: اختبار البرهان`);
  wr(A`نختبره فوتونًا فوتونًا`, 960, 220, 84, '401', 'w5', { al: 'c', c: K.w });
  const a = fade('402', 'w1');
  if (a > 0) alpha(a, () => {
    const one = v(SIM.one_bs, .5), two0 = v(SIM.two_bs, 1), wh = v(SIM.which, .5);
    const col = (cx, p0, p1, cap0, cap1, ttl, tc) => { probBar(cx - 150, 900, 120, 300, p0, { c: A0 }); probBar(cx + 30, 900, 120, 300, p1, { c: p1 < .02 ? K.r : A1 }); put(ttl, cx, 980, 46, { al: 'c', c: tc }); };
    col(480, one, 1 - one, 0, 0, A`مرآة واحدة`, K.w);
    col(960, two0, 1 - two0, 0, 0, A`مرآتان مترابطتان`, K.y);
    col(1440, wh, 1 - wh, 0, 0, A`مع تسجيل الطريق`, PH);
    put(M`\tfrac12/\tfrac12`, 480, 560, 48, { al: 'c', c: K.s }); put(A`الصفر دائمًا`, 960, 560, 48, { al: 'c', c: K.s }); put(M`\tfrac12/\tfrac12`, 1440, 560, 48, { al: 'c', c: K.s });
  });
};

// ---- 403: scan the phase -> measured points land on the theory curve ----
const scan = () => {
  page(4, A`نريد: اختبار البرهان`);
  const up = io(linT(w('403', 4), w('403', 9)));
  fringePlot(560, 780, 820, 440, { upto: 1, pts: SIM.pts, a: fade('403', 'w1', .3), });
  // (SIM.pts revealed progressively via upto on the points themselves)
  wr(A`نمسح الطور كلّه`, 1850, 300, 76, '403', 'w3', { c: PH });
  const h = fade('403', 'w8'); if (h > 0) alpha(h, () => { put(A`النقاط المقيسة`, 1850, 480, 64, { al: 'r', c: A0 }); put(A`على منحنى النظرية`, 1850, 600, 64, { al: 'r', c: K.y }); });
};

// ---- 404: the independent calculation confirms the board ----
const confirm = () => {
  page(4, null);
  wr(A`الحساب المستقلّ يؤكّد اللوح`, 960, 340, 92, '404', 'w1', { al: 'c', c: K.w });
  wr(A`الأسهم تتداخل`, 960, 560, 84, '404', 'w6', { al: 'c', c: K.y });
  wr(A`والطريق المُسجّل يمحو التداخل`, 960, 720, 76, '404', 'w9', { al: 'c', c: PH });
};

export const s4 = [{ n: 'cases', from: '401', f: cases }, { n: 'scan', from: '403', f: scan }, { n: 'confirm', from: '404', f: confirm }];
