"""The clip behind the door that Burghi slams: a big mouth full of teeth comes straight at us. 24 pictures a second, 640x640 (render.py --res 640x640 --step 2)."""
import math

import bpy
import kit as K
import m001_knock as M
from m001_knock import cam, live
seg, ease, lerp = K.seg, K.ease, K.lerp
TITLE, SOURCES = "", []


def shots(T):
    return [dict(t0=0, f=live(s_bite))]


def s_bite(S, T):
    K.world((.004, .02, .05), 1)
    K.Fog(5, 18, (.004, .040, .085), .5)
    a = K.anglerfish()
    a["light"].data.energy = 90
    K.light("AREA", (-4.5, -3.2, 2.6), 260, (.25, .85, 1), 2., (-.6, 0, 0))
    K.light("AREA", (-3.0, 3.0, 1.0), 330, (1, .50, .12), 2., (-.6, 0, 0))
    K.light("AREA", (-4, 0, -2.6), 60, (.15, .55, 1), 2, (-.8, 0, 0))

    def anim(t, lt, u):
        k = seg(lt, 0, 1.15)
        op = ease(seg(lt, .05, .75))
        M.flap(a, t, .16 + .50 * op)
        a["root"].location.x = lerp(.3, -3.3, k * k)
        a["root"].rotation_euler = (.05 * math.sin(lt * 11), 0, .10 * math.sin(lt * 9) * (1 - .5 * k))
        cam((-6.6, -.55, .10), (0, 0, .20), 36)
    return anim
