// case 6: vertical teaser
import { makeKit, finish } from './kit6.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import * as A from './c6a.js'; import * as B from './c6b.js'; import * as D from './c6c.js'; import * as F from './c6d.js'; import * as G from './c6e.js'; import { tease } from './teasek.js';
tease({ ep: 6, kit: makeKit, props: k => { tools(k); tools6(k); }, finish, parts: [A, B, D, F, G], last: 12, next: 13, title: 'باب في قلبك!', size: 190, who: { F: '#a8f0c8', J: '#ffe0b0', H: '#ffb0a0' }, bg: ['#12707a', '#0a4a5a', '#062430'] });
