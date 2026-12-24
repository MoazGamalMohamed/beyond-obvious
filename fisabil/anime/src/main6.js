// case 5, whole film
import { makeKit, finish } from './kit5.js'; import { tools } from './tools5.js'; import * as A from './c5a.js'; import * as B from './c5b.js'; import * as D from './c5c.js'; import * as F from './c5d.js'; import * as X from './c5e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep5/' + tl)).json(); const k = await makeKit(sc, TL); tools(k); for (const m of [A, B, D, F, X]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
