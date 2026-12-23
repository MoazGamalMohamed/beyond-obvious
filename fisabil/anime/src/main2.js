// scenes 2-12
import { makeKit, finish } from './kit.js'; import * as A from './s2.js'; import * as B from './s3.js'; import * as D from './s4.js'; import * as F from './s5.js'; import * as G from './s6.js'; import * as H from './s7.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep1/' + tl)).json(); const k = await makeKit(sc, TL); A.build(k); B.build(k); D.build(k); F.build(k); G.build(k); H.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
