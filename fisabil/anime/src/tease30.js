// case 30: vertical teaser
import { makeKit, finish } from './kit30.js'; import { props30 } from './props30.js'; import * as A from './c30a.js'; import * as B from './c30b.js'; import * as C from './c30c.js'; import * as D from './c30d.js';
import { tease } from './teasek.js';
tease({ ep: 30, kit: makeKit, props: props30, finish, parts: [A, B, C, D], last: 11, next: 12, title: 'من علّق اللحم؟', size: 150, who: { R: '#ffd8a0', B: '#f0c890', L: '#ffc0a0', J: '#ffd08a', H: '#ffe0a8', P: '#c8ecdc', K: '#a8dcc8' }, bg: ['#c8662c', '#5a2414', '#1c0e0c'] });
