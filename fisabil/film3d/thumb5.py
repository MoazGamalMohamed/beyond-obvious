"""Thumbnail of film 5: a snowed-in June. A giant with a child's eyes stands behind the two heroes, and even the sunflower wears a woolly hat."""
import math

import f514_monster as F  # noqa: F401  (loads the kit)

try:
    import cast as C
    import kit as K
    import villa as V
    from f402_crowd import place
    from f501_june import flakes, snowfall
    from m001_knock import UP, cam, hands, live
except ImportError:
    pass


def s_thumb(S, T):
    K.world((.020, .010, .085), 1)
    K.Fog(12, 46, (.12, .05, .30), .7)
    V.snowfield(5)
    V.pines(22, 6, 7.)
    M = F.Creature((.92, .95, -.35), -.12, 1.32)
    (z, *_), b = V.ziad((-1.08, -1.15, 0), .25), V.burghi()
    V.sunflower((1.72, -1.05, -.35), 1.05)
    fl = flakes(420, 5)
    K.light("AREA", (-3, -5, 4), 190, (1, .92, .82), 1.8, (0, 0, 1.2))
    K.light("AREA", (3.4, -2.6, .7), 130, (.25, .75, 1), 1.4, (.9, .6, 1.4))
    K.light("AREA", (-2.8, 2.6, 3.2), 240, (.95, .25, .75), 1.4, (-.5, -.6, 1.2))
    K.light("AREA", (2.8, 3.2, 3.4), 420, (.35, .60, 1), 1.2, (.9, .9, 2.2))

    def anim(t, lt, u):
        M.pose(t, look=(-.6, -.55), wide=.5, arms=((1.35, .5), (1.35, .5)), nod=.16, yaw=-.15, tilt=-.10, blink=9, lid=.1, lean=.06)
        place(b, -.10, -1.25, 0, .08)
        C.act(t, .95, look=(.6, .7), wide=1, brow=-1, yaw=.10, arms=(2.4, 2.4), blink=9)
        hands(z, UP, UP, 1)
        K.face(z, brows=1, lids=1, jaw=.9, yaw=.15, pitch=-.02, blink=9)
        snowfall(fl, t)
        cam((0, -4.7, 1.25), (0, 0, 1.28), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
