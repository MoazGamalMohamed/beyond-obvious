// cover.js: the ox and a ticket with a question mark
import * as B from 'board'; import { A, put } from 'board'; import { I, fair, grass, ox, ticket, T1 } from './kit.js';
export const poster = () => { fair(0); grass(900); ox(1200, 600, .98); ticket(330, 620, 2.2, null, { r: -.08 }); T1(A`؟`, 330, 690, 260, I.red); T1(A`{m|800} شخص خمّنوا وزنه`, 960, 245, 175, I.red); T1(A`فمن الذي أصاب؟`, 960, 1040, 190, '#fff8e8'); };
