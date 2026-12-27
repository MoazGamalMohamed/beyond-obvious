// case 6, whole film
import { makeKit, finish } from './kit6.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import * as A from './c6a.js'; import * as B from './c6b.js'; import * as D from './c6c.js'; import * as F from './c6d.js'; import * as G from './c6e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep6/' + tl)).json(); const k = await makeKit(sc, TL); tools(k); tools6(k); for (const m of [A, B, D, F, G]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
