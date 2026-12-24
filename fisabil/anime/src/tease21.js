// case 21: vertical teaser
import { makeKit, finish } from './kit21.js'; import { props21 } from './props21.js'; import * as A from './c21a.js'; import * as B from './c21b.js'; import * as C from './c21c.js'; import * as D from './c21d.js';
import { tease } from './teasek.js';
tease({ ep: 21, kit: makeKit, props: props21, finish, parts: [A, B, C, D], last: 10, next: 11, title: 'قاس الأرض وهو واقف!', size: 120, who: { B: '#ffc27a', J: '#d8e08a', E: '#a8ece4', K: '#ffe0a8' }, bg: ['#2f8a8a', '#16484a', '#08201f'] });
