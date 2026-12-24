"""FILM 40, picture for the thumbnail: Burghi shouts into a brass telephone; its cord runs through space to a golden postman-probe on a bicycle who keeps his mouth shut; Saturn behind them."""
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
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    import post as S0
    from post import Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("nit40", 1.2)
    O.stars(900, 21, 60., 1.6)
    keylight(2.5, (0, 3.0, 1.2))
    J = S0.planet("sat", 2.5, (2.0, 12, 3.1), 420, 210)
    J.rotation_euler = (.42, .30, 0)
    S0.rings_(J, 3.3, 5.4)
    v = Postman(True, s=1.05)
    b = S0.burghi()
    ph, H, D = S0.phone(None, (-1.05, 1.55, .42), 1.5)
    cd = K.tube("crd", [(0, 0, 0)] * 90, .016, S0.TOM(), None)

    def anim(t, lt, u):
        v.E.location, v.E.rotation_euler = (.62, 2.75, .22), (0, .10, -.14)
        v.pose(t, go=.5, look=(-.75, .10), wide=.95, brow=.7, blink=9, hum=0, smile=-1.1, dish=(.12, -.16))
        bu(T, 1., 1., b, -.78, 1.85, .30, z=.36, look=(.6, .10), wide=1.5, brow=-.5, tilt=.12, arms=(.7, 1.75), blink=9)
        p = Vector((-.34, 1.46, 1.42))
        H.parent = None
        H.location, H.scale, H.rotation_euler = p, (1.7,) * 3, (0, -.75, .25)
        c = np.linspace(0, 1, 90)
        A.pts(cd, [(lerp(-.22, .62, q) + .035 * math.sin(75 * q), lerp(1.5, 2.45, q) + .03 * math.cos(75 * q), lerp(1.25, 1.36, q) - .62 * math.sin(PI * q)) for q in c])
        cam((.0, -.75, 1.05), (.0, 3.0, 1.06), 26, roll=-.05)
        return {}
    return anim
