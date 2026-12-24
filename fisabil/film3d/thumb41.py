"""FILM 41, picture for the thumbnail: Burghi has pulled a rope out of the old well; it stands up between him and us as a huge question mark, with a straw bonnet and two enormous eyes."""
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
    import eel as S0
    from eel import Eel, Well, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    S0.green(1.5, "mud41", (.085, .130, .038), blades=2600, tgt=(0, 3, 1.1))
    for x, y, r, c in ((-3.6, 9., .4, 0), (4.0, 9.5, -.4, 1)):
        S0.cottage((x, y, 0), 1.3, r, c, lit=True)
    ball(glow("e_tsn", (1, .52, .13), 1.25), None, (7.6, 46, 11.5), (8.4, .2, 8.4))
    keylight(2.3, (0, 2.6, 1.1))
    wl = Well((1.0, 3.3, 0))
    b = S0.burghi()
    e = Eel(r=.095, big=1.25, n=80, name="tmb")

    def anim(t, lt, u):
        wl.set(0, .55, 0)
        q = S0.even(S0.SIGN["ask"], 60)
        up = [(.80 + .74 * p[0], 1.95, .92 + .98 * p[1]) for p in q]
        e.put(S0.even(up + [(.80, 2.05, 1.0), (.84, 2.30, .98), (.92, 2.75, .90), (.95, 3.0, .55)], 80), t, look=(-.1, 0), wide=1.35, yaw=.05, blink=9, brow=1.)
        bu(T, 1., 1., b, -.72, 2.05, .35, z=.02, look=(.75, .25), wide=1.6, brow=1.3, tilt=.12, arms=(1.75, 1.6), blink=9)
        cam((.0, -.95, 1.00), (.05, 3.0, 1.21), 26, roll=-.04)
        return {}
    return anim
