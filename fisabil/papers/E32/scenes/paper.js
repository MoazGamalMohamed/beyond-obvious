// the page of the paper (engine/paperpage.js), title and names as printed by the conference
import { A } from 'board';
export default { j: "NeurIPS", ref: "30", y: "2017", col: "#c2452d",
  t: "Attention Is All You Need",
  au: ["Ashish Vaswani", "Noam Shazeer", "Niki Parmar", "Jakob Uszkoreit"], more: true,
  ar: [A`الانتباه هو كلّ`, A`ما تحتاجه`],
  terms: [
    { id: 202, w: 6, t: 'Query', x: 1560, y: 330, s: 60, e: [202, 'e'] },
    { id: 202, w: 9, t: 'Key', x: 960, y: 330, s: 60, e: [202, 'e'] },
    { id: 202, w: 12, t: 'Value', x: 360, y: 330, s: 60, e: [202, 'e'] },
    { id: 204, w: 13, t: 'Attention', x: 960, y: 92, s: 72 },
    { id: 402, w: 1, t: 'Transformer', x: 960, y: 92, s: 66 },
  ] };
