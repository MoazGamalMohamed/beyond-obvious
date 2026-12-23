// case 16: vertical teaser
import { makeKit, finish } from './kit16.js'; import { props16 } from './props16.js'; import * as A from './c16a.js'; import * as B from './c16b.js'; import * as C from './c16c.js'; import * as D from './c16d.js';
import { tease } from './teasek.js';
tease({ ep: 16, kit: makeKit, props: props16, finish, parts: [A, B, C, D], last: 11, next: 12, title: 'من النائم في الجبل؟', size: 132, who: { M: '#f8c8a0', K: '#a8e0d8', D: '#ffd89a', C: '#f0d890' }, bg: ['#2a8a88', '#123f4c', '#08202a'] });
