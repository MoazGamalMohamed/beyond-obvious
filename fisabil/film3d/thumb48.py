"""FILM 48, picture for the thumbnail: Burghi, inspector's cap askew, hangs on a switch as large as a door that stands in the shining sea; night over it."""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import milky as Y0
    from milky import Milk, Boat, insp, BRAS, IVOR, LUM
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Discover"), (7, 7, "Discover")]


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("nite48", 1.15)
    stars(420, 480)
    Se = Milk(amp=.6, k=.62)
    SW = K.empty("swi", (.78, 3.9, 1.28))
    hb(IVOR(), SW, (0, 0, 0), (.62, .10, .98), bevel=.08)
    hb(BRAS(), SW, (0, -.10, 0), (.34, .03, .56), bevel=.05)
    LV = K.empty("lev", (0, -.12, 0), SW)
    hb(S0.TOM(), LV, (0, -.10, .16), (.24, .16, .30), bevel=.07)
    LV.rotation_euler = (.38, 0, 0)
    for q in (-1, 1):
        cyl(BRAS(), SW, (0, -.10, q * .78), .06, .03, (PI / 2, 0, 0))
    b = insp()
    ll = K.light("AREA", (.1, 2.2, -.1), 110, (.75, 1., .50), 3.2, tgt=(0, 3.6, 1.3))
    keylight(1.5, (0, 2.6, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(1.)
        SW.rotation_euler = (0, .07, -.12)
        bu(T, 1., 1., b, -.52, 3.05, .42, z=.16, look=(.7, .1), wide=1.7, brow=1.5, tilt=-.14, arms=(2.5, 2.2), blink=9)
        cam((-.05, -.45, 1.05), (.10, 3.2, 1.22), 30, roll=-.05)
    return anim
