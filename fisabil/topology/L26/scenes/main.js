// main.js: Lecture 26, list of the board pages in their order
import { play } from 'play'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js'; import { s2b } from './s2b.js'; import { s2c } from './s2c.js'; import { s3 } from './s3.js'; import { s3b } from './s3b.js'; import { s4 } from './s4.js'; import { s4b } from './s4b.js'; import { s5 } from './s5.js'; import { s5b } from './s5b.js'; import { s6 } from './s6.js'; import { poster } from './cover.js'; import { A, M } from 'board'; import { tags } from './kit.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s1b, ...s2, ...s2b, ...s2c, ...s3, ...s3b, ...s4, ...s4b, ...s5, ...s5b, ...s6], { poster, over: tags([
  ['103', 'w9', A`الخيط`, A`الخطّ العالميّ`, M`\mathrm{World\ line}`, 1392, 976],
  ['207', 'w1', A`البنك`, A`الخزّان`, M`\mathrm{Reservoir}`, 1312, 688],
  ['211', 'w11', A`الغرفة`, A`الموقع في الشبيكة`, M`\mathrm{Lattice\ site}`, 1330, 760],
  ['211', 'w13', A`الجسر`, A`القفز`, M`\mathrm{Hopping}`, 1168, 976],
  ['311', 'w16', A`السكّة الجانبيّة`, A`الوصلة التائيّة`, M`\mathrm{T\ junction}`, 384, 976],
  ['402', 'w4', A`المصباح`, A`عدد الانشغال`, M`\mathrm{Occupation\ number}`, 960, 976],
]) });
