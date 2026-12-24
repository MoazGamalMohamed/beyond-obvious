// case 31, whole film
import { makeKit, finish } from './kit31.js'; import { props31 } from './props31.js'; import * as A from './c31a.js'; import * as B from './c31b.js'; import * as C from './c31c.js'; import * as D from './c31d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep31/' + tl)).json(); const k = await makeKit(sc, TL); props31(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
