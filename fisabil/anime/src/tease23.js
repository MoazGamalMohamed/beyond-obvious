// case 23: vertical teaser
import { makeKit, finish } from './kit23.js'; import { props23 } from './props23.js'; import * as A from './c23a.js'; import * as B from './c23b.js'; import * as C from './c23c.js'; import * as D from './c23d.js';
import { tease } from './teasek.js';
tease({ ep: 23, kit: makeKit, props: props23, finish, parts: [A, B, C, D], last: 10, next: 11, title: 'سمعت قلب الأرض!', size: 128, who: { L: '#a8ece0', P: '#ffe08a', S: '#ffc890', N: '#ffd8a0', E: '#a8dcec' }, bg: ['#c8702c', '#5a2412', '#200c08'] });
