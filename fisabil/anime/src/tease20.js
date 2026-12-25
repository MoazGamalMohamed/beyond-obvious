// case 20: vertical teaser
import { makeKit, finish } from './kit20.js'; import { props20 } from './props20.js'; import * as A from './c20a.js'; import * as B from './c20b.js'; import * as C from './c20c.js'; import * as D from './c20d.js';
import { tease } from './teasek.js';
tease({ ep: 20, kit: makeKit, props: props20, finish, parts: [A, B, C, D], last: 11, next: 12, title: 'كرة لا تنفتح!', size: 170, who: { O: '#ffc27a', N: '#a8ece4', A: '#cfeef2', H: '#ffe0a8' }, bg: ['#c8642e', '#5a2416', '#200c0a'] });
