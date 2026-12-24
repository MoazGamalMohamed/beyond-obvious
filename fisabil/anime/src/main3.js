// case 2, whole film
import { makeKit, finish } from './kit2.js'; import { props } from './p2.js'; import * as A from './c2a.js'; import * as B from './c2b.js'; import * as D from './c2c.js'; import * as F from './c2d.js'; import * as X from './c2e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep2/' + tl)).json(); const k = await makeKit(sc, TL); k.pr = props(k); A.build(k); B.build(k); D.build(k); F.build(k); X.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
