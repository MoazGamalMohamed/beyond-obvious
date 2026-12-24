// case 28, whole film
import { makeKit, finish } from './kit28.js'; import { props28 } from './props28.js'; import * as A from './c28a.js'; import * as B from './c28b.js'; import * as C from './c28c.js'; import * as D from './c28d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep28/' + tl)).json(); const k = await makeKit(sc, TL); props28(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
