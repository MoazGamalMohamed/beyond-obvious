"""FILM 44, picture for the thumbnail: the loudest sound in the world shouts over the sea, the smoking island behind him; Burghi in his little taxi in front, both claws at his head."""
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
    import marac as L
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
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("sun44", 1.2)
    sea = Sea()
    IS = Isle((-3.6, 14.5, -.10), .95, True, False)
    b = T0.burghi()
    tx = Taxi(1.)
    m = Boom()
    b.parent = tx.E
    wm = K.pbr("t_thr", (.95, .80, .50), .6, alpha=.55, emit=(1, .74, .34), es=.35)
    for i in range(4):
        ring(wm, None, (1.42, 5.6, 1.45), 1.95 + .95 * i, .05 + .012 * i, (PI / 2, 0, 0))
    keylight(1.55, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(1., [(.9, 5, 1.6 + 1.3 * i, .16, .18) for i in range(3)])
        IS.put(3., 1.35)
        m.put(1.03, (1.42, 4.9, .0), 1.72, -.22, look=(-.55, -.35), wide=1.05, blink=9, brow=-.1, jaw=1., amp=1.1, arms=(.0, 1.15))
        tx.put(1., (-1.0, 2.55, .22), .42, 0, -.14, .10, spin=0, km=0, puff=False, speed=0)
        bu(T, 1., 1., b, -.05, -.12, 0, z=.14, look=(.75, .45), wide=1.5, brow=1.2, tilt=-.12, arms=(2.5, 2.5), blink=9)
        cam((-.10, -1.55, .95), (.12, 3.0, 1.62), 24.5, roll=.05)

    return anim
