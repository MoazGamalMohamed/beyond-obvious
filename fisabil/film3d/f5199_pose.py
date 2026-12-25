"""test"""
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
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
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
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_pose)), dict(t0=w(1) - .3, f=live(s_pose)), dict(t0=w(2) - .3, f=live(s_pose)), dict(t0=w(3) - .3, f=live(s_pose)),
            dict(t0=w(4) - .3, f=live(s_pose)), dict(t0=w(5) - .3, f=live(s_pose))]


def s_pose(S, T):
    """x"""
    P.air("sand51", 1.5)
    dunes(0, 13, (1.5, 26), (-14, 14), .05)
    z = ziad((0, 5, 0))
    V_ = [(-.36, -.30, 1.0, -.1, .3), (-.30, -.17, .98, 1.15, .1), (-.30, -.26, 1.02, .7, .3), (-.24, -.30, 1.04, .2, .9), (-.30, -.22, .97, 1.0, .5), (-.20, -.33, 1.06, .0, 1.2)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        i = sum(t >= T.w(k) - .31 for k in range(1, 6))
        zi(T, t, z, (.54, -.26, 1.14, .1, .2) if i % 2 else (.40, -.40, 1.2, -.3, .8), V_[i], 1, yaw=.3, lean=.03, brows=.9, blink=9)
        cam((.1, 2.2, 1.35), (0, 5, 1.05), 26)
        return {}
    return anim
