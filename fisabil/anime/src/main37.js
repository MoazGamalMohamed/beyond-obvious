// case 36, whole film
import { makeKit, finish } from './kit36.js'; import { props36 } from './props36.js'; import * as A from './c36a.js'; import * as B from './c36b.js'; import * as C from './c36c.js'; import * as D from './c36d.js'; import * as F from './c36e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep36/' + tl)).json(); const k = await makeKit(sc, TL); props36(k); for (const m of [A, B, C, D, F]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
