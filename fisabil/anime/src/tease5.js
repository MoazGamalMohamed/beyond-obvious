// case 5: vertical teaser
import { makeKit, finish } from './kit5.js'; import { tools } from './tools5.js'; import * as A from './c5a.js'; import * as B from './c5b.js'; import * as D from './c5c.js'; import * as F from './c5d.js'; import * as X from './c5e.js'; import { tease } from './teasek.js';
tease({ ep: 5, kit: makeKit, props: tools, finish, parts: [A, B, D, F, X], last: 11, next: 12, title: 'من يشدّ الكوكب؟', size: 156, who: { L: '#a8dcff', G: '#d8f0b0', N: '#ffd9a0' }, bg: ['#2a5a9a', '#142a6a', '#0a1440'] });
