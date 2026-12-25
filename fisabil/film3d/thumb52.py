"""FILM 52, picture for the thumbnail: the fire himself, awake and as big as a house, looks out of his hole at two very small firemen with one bucket."""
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
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
    P.air("nite52", 1.8)
    stars(200, 32, (24, 44))
    PT = Pit((0, 11.5), 5.2, 2.6, None, 24, lit=420)
    FL = Flames([p for p in PT.spots(230, 14, .45, (.35, .9)) if abs(p[0]) > 2.1 or p[1] > 13.5], 14)
    BZ = Blaze(5.4)
    LI = K.light("POINT", (0, 7.4, 2.4), 330, (1, .50, .14), .6)
    b = burghi()
    BK, _ = bucket(None, .85)
    keylight(1.05, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        PT.light(t)
        BZ.put((1.05, 11.2, -1.05), t, 1, (-.55, -.65), 1.25, 9, .9, 0, .22, 0, ((.60, -.20, .34), (-.62, -.20, .52)), 1., .03, mood=-.6)
        bu(T, 1., 1., b, -1.55, 4.3, .30, z=-.02, look=(.70, .45), wide=1.75, brow=1.5, tilt=-.10, arms=(2.5, 2.2), blink=9)
        BK.location, BK.rotation_euler = (-.88, 4.0, 1.38), (0, .35, 0)
        cam((-.05, .35, .95), (.0, 5, 1.55), 25, roll=-.04)
        return {}
    return anim
