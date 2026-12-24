"""FILM 38, picture for the thumbnail: a red glove as big as a head flies out of the dark straight at us and the pane between us cracks; behind it the small champion, eyes wild; Burghi thrown back, mouth open."""
import math
import random

try:
    import bpy  # noqa: F401
    import kit as K
    import punch as R
    from club import bu
    from m001_knock import cam, live
    from punch import Champ, glow, key, mat, water
except ImportError:            # finish.py reads this file outside Blender
    pass
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    bb = water("lag38", 1.15, seed=3)
    R.floor(seed=3)
    cr = R.stands(60, 4.6, 3)
    key(1.25, (0, 2.2, .9))
    c = Champ("champ", 1.9)
    b = R.burghi()
    K.light("POINT", (.35, .55, 1.25), 9, (1, .80, .50), .2).visible_glossy = False
    ck = glow("p_ckt", (1, .92, .66), .8)
    r = random.Random(5)
    o = (.17, .62, .98)
    for i in range(9):
        a = 2 * math.pi * i / 9 + r.uniform(-.2, .2)
        q, w = r.uniform(.22, .42), r.uniform(-.25, .25)
        P = [(o[0] + (.17 + q * k / 4) * math.cos(a + w * k / 4), o[1], o[2] + (.17 + q * k / 4) * math.sin(a + w * k / 4)) for k in range(1, 5)]
        K.tube("ck", P, .0038, ck, None, [1.3, 1., .7, .2])
    for q in (.27,):
        for i in range(9):
            if r.random() < .7:
                a, d = 2 * math.pi * i / 9, 2 * math.pi / 9
                K.tube("ck", [(o[0] + q * math.cos(a), o[1], o[2] + q * math.sin(a)), (o[0] + q * 1.06 * math.cos(a + d), o[1], o[2] + q * 1.06 * math.sin(a + d))], .0026, ck, None)

    def anim(t, lt, u):
        bb(t)
        cr(t, .8)
        c.pose(1.2, (.52, 2.75, .42), -.14, rear=.72, curl=.1, wide=1.25, brow=.9, look=(-.2, .0), fists=((-.26, -.16, .16), (-.02, -.80, -.42)), blink=9)
        bu(T, 1., 1., b, -.80, 1.95, .10, z=.02, look=(.8, .1), wide=1.6, brow=.95, tilt=-.16, arms=(1.9, 1.5), blink=9)
        cam((-.05, -.62, .98), (.02, 3.0, 1.02), 24, roll=-.04)
        return {}
    return anim
