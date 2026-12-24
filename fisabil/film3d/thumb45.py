"""FILM 45, picture for the thumbnail: a ship of ice with a big grin towers over the sea, the sun sweats beside her; agent Burghi in front with hat, moustache and the smoking secret parcel."""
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
    import iceship as D0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("lake45", 1.35)
    sea = Sea()
    SH = Ship(True, 0, True, "shp")
    b, ts = agent()
    pc = parcel(None, (-.20, 2.25, .585), 1.35)
    SM = Puffs(12, (.80, .84, .66), .16)
    hb(O.WOOD(1), None, (-.95, 2.55, .30), (1.0, .55, .05), bevel=.01)
    SU = K.empty("sun", (-.15, 14, 6.35))
    ball(glow("i_sn6", (1, .62, .12), 1.1), SU, (0, 0, 0), 1.25)
    for i in range(12):
        E = K.empty("ray", (0, 0, 0), SU)
        E.rotation_euler = (0, i * PI / 6, 0)
        K.prim("cone", "ray", MUST(), E, loc=(0, 0, 1.75), radius1=.24, radius2=.02, depth=.62, vertices=4)
    ey = Eyes(SU, (0, -1.22, .15), 2.6)
    for q, x in ((.9, -.95), (.55, .95), (.2, -1.15)):
        ball(K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.), SU, (x, -1.0, q), (.10, .06, .16))
    keylight(1.5, (0, 2.6, 1.3))

    def anim(t, lt, u):
        sea.put(1.)
        SH.put(1., (1.62, 5.6, -.15), -.42, 1.22, look=(-.55, -.35), wide=1.15, blink=9, brow=.5, jaw=.55, roll=.03)
        ey.put(look=(.7, -.4), wide=1.1, brow=1.1, blink=9)
        bu(T, 1., 1., b, -.92, 2.45, .30, z=.36, look=(.55, .25), wide=1.45, brow=1.0, tilt=-.08, arms=(1.7, 2.3), blink=9)
        ts.put(1., 0)
        SM.put(1.3, (-.20, 2.2, .85), (.05, 0, .30), .07)
        cam((-.10, -1.35, 1.10), (.10, 3.0, 1.50), 24.5, roll=-.05)

    return anim
