// cover.js: the title card / poster for Lecture 1. A faint Mach-Zehnder apparatus with a single photon, the course title,
// the lecture number and the lecture title.
import * as B from 'board'; import { K, M, A, put, line, dot, ring, alpha, PI, TAU } from 'board';
import { MZ, splitter, mirror, det, photon, PATHC, PH } from './kit.js';

export const poster = () => {
  // the signature apparatus, faint, lower-left
  const a = .3, pipe = (p) => line(p, { c: PATHC, w: 6, a });
  pipe([MZ.S, MZ.B1]); pipe([MZ.B1, MZ.M1]); pipe([MZ.M1, MZ.B2]); pipe([MZ.B1, MZ.M2]); pipe([MZ.M2, MZ.B2]); pipe([MZ.B2, MZ.D0]); pipe([MZ.B2, MZ.D1]);
  splitter(MZ.B1[0], MZ.B1[1], '/', { a }); mirror(MZ.M1[0], MZ.M1[1], '/', { a }); mirror(MZ.M2[0], MZ.M2[1], '\\', { a }); splitter(MZ.B2[0], MZ.B2[1], '\\', { a });
  det(MZ.D0[0], MZ.D0[1], [0, 1], { a }); det(MZ.D1[0], MZ.D1[1], [-1, 0], { a });
  photon(MZ.M1[0] - 180, MZ.M1[1], { r: 18 });

  // title block, right side
  put(A`الحوسبة الكمّيّة`, 1820, 300, 150, { al: 'r', c: K.y });
  put(A`من الصفر إلى حدود البحث`, 1820, 420, 64, { al: 'r', c: K.s });
  line([[980, 500], [1820, 500]], { c: '#3a5560', w: 3 });
  put(A`المحاضرة الأولى`, 1820, 620, 70, { al: 'r', c: K.w });
  put(A`الكيوبت: أن تكون الأمرَين معًا`, 1820, 760, 92, { al: 'r', c: PH });
};
