// case 23, whole film
import { makeKit, finish } from './kit23.js'; import { props23 } from './props23.js'; import * as A from './c23a.js'; import * as B from './c23b.js'; import * as C from './c23c.js'; import * as D from './c23d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep23/' + tl)).json(); const k = await makeKit(sc, TL); props23(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
