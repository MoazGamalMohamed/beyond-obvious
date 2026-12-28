// kit.js: Lecture 8's logic chain and the drawings its pages share (the chain of atoms is in engine/chain.js)
import { A } from 'board'; import { setChain } from 'kit';
export * from 'kit'; export * from 'space'; export * from 'chain'; export { clock, knob, table, cell, ball, shade, blend, TM, dossier, debt } from 'parts'; export { card, photo, ratio } from 'card'; export { plotBox, sg } from 'plots';
setChain([A`الأزواج`, A`التوأمان`, A`متّجه في ورقة`, A`من أين نعدّ؟`, A`الإلكترون يعدّ`]);
