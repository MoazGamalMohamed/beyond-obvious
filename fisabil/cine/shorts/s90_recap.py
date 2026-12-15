# -*- coding: utf-8 -*-
"""Physics of Danger daily short J90: the five moves that save lives, a recap of the series. Each move is shown with the
same scene the viewer saw in its own short (J63 CPR, J12 oil fire, J17 smoke, J46 drowning, J36 closed-space engine,
J79 hot radiator), drawn here by calling those shorts' own shot code with their captions and step numbers switched off.
    python fisabil/cine/shorts/s90_recap.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import s63_cpr, s12_fryer, s17_smoke, s46_reach, s36_garage, s79_radiator, s23_heater

SCRIPT = os.path.join(HERE, "films", "shorts", "S90_recap.md")
PRE = "FS-P090"; SECTION = {3, 8, 10}
MOVES = [(s63_cpr, 7), (s12_fryer, 9), (s17_smoke, 6), (s46_reach, 8), (s36_garage, 8)]
COLS = [RED, ORANGE, (150, 150, 160), CYAN, (170, 200, 255)]


def replay(c, mod, i, u, d, t):
    """Draw shot i of an earlier short as it was, without its caption, step number and in-scene labels."""
    names = ("caption", "step", "text", "ring")
    keep = {n: getattr(mod, n) for n in names if hasattr(mod, n)}
    ring0 = keep.get("ring")
    mod.caption = lambda *a, **k: None; mod.step = lambda *a, **k: None; mod.text = lambda *a, **k: None
    if ring0: mod.ring = lambda c_, x, y, r, frac, label, *a, **k: ring0(c_, x, y, r, frac, "", *a, **k)
    try:
        c.save(); mod.shot(c, i, u, d, t); c.restore()
    finally:
        for n, v in keep.items(): setattr(mod, n, v)


def badges(c, t, k, lit=0.0, a=1.0):
    """Five numbered badges in a column (the five moves); lit turns them green one by one."""
    for j in range(5):
        y = 720 + 190 * j; aa = seg(k, j * 0.15, j * 0.15 + 0.25) * a
        on = seg(lit, j * 0.18, j * 0.18 + 0.2)
        colr = mix_col(YEL, GREEN, on)
        stroke(c, circle(540, y, 70), colr, 8, aa, glow=0.6 + 0.6 * on)
        text(c, ar_num(j + 1), 540, y + 24, 80, colr, aa)


def mix_col(p, q, k): return tuple(int(lerp(p[m], q[m], clamp(k))) for m in range(3))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # every day a new danger with you: the hooks of the series, one after another
        hooks = [(s12_fryer, 1), (s17_smoke, 1), (s46_reach, 2), (s36_garage, 2), (s79_radiator, 2)]
        j = min(4, int(u / d * 5)); uu = u - j * d / 5
        replay(c, hooks[j][0], hooks[j][1], uu + 0.3 * d / 5, d / 5 * 1.3, t)
    elif i == 1:                                 # these are the five most important moves to save a life
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        badges(c, t, smooth(seg(u, 0.05 * d, 0.95 * d)))
    elif i == 2:                                 # remember them well
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        badges(c, t, 1.0, lit=smooth(seg(u, 0.05 * d, 0.95 * d)))
    elif 3 <= i <= 7:                            # the five moves, each in its own scene from the series
        mod, si = MOVES[i - 3]
        replay(c, mod, si, u, d, t)
    elif i == 8:                                 # anything hot under pressure, don't open it straight away
        replay(c, s79_radiator, 7, u, d, t)
    elif i == 9:                                 # danger doesn't ask permission, but knowing gets there first
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        badges(c, t, 1.0, lit=1.0)
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        sh = skia.Path(); sh.moveTo(540, 560); sh.lineTo(760, 640); sh.quadTo(760, 1500, 540, 1700); sh.quadTo(320, 1500, 320, 640); sh.close()
        stroke(c, sh, GREEN, 8, k, glow=0.8)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("كل يوم معاك خطر جديد", -1.0, color=YEL, px=94)
    elif i == 1: C("أهم خمس حركات… تنقذ بيها حياة", 0.0, px=78)
    elif i == 2: C("افتكرهم كويس", 0.0, color=GREEN, px=104)
    elif i == 3: step(c, u, 1); C("مش بيتنفس؟ الإسعاف… واضغط على صدره", 0.3, color=GREEN, px=66)
    elif i == 4: step(c, u, 2); C("نار في الزيت؟ غطا… وعمرك ما تحط مية", 0.3, color=GREEN, px=66)
    elif i == 5: step(c, u, 3); C("دخان؟ انزل واطي… واقفل الباب وراك", 0.3, color=GREEN, px=68)
    elif i == 6: step(c, u, 4); C("حد بيغرق؟ ارميله حاجة بتعوم", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 5); C("غاز أو موتور في مكان مقفول؟ اطلع برة", 0.3, color=GREEN, px=64)
    elif i == 8: C("سخن وتحت ضغط؟ ما تفتحهوش على طول", 0.0, color=RED, px=68)
    elif i == 9: C("الخطر مش بيستأذن… بس المعلومة بتسبقه", 0.0, color=CYAN, px=66)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.2), "whoosh", 0.05), (when(0, 0.4), "whoosh", 0.05), (when(0, 0.6), "whoosh", 0.05),
                                     (when(0, 0.8), "whoosh", 0.05), (when(2, 0.3), "rise", 0.06), (when(9, 0.4), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s90", cfg=cfg)
