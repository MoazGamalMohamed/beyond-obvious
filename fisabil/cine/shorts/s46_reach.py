# -*- coding: utf-8 -*-
"""Physics of Danger daily short J46: you jump in to save someone drowning. A panicking person climbs on anything to keep
the head up, rescuer included, and their weight pushes you under. Shout, reach, throw; only trained rescuers go in.
    python fisabil/cine/shorts/s46_reach.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s27_drowning import beach, surface_water, WL, SHORE

SCRIPT = os.path.join(HERE, "films", "shorts", "S46_reach_throw.md")
PRE = "FS-P046"; SECTION = {3, 6, 10}
VX = 720; VS = 1.3                                          # the person in the water
_R = np.random.default_rng(46).random((40, 4))


def victim(c, x, t, a=1.0, sink=0.0, hands=None, fear=1.0, lift=0.0):
    bob = 10 * math.sin(t * 3.1)
    hp = (x, WL + 150 * VS + bob + 120 * sink - 90 * lift)
    ph = t * 7
    h = hands or ((x - 90 * VS, hp[1] - 190 * VS + 30 * math.sin(ph)), (x + 90 * VS, hp[1] - 190 * VS + 30 * math.sin(ph + 1.5)))
    figure(c, hp, VS, t, a, facing=-1, head_tilt=-18, fear=fear, hands=h, arm_len=58,
           feet=((x - 10, hp[1] + 60 * VS), (x + 12, hp[1] + 58 * VS)))
    return hp

def rescuer(c, x, t, a=1.0, sink=0.0, fear=0.0, **kw):
    hp = (x, WL + 140 * VS + 120 * sink)
    figure(c, hp, VS, t, a, facing=1, fear=fear, arm_len=58, feet=((x - 10, hp[1] + 60 * VS), (x + 12, hp[1] + 58 * VS)), **kw)
    return hp

def shore_man(c, x, t, **kw):
    man(c, x, t, y=SHORE, s=1.5, **kw)

def jerrycan(c, x, y, ang=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-50, -60, 50, 60), 14, 14); fill(c, b, (40, 34, 20), a); stroke(c, b, YEL, 6, a, glow=0.8)
    stroke(c, line((-20, -60), (-20, -80), (20, -80), (20, -60)), YEL, 5, a)
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # someone is drowning in front of you, and you jump in
        k = smooth(seg(u, 0.35 * d, 0.85 * d))
        cam(c, 1.2, 480, 1150, t=t); beach(c, t)
        victim(c, VX, t)
        if k <= 0: shore_man(c, 200, t, facing=1, gaze=0.5, fear=0.5)
        else:
            x = lerp(200, 520, k); y = lerp(SHORE, WL + 80, k) - 260 * math.sin(math.pi * k)
            figure(c, (x, y - LEG * 1.5), 1.5, t, 1.0, facing=1, lean=lerp(10, 70, k),
                   hands=(point((x, y - LEG * 1.5), 1.5, 1, lerp(10, 70, k), 60, -230), point((x, y - LEG * 1.5), 1.5, 1, lerp(10, 70, k), 70, -220)))
        surface_water(c, t)
    elif i == 1:                                 # the moment you reach him, he grabs you with all his strength
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.7, 640, WL - 40, t=t, shake=4 * seg(u, 0.4 * d, 0.5 * d)); beach(c, t)
        rp = rescuer(c, 560, t, fear=k)
        nk = point(rp, VS, 1, 0, 0, -120)
        victim(c, lerp(VX, 640, k), t, hands=((nk[0] - 30, nk[1]), (nk[0] + 20, nk[1] + 10)) if k > 0.5 else None)
        surface_water(c, t)
    elif i == 2:                                 # and he takes you both under
        k = smooth(seg(u, 0.05 * d, 0.8 * d))
        cam(c, lerp(1.7, 1.5, k), 620, WL + 40, t=t); beach(c, t)
        rp = rescuer(c, 560, t, sink=1.6 * k, fear=1.0)
        nk = point(rp, VS, 1, 0, 0, -120)
        victim(c, 640, t, sink=1.4 * k, hands=((nk[0] - 30, nk[1]), (nk[0] + 20, nk[1] + 10)))
        surface_water(c, t)
        from neon_j01 import bubbles
        bubbles(c, 600, WL + 120, t, n=8, rise=140 * k + 20, spread=60, a=k)
    elif i == 3:                                 # a drowning person's brain is in panic
        cam(c, 2.3, VX, WL - 90, t=t); beach(c, t)
        hp = victim(c, VX, t, fear=1.0)
        hd = point(hp, VS, -1, 0, 0, -160)
        for j in range(3):
            ph = (u * 1.4 + j / 3) % 1.0
            stroke(c, circle(hd[0], hd[1], 60 + 120 * ph), RED, 5, (1 - ph) * 0.9, glow=0.8)
        surface_water(c, t)
    elif i == 4:                                 # he climbs on anything to keep his head above water... even you
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.6, 620, WL - 60, t=t); beach(c, t)
        rp = rescuer(c, 580, t, sink=0.8 * k, fear=1.0)
        sh = point(rp, VS, 1, 0, 0, -110)
        victim(c, 660, t, lift=k, hands=((sh[0] - 20, sh[1] - 4), (sh[0] + 30, sh[1])))
        arrow(c, 820, WL - 330, 820, WL - 200, YEL, 7, seg(u, 0.4 * d, 0.6 * d), head=20)
        surface_water(c, t)
    elif i == 5:                                 # his weight on top of you pushes you down
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        cam(c, 1.4, 620, WL + 40, t=t); beach(c, t)
        rp = rescuer(c, 580, t, sink=0.8 + 1.0 * k, fear=1.0)
        sh = point(rp, VS, 1, 0, 0, -110)
        victim(c, 660, t, lift=1.0 - 0.3 * k, hands=((sh[0] - 20, sh[1] - 4), (sh[0] + 30, sh[1])))
        for j in range(3):
            ph = (u * 1.1 + j / 3) % 1.0
            arrow(c, 480, WL - 40 + 120 * ph, 480, WL + 40 + 120 * ph, RED, 7, math.sin(ph * math.pi), head=20)
        surface_water(c, t)
    elif i == 6:                                 # one: shout and call for help first
        cam(c, 1.25, 420, 1150, t=t); beach(c, t)
        victim(c, VX, t)
        shore_man(c, 180, t, facing=1, gaze=0.3, hands=(at(180, 1, 60, -190, y=SHORE, s=1.5), at(180, 1, 66, -170, y=SHORE, s=1.5)))
        mo = at(180, 1, 60, -180, y=SHORE, s=1.5)
        for j in range(3):
            ph = (u * 1.3 + j / 3) % 1.0
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(mo[0] - 60 - 140 * ph, mo[1] - 60 - 140 * ph, mo[0] + 60 + 140 * ph, mo[1] + 60 + 140 * ph), -50, 100)
            stroke(c, arc, YEL, 6, 1 - ph, glow=0.8)
        for j, x0 in enumerate((-260, -420)):    # others come running
            x = lerp(x0, x0 + 300, smooth(seg(u, 0.3 * d, d)))
            shore_man(c, x, t + j, facing=1, walk=1.6, gaze=0.5)
        surface_water(c, t)
    elif i == 7:                                 # two: hold out a stick or a rope, staying steady on the shore
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.3, 460, 1150, t=t); beach(c, t)
        hp = (210, SHORE - 60)                   # crouched low, weight back
        figure(c, hp, 1.5, t, 1.0, facing=1, lean=15, feet=((150, SHORE), (250, SHORE)), knee=(-1, -1),
               hands=(point(hp, 1.5, 1, 15, 70, -110), point(hp, 1.5, 1, 15, 80, -100)))
        g = point(hp, 1.5, 1, 15, 75, -105)
        tip = (lerp(g[0] + 80, VX - 70, k), lerp(g[1] + 10, WL - 30, k))
        stroke(c, line(g, tip), ORANGE, 9, 1.0, glow=0.7)
        victim(c, VX, t, hands=((tip[0] + 4, tip[1]), (tip[0] + 30, tip[1] + 6)) if k > 0.95 else None, fear=1 - 0.6 * seg(u, 0.6 * d, d))
        surface_water(c, t)
        check(c, 460, 820, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: throw him anything that floats, an empty jerrycan or a ball
        k = seg(u, 0.1 * d, 0.55 * d)
        cam(c, 1.25, 460, 1140, t=t); beach(c, t)
        shore_man(c, 200, t, facing=1, gaze=0.4, hands=(None, at(200, 1, 70, -230 + 200 * smooth(k), y=SHORE, s=1.5)))
        if k > 0:
            x = lerp(260, VX - 60, k); y = lerp(SHORE - 300, WL, k) - 300 * math.sin(math.pi * k)
            jerrycan(c, x, y + 8 * math.sin(t * 3) * (k >= 1), ang=k * 360 if k < 1 else 8 * math.sin(t * 2))
        victim(c, VX, t, hands=((VX - 70, WL - 10), (VX - 40, WL - 6)) if k >= 1 else None, fear=1 - 0.6 * seg(u, 0.6 * d, d))
        surface_water(c, t)
    elif i == 9:                                 # and do not go in yourself unless you are trained in rescue
        cam(c, 1.2, 440, 1150, t=t); beach(c, t)
        victim(c, VX, t, fear=0.4)
        x = 200
        shore_man(c, x, t, facing=1, gaze=0.5)
        arc = skia.Path(); arc.moveTo(260, SHORE - 120); arc.quadTo(420, SHORE - 420, 560, WL)
        stroke(c, arc, RED, 6, seg(u, 0.1 * d, 0.3 * d), glow=0.8, dash=(18, 12))
        xmark(c, 420, SHORE - 330, 50, seg(u, 0.3 * d, 0.5 * d), 1.0, w=10)
        surface_water(c, t)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("حد بيغرق… ونطيت تنقذه", -1.0, px=96)
    elif i == 1: C("مسك فيك بكل قوته", 0.0, color=RED, px=104)
    elif i == 2: C("ونزّلكم انتو الاتنين تحت", 0.0, color=RED, px=92)
    elif i == 3: C("مخه في حالة رعب", 0.0, color=YEL, px=104)
    elif i == 4: C("بيطلع على أي حاجة… حتى لو انت", 0.0, color=RED, px=80)
    elif i == 5: C("ووزنه فوقك بيغطّسك", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("اصرخ واطلب مساعدة", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("مد له عصاية أو حبل", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("ارمي له حاجة بتعوم", 0.3, color=GREEN, px=100)
    elif i == 9: C("ما تنزلش إلا لو متدرب", 0.0, color=YEL, px=100)


def cfg():
    return cfg_default("water", sfx=[(when(0, 0.85), "whoosh", 0.07), (when(2, 0.3), "drop", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s46", cfg=cfg)
