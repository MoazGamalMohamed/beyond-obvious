// case 26, whole film
import { makeKit, finish } from './kit26.js'; import { props26 } from './props26.js'; import * as A from './c26a.js'; import * as B from './c26b.js'; import * as C from './c26c.js'; import * as D from './c26d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep26/' + tl)).json(); const k = await makeKit(sc, TL); props26(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
