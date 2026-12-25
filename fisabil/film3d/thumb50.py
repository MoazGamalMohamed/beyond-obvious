"""FILM 50, picture for the thumbnail: Burghi on his folding chair in the middle of an empty sea, the deed in his claw; behind him his island is only a dashed line."""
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
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(2, 2, "NPR"), (7, 7, "NPR")]


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("eve50", 1.6)
    Se = Sea(.55, (.9, 25), (-14, 14), (150, 100))
    b = owner()
    D_ = deed(None, (0, 0, 0), .95)
    CH = Chair()
    gm = glow("a_dth", (1, .80, .36), 1.7)
    p = []
    for x in np.linspace(-1, 1, 25):
        p.append((3.4 * x, .15 + .95 * max(0, 1 - x * x) ** .7 + .10 * math.sin(6 * x)))
    for i in range(8):
        p.append((1.35 + .30 * (i / 7) ** 2, 1.25 + 1.55 * i / 7))
    for j in range(5):
        w = PI * (.05 + .225 * j)
        for i in range(1, 5):
            p.append((1.65 + .27 * i * math.cos(w), 2.85 + .24 * i * math.sin(w) - .05 * i * i))
    for x, z_ in p:
        ball(gm, None, (2.9 + 1.02 * x, 10.5, .15 + 1.12 * z_), .125)
    keylight(1.6, (0, 2.6, 1.4))

    def anim(t, lt, u):
        Se.put(2.)
        CH.put((-1.75, 3.75, -.02), .35, 1.25, 0, (.05, -.10))
        bu(T, 1., 1., b, -.88, 3.15, .25, z=.14, look=(.75, .25), wide=1.75, brow=1.5, tilt=.14, arms=(2.6, 1.9), blink=9)
        D_.location, D_.rotation_euler = (-.27, 2.95, 1.02), (-.10, .16, .15)
        cam((.10, -.35, .80), (.12, 3.4, 1.10), 29, roll=.05)
    return anim
