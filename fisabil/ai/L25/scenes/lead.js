// lead.js: the aim written on boards that would stay empty until their first drawing (engine/lead.js): page: [writing, line, word] ..., [line, word at which the drawing begins]
import { A, M } from 'board';
export const leads = {
  greedy: [[A`ماذا يحدث إذا اخترنا أكبر احتمال دائمًا؟`, '201', 5], ['202', 3]],
  tail: [[A`نمنع الحروف التي احتمالها صغير جدًّا`, '401', 5], ['402', 3]],
  place: [[A`العدد الثابت لا يناسب كلّ موضع`, '405', 1], ['405', 8]],
  fixed: [[A`ما لا تغيّره هذه الطرق`, '501', 5], ['502', 1]],
};
