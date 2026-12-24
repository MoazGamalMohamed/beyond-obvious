"""FILM 43, picture for the thumbnail: the greatest book in the world has a gap as high as a robot; Burghi stands in it, holds up a billion years with both claws and is caught; over the edge the librarian looks down at him."""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import marac as L
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Paper, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    S0.library(.85)
    r = random.Random(6)
    for j in range(5):                                                                    # old dark pages, aslant, under the gap
        o = hb(SCHIST(j), None, (.55 + r.uniform(-.06, .06), 3.0, -.02 + .105 * j), (1.62, .72, .050), bevel=.018)
        o.rotation_euler = (0, .10, 0)
    for j in range(6):                                                                    # young bright pages, level, over it
        hb(ROCK((3, 1, 0, 5, 2, 7)[j]), None, (.55 + r.uniform(-.06, .06), 3.0, 1.62 + .115 * j), (1.62, .72, .055), bevel=.018)
    for i in range(26):                                                                   # torn edges like teeth
        x = -1.0 + .125 * i
        h = r.uniform(.05, .17)
        K.prim("cone", "ter", ROCK(3), None, loc=(x, 2.32, 1.57 - h / 2), rot=(PI, 0, 0), radius1=.075, radius2=.004, depth=h, vertices=5)
    hb(glow("s_tgl", (1, .60, .16), 2.0), None, (.55, 3.72, 1.0), (1.75, .02, .75), bevel=0)
    LL = K.light("POINT", (.4, 2.9, 1.0), 26, (1, .66, .26), .2)
    LL.visible_glossy = False
    b = S0.burghi()
    b.scale = (.98,) * 3
    p = Paper(1.25)
    keylight(1.7, (0, 2.6, 1.3))

    def anim(t, lt, u):
        bu(T, 1., 1., b, .42, 2.05, -.10, z=-.10, look=(-.25, .75), wide=1.45, brow=1.2, tilt=.06, arms=(2.75, 2.75), blink=9)
        p.put(1., (-1.02, 2.55, .55), .55, look=(.75, -.25), wide=.75, brow=-1.2, jaw=.25, blink=9, head=(.10, -.10, .05))
        cam((-.05, -1.15, 1.15), (.02, 3.0, 1.22), 27, roll=-.035)

    return anim
