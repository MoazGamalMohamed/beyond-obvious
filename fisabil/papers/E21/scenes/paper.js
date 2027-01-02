// the page of the paper (engine/paperpage.js), title and names as printed by the journal
import { A } from 'board';
export default { j: "Physical Review Letters", ref: "116, 061102", y: "2016", col: "#1a4a8a",
  t: "Observation of Gravitational Waves from a Binary Black Hole Merger",
  au: ["B. P. Abbott", "R. Abbott", "T. D. Abbott"], more: true,
  ar: [A`رصد أمواج`, A`الجاذبيّة`],
  terms: [
    { id: 102, w: 11, t: 'Gravitational waves', x: 960, y: 105, s: 64 },
    { id: 302, w: 10, t: 'Blind injection', x: 960, y: 105, s: 60 },
    { id: 401, w: 15, t: 'The chirp', x: 960, y: 110, s: 66, e: [402, 'w1'] },
  ] };
