// case 32: vertical teaser
import { makeKit, finish } from './kit32.js'; import { props32 } from './props32.js'; import * as A from './c32a.js'; import * as B from './c32b.js'; import * as C from './c32c.js'; import * as D from './c32d.js';
import { tease } from './teasek.js';
tease({ ep: 32, kit: makeKit, props: props32, finish, parts: [A, B, C, D], last: 11, next: 12, title: 'من رشّ الذرة؟', size: 146, who: { B: "#ffd0a8", C: "#ffe08a", D: "#a8ecdc", P: "#d8dce0", A: "#ffc890", V: "#e8d8b8", R: "#f0c890" }, bg: ["#2a7c74", "#17443e", "#0c1e20"] });
