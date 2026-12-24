// case 27, whole film
import { makeKit, finish } from './kit27.js'; import { props27 } from './props27.js'; import * as A from './c27a.js'; import * as B from './c27b.js'; import * as C from './c27c.js'; import * as D from './c27d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep27/' + tl)).json(); const k = await makeKit(sc, TL); props27(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
