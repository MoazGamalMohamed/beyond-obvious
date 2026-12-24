// case 25: vertical teaser
import { makeKit, finish } from './kit25.js'; import { props25 } from './props25.js'; import * as A from './c25a.js'; import * as B from './c25b.js'; import * as C from './c25c.js'; import * as D from './c25d.js';
import { tease } from './teasek.js';
tease({ ep: 25, kit: makeKit, props: props25, finish, parts: [A, B, C, D], last: 10, next: 11, title: 'المرسل المجهول', size: 150, who: { C: '#a8ece0', O: '#c8e89a', S: '#ffe08a', N: '#ffe0b0', K: '#ffd8a0' }, bg: ['#a83a24', '#5a1a1c', '#1c1018'] });
