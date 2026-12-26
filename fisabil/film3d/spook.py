"""Film 6: the ghost that Burghi imagines: a round head, a wavy skirt of mist and the cap of a telegraph clerk."""
import math

try:
    import kit as K
except ImportError:
    pass
PI = math.pi


def mat():
    return K.pbr("gsm2", (.34, .74, .66), .7, sss=.4, emit=(.10, .55, .45), es=.10, alpha=.92)


def ring(q, a, t):
    """The point of the skin at height share q (0 = crown, 1 = hem), angle a, time t."""
    if q < .55:
        b = q / .55 * 2.35
        r, z, k = .36 * math.sin(b), .82 + .36 * math.cos(b), 1
    else:
        s = (q - .55) / .45
        r, z = .256 + .19 * s ** 1.2, .567 - .64 * s
        k = 1 + .15 * s * math.sin(6 * a + 2 * t) + .05 * s * math.sin(3 * a - 3 * t)
        z += .05 * max(0, s - .7) * math.sin(6 * a + 4 * t)
    return r * k * math.cos(a), r * k * math.sin(a), z


def cap(G):
    """A clerk's cap, a little too small."""
    E = K.empty("gcap", (.05, -.02, 1.13), G)
    E.rotation_euler = (.10, .16, 0)
    na, go = K.pbr("gcn", (.02, .05, .16), .6, bump=.3, bscale=60), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "gc", na, E, loc=(0, 0, .03), radius=.20, depth=.10, vertices=60, bevel=.02)
    K.prim("cylinder", "gc", na, E, loc=(0, 0, .11), radius=.255, depth=.055, vertices=60, bevel=.025)
    K.prim("torus", "gc", go, E, loc=(0, 0, .015), major_radius=.202, minor_radius=.012, major_segments=60)
    K.prim("cylinder", "gc", K.pbr("gcv", (.01, .01, .015), .2, coat=1.), E, loc=(0, -.17, -.015), rot=(.22, 0, 0), scale=(1, .75, 1), radius=.17, depth=.016, vertices=60, bevel=.006)
    return E
