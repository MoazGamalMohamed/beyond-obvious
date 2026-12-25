"""FILM 53, picture for the thumbnail: it rains dinner; the robot cook has his arms open, and behind him stands somebody with a bad conscience."""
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
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, phone, rig, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import skymeat as M3
    from skymeat import BONEW, FAT, HEADR, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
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
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("noon53", 1.9)
    yard(53, (4.9, 15), -.3, ((-6.0, 14.5, 1.5, 1),), ((-9, 9, 12.5),))
    b = burghi()
    f = crouch(1.0)
    W_ = Waiter()
    CT = Cat()
    FK = fork(None, 1.25)
    r = random.Random(8)
    IT = []
    for i in range(30):
        k = (0, 1, 2, 3, 0)[i % 5]
        y = r.uniform(5.2, 9.5)
        x = r.uniform(-.40, .40) * y
        IT.append((steak(k, None, r.uniform(.75, 1.15)), x, y, r.uniform(1.0, 4.4), r.uniform(-1, 1), r.uniform(-1, 1)))
    BG = steak(0, None, 2.3)
    keylight(1.6, (0, 1.3, 1.7))

    def anim(t, lt, u):
        for o, x, y, z_, a, c in IT:
            o.location = (x, y, z_)
            o.rotation_euler = (.5 * a, 1.2 * c, .5 * a)
        BG.location, BG.rotation_euler = (.62, 4.55, 2.32), (.15, .45, .1)
        bu(T, t, lt, b, .55, 4.9, .05, z=.10, look=(.05, .95), wide=1.8, brow=1.2, tilt=.10, nod=-.12, arms=(2.5, 2.5), blink=1.)
        f.R.location, f.R.rotation_euler = (1.95, 5.8, 0), (0, 0, -.35)
        f.pose(t, look=(-.3, .9), wide=1.7, brow=1.2, talk=.9, blink=1., a=(.46, -.20, 1.55), b=(-.46, -.20, 1.55))
        W_.put(t, (-1.75, 5.9, 0), .45, 1.30, (.7, .4), 1.1, 1., -.5, .2, 0, .15, 0, .06, None, wa=(.10, -.40, .98))
        CT.put(t, (-.62, 4.35, .02), -.1, .95, (.3, .95), 1.5, 1., 1., -.2, .5, 0, 0)
        FK.location, FK.rotation_euler = (1.18, 4.6, 1.15), (-.1, .35, 0)
        cam((.0, .85, 1.25), (.05, 6, 1.72), 22, roll=.03)
        return {}
    return anim
