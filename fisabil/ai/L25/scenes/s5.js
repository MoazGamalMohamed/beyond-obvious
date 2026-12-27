// s5.js: lines 501-505: being fair: the best way writes real words without repetition, but «ينتمي إلى بحث واقفا بالحرارة»: correct words, no meaning; the knob changes boldness, not knowledge;
// the surprise on real text is smallest at tau = 1: knowledge comes from training; how do we teach a model that completes text to answer a question?
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, bubble, strip, knob, SIM, QU, REAL, GRE, HOT, NUC, GREY } from './kit.js';
const P = 4;
const fair = () => { page(P, null); wr(A`أن نكون منصفين`, 960, 200, 80, '501', 'w4', { al: 'c', c: QU });
  wr(A`أفضل ما بلغناه: كلمات حقيقيّة، بلا تكرار تقريبًا`, 1820, 340, 58, '502', 'w1'); strip(A`...ينتمي إلى بحث واقفا بالحرارة عن طريق إدراك الكون...`, 1820, 480, 1480, 52, pop('502', 'w10'), NUC);
  wr(A`أعلى {m|p=0.9}`, 300, 400, 44, '502', 'w10', { al: 'c', c: NUC }); wr(A`كلمات صحيحة، ولا معنى`, 960, 620, 66, '502', 'w17', { al: 'c', c: GRE });
  knob(420, 830, 110, .5, pop('503', 'w1')); wr(A`الحرارة تغيّر الجرأة، ولا تغيّر المعرفة`, 1820, 800, 60, '503', 'w1', { c: QU }); wr(A`ما ليس في الاحتمالات، لا يخرجه اختيار`, 1820, 910, 56, '503', 'w7', { c: K.s }); };
const know = () => { page(P, null); wr(A`المفاجأة على النصّ الحقيقيّ أقلّ ما تكون عند {m|\tau=1}`, 1820, 230, 60, '504', 'w1');
  wr(A`والحرف الأرجح لا يتغيّر مع {m|\tau}`, 1820, 340, 56, '504', 'w1', { c: K.s }); wr(A`لا حرارة تجعل النموذج يعرف أكثر ممّا تعلّم`, 960, 520, 70, '504', 'w14', { al: 'c', c: QU });
  card(A`المعرفة تأتي من التدريب`, 960, 680, 70, pop('504', 'w22'), { c: REAL });
  wr(A`فكيف نعلّم نموذجًا يكمل النصّ، أن يجيب عن سؤال؟`, 960, 920, 66, '505', 'w1', { al: 'c', c: QU }); };
export const s5 = [{ n: 'fair', from: '501', f: fair }, { n: 'know', from: '504', f: know }];
