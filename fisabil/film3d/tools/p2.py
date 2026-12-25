import re
p='m002_button.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r('top.rotation_euler = (-.42, 0, 0)                       # slopes down towards +y (towards the heroes)','top.rotation_euler = (.40, 0, 0)                        # slopes down towards the camera')
r('scale=(.95, .26, .40), bevel=.05','scale=(.95, .24, .36), bevel=.05'); r('loc=(0, .0, .40)','loc=(0, .0, .36)')
r('emit=(.05, 1, .30), es=1.6','emit=(.02, 1, .15), es=.45'); r('emit=(1, .04, .02), es=1.2)','emit=(1, .02, .01), es=.35)')
r('emit=(1, .04, .02), es=1.1)','emit=(1, .02, .01), es=.30)')
# console camera
r('cam((lerp(-1.05, .30, ease(u)), -1.72, 1.10 + .10 * u), (.10, .2, 1.22), 23)','cam((lerp(-1.05, .25, ease(u)), -2.0, 1.50 + .10 * u), (.08, .0, 1.20), 23)')
r('brow=.6, yaw=.04, nod=.16, arms=(.2, 1.1 * k + .05 * math.sin(t * 16)), blink=lt - .9)\n        cam((-.75 + .22 * ease(u), -1.42 + .12 * u, 1.16), (-.42, -.35, 1.10), 34)',
  'brow=.0, yaw=.04, nod=.16, arms=(.2, 1.1 * k + .05 * math.sin(t * 16)), blink=lt - .9)\n        cam((-.80 + .30 * ease(u), -1.66 + .14 * u, 1.36), (-.42, -.30, 1.06), 30)')
r('lerp(1.34, 1.52, k)), (x - .02, lerp(-.95, -.05, k), lerp(.96, 1.52, k))','lerp(1.50, 1.52, k)), (x - .02, lerp(-.95, -.05, k), lerp(.96, 1.45, k))')
# dive lights
r('''    K.light("AREA", (-4, -5, 7), 700, (.3, .6, 1), 5, (0, 0, 0))
    K.light("AREA", (5, 3, -3), 260, (1, .15, .6), 3, (0, 0, 0))''','''    rig = K.empty("rig")                                     # the lights fall with the sub
    K.light("AREA", (-4, -5, 7), 2600, (.40, .72, 1), 4, (0, 0, 0), rig)
    K.light("AREA", (4, -6, -1), 900, (1, .75, .45), 3, (0, 0, 0), rig)
    K.light("AREA", (5, 4, -3), 1500, (1, .12, .6), 3, (0, 0, 0), rig)''')
r('        sub.location = (0, 0, z)\n','        sub.location = (0, 0, z)\n        rig.location.z = z\n')
# hand
r('(-.10, -.40, 1.38, -.1, 1.3), op)','(-.29, -.40, 1.36, -1.25, .15), op)')
r('''Vector((R[0] + .02, R[1] - .05, R[2] + .09))
        btn.location = o
        btn.rotation_euler = (.5, .1, 0)''','''Vector((R[0] + .01, R[1] - .055, R[2] + .10))
        btn.location = o
        btn.rotation_euler = (PI / 2 - .1, 0, z.rotation_euler.z + .1)''')
r('btn.scale = (op,) * 3 if op','btn.scale = (.95 * op,) * 3 if op')
r('yaw=lerp(.0, .12, k), pitch=lerp(-.05, .36, op)','yaw=lerp(.0, .12, k) - .42 * op, pitch=lerp(-.05, .10, op)')
r('(lerp(.0, .16, op), 0, lerp(1.36, 1.40, op)), lerp(22, 32, op)','(lerp(.0, .10, op), 0, lerp(1.36, 1.45, op)), lerp(22, 28, op)')
# wall
r('sub.scale = (.55,) * 3','sub.scale = (.85,) * 3'); r('5200, (.12, .32, 1), 12','26000, (.10, .38, 1), 9'); r('3000, (.9, .1, .55), 10','16000, (1, .08, .5), 8')
r('K.world((.003, .006, .03), 1)\n    K.Fog(14, 52','K.world((.01, .02, .08), 1)\n    K.Fog(18, 70')
r('(.10, .055, .12), .75, bump=.8, bscale=2.5, col2=(.03, .05, .11)','(.30, .20, .34), .7, bump=.8, bscale=2.5, col2=(.10, .16, .30)')
r('K.light("POINT", (0, -.9, .4), 90, (1, .7, .4), .2, None, sub)','K.light("AREA", (-1.6, -3.2, 1.6), 420, (1, .85, .6), 1.6, (0, 0, 0), sub)')
# tank
r('K.world((.95, .42, .10), .55)','K.world((.95, .88, .74), .6)'); r('"t_f", (.98, .42, .06), .5, coat=.2','"t_f", (.93, .80, .56), .6')
r('scale=(40, .1, 20), size=2)\n    rock','scale=(60, .1, 40), size=2)\n    rock'); r('scale=(40, 40, .1)','scale=(60, 60, .1)')
r('(.02, .42, .80), .03, coat=1., alpha=.20','(.0, .28, .85), .03, coat=1., alpha=.36')
r('def giant(loc=(0, 2.55, .5)','def giant(loc=(0, 2.75, 2.5)')
r('.33 * rg * math.sin(PI * min(1, k * 1.05)) * (k < .97)','.62 * rg * math.sin(PI * min(1, k * 1.05)) * (k < .97)')
r('    return R\n\n\ndef waves','''    under = [Vector(v.co) for v in o.data.vertices if v.co.z < .05]
    K.prim("cylinder", "e_b", rock, R, loc=(0, 0, .02), scale=(1.0, .80, 1), radius=1.86, depth=.10, vertices=64)     # closes it underneath
    rope = K.pbr("e_rope", (.95, .62, .05), .4, coat=.4)
    ring = K.prim("torus", "e_ring", K.pbr("e_st", (.8, .82, .85), .2, 1.), R, loc=(0, 0, 4.52), rot=(PI / 2, 0, 0), major_radius=.16, minor_radius=.035, major_segments=40)
    return R


def rope():
    """The mountain hangs from this, like a toy from a crane."""
    H = K.empty("hook")
    st = K.pbr("h_st", (.95, .30, .03), .3, coat=.6)
    K.tube("h_c", [(0, 0, .5), (0, 0, 14)], .035, K.pbr("h_c", (.10, .10, .12), .4, 1.), H)
    K.prim("cube", "h_b", st, H, loc=(0, 0, .48), scale=(.17, .12, .16), bevel=.04, size=2)
    K.tube("h_h", [(.17 * math.cos(q * .5), 0, .10 + .17 * math.sin(q * .5) * 1.15) for q in range(-6, 5)] + [(0, 0, .34)], .035, K.pbr("h_m", (.8, .82, .85), .2, 1.), H)
    return H


def waves''')
r('    under = [Vector(v.co) for v in o.data.vertices if v.co.z < .05]\n','')
r('    rope = K.pbr("e_rope", (.95, .62, .05), .4, coat=.4)\n    ring = K.prim','    K.prim')
r('''    b = giant()
    drop = T.w(9, 3)''','''    b = giant()
    H = rope()
    drop = T.w(9, 3)''')
r('E.location = (0, 0, lerp(lerp(9.6, 6.6, k), 3.4, f))','E.location = (0, 0, lerp(lerp(9.6, 6.1, k), 3.4, f))\n        H.location = (0, 0, lerp(lerp(9.6, 6.1, k), 7.4, ease(seg(lt, drop, drop + .5))) + 4.46)\n        E.rotation_euler = H.rotation_euler = (0, .05 * math.sin(t * 2.2) * (1 - f), .5 * (1 - k))')
r('        E.rotation_euler = (0, 0, .5 * (1 - k))\n','')
r('cam((13.5 * math.sin(q), -13.2 * math.cos(q), 4.6 + 1.6 * u), (0, 0, 4.9), 27)','cam((15.5 * math.sin(q), -15.2 * math.cos(q), 6.4 + 1.0 * u), (0, 0, lerp(6.6, 5.2, f)), 27)')
r('wide=.1, brow=.8, yaw=.12','wide=.1, brow=.0, yaw=.12'); r('wide=.1, brow=.9, yaw=-.15','wide=.1, brow=.0, yaw=-.15')
# hungry
r('((.08, -.25, 1.10, .3, 1.45), (-.08, -.25, 1.06, .3, 1.45))','((.15, -.20, 1.12, .25, 2.6), (-.15, -.20, 1.05, .25, 2.6))')
r('((.40, -.30, 1.20, .1, .8), (-.40, -.30, 1.20, .1, .8))','((.40, -.24, 1.36, -.9, .3), (-.40, -.24, 1.36, -.9, .3))')
# deck
r('K.world((.24, .56, 1.), 1.0)\n    K.Fog(60, 260, (.55, .80, 1.), .12)','K.world((.10, .40, 1.), 1.0)\n    K.Fog(120, 500, (.45, .75, 1.), .10)')
r('4.2, (1, .92, .78), .02','6.0, (1, .90, .72), .02'); r('scale=(2.1, 1.3, 1.5), bevel=.15','scale=(2.1, 1.3, 1.5), bevel=.08')
r('L.scale = (1.25,) * 3','L.scale = (1.5,) * 3')
r('cam((1.9 - 1.1 * ease(u), -4.3 + .4 * u, .75 + .35 * u), (lerp(.2, .75, ease(u)), .6, 1.50), 25','cam((1.7 - 1.0 * ease(u), -3.5 + .3 * u, .80 + .35 * u), (lerp(.0, .75, ease(u)), .5, 1.52), 25')
r('brow=.2, yaw=.35, arms=(0, .9 * k)','brow=-.6, yaw=.35, arms=(.5 * k, 1.9 * k + .15 * math.sin(t * 14))')
# vow
r('(1, .25, .12), .6, (0, .1, 1.5))','(1, .25, .12), .6, (0, .1, 1.5))\n    K.light("AREA", (.5, -1.9, 1.7), 30, (1, .86, .7), .8, (0, .1, 1.6))')
# list
r('cam((lerp(-.62, .28, ease(u)), lerp(-1.75, -1.62, u), lerp(.62, 1.02, ease(u))), (lerp(.0, .10, u), -.10, lerp(.74, 1.02, ease(u))), 27)','''q = ease(seg(t, k0 - .45, k0 + .1))
        cam((lerp(-.75, .05, ease(seg(lt, 0, 3.6))), lerp(-2.15, -2.0, u), lerp(1.05, 1.25, q)), (lerp(.0, .10, q), -.20, lerp(.62, 1.05, q)), lerp(29, 26, q))''')
r('wide=.15 + .85 * hit, brow=lerp(.9, -1, hit)','wide=.15 + .85 * hit, brow=lerp(.0, -1, hit)')
open(p,'w').write(s)
c=open('cast.py').read()
c=c.replace('coat=.6, bump=.9, bscale=7, alpha=.72, sss=.15)','coat=.5, bump=.25, bscale=5, alpha=.80, sss=.1)').replace('k = 1 + .16 * noise.noise(v.co * 2.3) + .07 * noise.noise(v.co * 6.1)','k = 1 + .10 * noise.noise(v.co * 1.7) - .13 * abs(noise.noise(v.co * 3.1)) - .05 * abs(noise.noise(v.co * 7.))')
open('cast.py','w').write(c)
