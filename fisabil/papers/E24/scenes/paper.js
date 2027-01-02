// the page of the paper (engine/paperpage.js), title and names as printed by the journal
import { A } from 'board';
export default { j: "Journal of the Atmospheric Sciences", ref: "20, 130", y: "1963", col: "#2a5a8a",
  t: "Deterministic Nonperiodic Flow",
  au: ["Edward N. Lorenz"], more: false,
  ar: [A`لماذا لا نعرف`, A`الغد البعيد؟`],
  terms: [
    { id: 302, w: 7, t: 'The Lorenz attractor', x: 960, y: 100, s: 62, e: [303, 'w1'] },
    { id: 304, w: 3, t: 'Chaos', x: 1380, y: 470, s: 76 },
    { id: 401, w: 7, t: 'The butterfly effect', x: 960, y: 100, s: 64 },
    { id: 501, w: 9, t: 'Ensemble forecast', x: 960, y: 92, s: 60 },
  ] };
