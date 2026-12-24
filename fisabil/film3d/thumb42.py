"""FILM 42, picture for the thumbnail: she sits on her nest and spreads both wings over the eggs, innocent and terrified; a robot with a police lamp leans in with a pair of handcuffs."""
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
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import rishe as S0
    from rishe import FEA, TEAL, TOM, Chick, Nest, Rishe, egg, hb, keylight, page
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    S0.gobi(1.25, tgt=(0, 3, 1.1))
    ball(glow("e_tsn", (1, .52, .13), 1.2), None, (9.5, 60, 13.5), (8.5, .2, 8.5))
    n = Nest((.50, 2.05, 0), s=1.05, m=TEAL(1))
    v = Rishe(bag=False, name="tmb")
    b = S0.burghi()
    H = K.empty("cuf", (0, 0, 0))
    ring(IRON(), H, (-.13, 0, 0), .115, .020, (PI / 2, 0, 0))
    ring(IRON(), H, (.17, .02, -.03), .115, .020, (PI / 2, 0, .3))
    for i in range(3):
        ring(IRON(), H, (-.02 + .035 * i, 0, -.005 * i), .022, .007, (PI / 2 * (i % 2), 0, 0))
    keylight(1.6, (0, 2.6, 1.1))

    def anim(t, lt, u):
        v.put(t, (.50, 2.12, .04), -.10, crouch=1., look=(-.9, .10), wide=1.35, blink=9, brow=1.3, wing=1.0, lift=.10, turn=-.30, jaw=.45, head=(.06, 0, .04))
        bu(T, 1., 1., b, -.80, 2.05, .55, z=-.10, look=(.85, .05), wide=.9, brow=-1.2, tilt=-.10, arms=(.4, 1.75), blink=9)
        H.location = (-.10, 1.75, .76)
        H.rotation_euler = (.1, .25, .1)
        cam((.02, -1.0, 1.02), (-.02, 3.0, 1.16), 26, roll=.04)

    return anim
