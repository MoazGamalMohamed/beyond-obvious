// case 32, whole film
import { makeKit, finish } from './kit32.js'; import { props32 } from './props32.js'; import * as A from './c32a.js'; import * as B from './c32b.js'; import * as C from './c32c.js'; import * as D from './c32d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep32/' + tl)).json(); const k = await makeKit(sc, TL); props32(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
