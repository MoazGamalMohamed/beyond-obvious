// case 4: vertical teaser
import { makeKit, finish } from './kit4.js'; import * as A from './c4a.js'; import * as B from './c4b.js'; import * as D from './c4c.js'; import * as F from './c4d.js'; import * as X from './c4e.js'; import { tease } from './teasek.js';
tease({ ep: 4, kit: makeKit, props: () => ({}), finish, parts: [A, B, D, F, X], last: 13, next: 14, title: 'صورة بلا كاميرا!', size: 150, who: { B: '#ffd9a0', M: '#c8f0c0' }, bg: ['#1a5a5a', '#0c2f4a', '#04102e'] });
