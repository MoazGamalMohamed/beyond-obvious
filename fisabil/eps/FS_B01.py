# -*- coding: utf-8 -*-
"""FS-B01 — إيه اللي في نَفَسك؟ (Set B, everyday science). Script + storyboard."""
import math, random
import fs_cartoon as C
from fs_cartoon import (W, H, INK, WHITE, GOLD, GOLD_D, GOLD_L, CYAN, CYAN_D, NAVY, RED, PINK, GREEN_T, BLUE_T,
                        clamp, lerp, prog, ease, ease_out, ease_in, back, mix, ellipse, rrect, fill_ink)
from fs_shots import *

EP = dict(
    code="FS-B01", kind="ليه",
    title="النَّفَس اللي خدته دلوقتي مش بتاعك لوحدك 👀",
    hook="خُد نَفَس عميق",
    stamp=("الفراعنة", "slam"),
    music="Monkeys_Spinning_Monkeys.mp3",
    credit="Monkeys Spinning Monkeys — Kevin MacLeod (incompetech.com), CC BY 4.0",
    lines=[
        ("E", "خُد نَفَس عميق… على آخرك!",                            {"id": "hook",   "cap": "خُد نَفَس عميق"}),
        ("E", "ده أكسجين وبس… صح؟",                                   {"id": "guess",  "cap": "أكسجين وبس؟"}),
        ("P", "لأ! فيه كمان ذرّات من هوا الفراعنة من آلاف السنين.",     {"id": "slam",   "cap": "ذرّات من هوا الفراعنة!"}),
        ("E", "يعني الهوا ده عمره آلاف السنين؟! ده هوا مستعمل!",        {"id": "why",    "cap": "ده هوا مستعمل!"}),
        ("P", "النَّفَس الواحد فيه ذرّات أكتر من خيالك، لفّت الأرض كلها وجت عندك.", {"id": "spread", "cap": "ذرّات أكتر من خيالك"}),
        ("E", "خلاص! مش هاخد نَفَس عميق تاني في حياتي!",               {"id": "react",  "cap": "مش هاخد نَفَس تاني!"}),
    ],
)

HEADER = "إيه اللي في نَفَسك؟"
TAIL = 1.9
CAPTION = ("خُد نَفَس عميق… تعرف الهوا ده كان فين قبلك؟ 👀\n"
           "#فى_سبيل_العلم #علوم #الفراعنة #مصر #معلومة")
PIN = "مين هتبعتله الفيديو ده عشان يبطّل ياخد نَفَس؟ 😂"
SCREEN_TEXT = ["لأ!", "الفراعنة", "مستعمل", "خلاص!", "نَفَس واحد"]

def _air_in(ctx, x, y, t, a):
    rnd = random.Random(3)
    for k in range(16):
        ang = rnd.uniform(0, 2 * math.pi); ph = (t * 1.4 + k / 16) % 1
        r = lerp(620, 60, ease_in(ph))
        xx, yy = x + r * math.cos(ang), y + r * math.sin(ang) * 0.8
        ctx.move_to(xx, yy); ctx.line_to(xx - 60 * math.cos(ang), yy - 48 * math.sin(ang))
        ctx.set_source_rgba(1, 1, 1, a * (0.3 + 0.7 * ph)); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()


def B_hook(ctx, s):
    t, lt = s.t, s.lt
    tn = s.w(1)                                                     # "نَفَس": the giant inhale starts
    inf = 0.95 * ease(prog(lt, tn, s.span + 0.15))
    z = 1.0 + 0.06 * ease(lt / s.span) + kick(lt, 0.0, 0.06)
    ctx.save(); camera(ctx, t, z, 540, 1000)
    C.bg_burst(ctx, t, CYAN, GOLD, cy=900)
    _air_in(ctx, 540, 940 - 160 * inf, t, prog(lt, tn, tn + 0.3))
    char(ctx, "E", 540, GROUND + 60, s=1.7, t=t, mood="happy" if lt < tn else "inhale", talk=s.talk("E"),
         arms="point" if lt < tn else "up", inflate=inf, hop=1.1 * inf, look=(0, 0))
    ctx.restore()


def B_guess(ctx, s):
    t, lt = s.t, s.lt
    defl = 0.95 * (1 - ease_out(prog(lt, 0.0, 0.45)))               # deflates with a pfff
    ctx.save(); camera(ctx, t, 1.0 + kick(lt, s.w(1), 0.05), 540, 1000)
    bg_sky(ctx, t)
    wob = 0.25 * math.sin(lt * 40) * defl
    char(ctx, "E", 540 + 40 * math.sin(lt * 25) * defl, GROUND, s=1.6, t=t, mood="neutral" if lt > 0.45 else "inhale",
         talk=s.talk("E"), arms="shrug" if lt > s.w(3) else "rest", inflate=defl, hop=1.1 * defl, lean=wob)
    # O2 molecules pop in on "أكسجين" and float, waving
    for k in range(7):
        ang = -math.pi * 0.95 + k * (math.pi * 1.9 / 6)
        x0, y0 = 540 + 400 * math.cos(ang), 930 + 330 * math.sin(ang)
        kk = back(prog(lt, s.w(1) + 0.06 * k, s.w(1) + 0.06 * k + 0.3))
        if kk > 0:
            C.molecule(ctx, x0 + 20 * math.sin(t * 1.5 + k), y0 + 25 * math.sin(t * 2 + k), 46 * kk, t)
    ctx.restore()


def B_slam(ctx, s):
    t, lt = s.t, s.lt
    tp = s.w(6)                                                     # "الفراعنة": cut to the pharaoh
    if lt < tp - 0.16:
        ctx.save(); camera(ctx, t, 1.0 + kick(lt, 0.0, 0.07) + kick(lt, s.w(3), 0.05), 540, 1000)
        bg_sky(ctx, t)
        char(ctx, "E", 330, GROUND, s=1.35, t=t, mood="shock", look=(0.7, 0), squash=-0.08 * math.exp(-lt * 6))
        px = lerp(1350, 780, back(prog(lt, 0.0, 0.32)))
        char(ctx, "P", px, GROUND, s=1.42, t=t, mood="smug", talk=s.talk("P"), arms="point", flip=True, look=(-0.5, 0))
        rnd = random.Random(4)                                       # "ذرّات": golden atoms appear in the air
        for k in range(34):
            kk = prog(lt, s.w(3) + 0.02 * k, s.w(3) + 0.02 * k + 0.2)
            if kk > 0:
                C.atom_dot(ctx, rnd.uniform(80, 1000) + 14 * math.sin(t * 2 + k), rnd.uniform(500, 1150) + 14 * math.cos(t * 2.3 + k),
                           16 * back(kk))
        ctx.restore()
        C.impact_star(ctx, 760, 700, 170, lt, 0.0, col=GOLD, text="لأ!", dur=0.9, rot=0.1)
    else:
        d = lt - tp
        ctx.save(); camera(ctx, t, 1.0 + 0.05 * ease(d / 2.0) + kick(d, 0.0, 0.06), 540, 960)
        C.bg_ancient(ctx, t)
        ex = ease_out(prog(d, 0.05, 0.6))
        C.pharaoh(ctx, 540, 720, 230, t, mouth=0.7 * ex, exhale=ex)
        rnd = random.Random(7)                                       # the pharaoh's breath = a stream of golden atoms
        for k in range(46):
            ph = (d * 0.55 + rnd.random()) % 1.0
            if d * 0.55 < ph * 0.9:
                continue
            ang = rnd.uniform(-1.0, 1.0)
            r = 20 + 820 * ph
            x = 540 + r * math.sin(ang); y = 832 + r * 0.5 * math.cos(ang) + 120 * ph
            C.atom_dot(ctx, x, y, 9 + 13 * ph, a=1 - 0.5 * ph)
        char(ctx, "P", 930, 1400, s=0.8, t=t, mood="smug", talk=s.talk("P"), arms="point", flip=True, look=(-0.6, -0.5))
        ctx.restore()
        k = prog(d, 0.15, 0.45)                                     # gold stamp
        if k > 0:
            ctx.save(); ctx.translate(540, 1240); ctx.rotate(-0.1); ctx.scale(lerp(2.2, 1.0, ease_out(k)), lerp(2.2, 1.0, ease_out(k)))
            s1, w1, h1 = C.ar_surf("الفراعنة", 96, GOLD, 9, INK)
            rrect(ctx, -w1 / 2 - 40, -h1 / 2 - 20, w1 + 80, h1 + 40, 24)
            ctx.set_source_rgba(*INK, 0.85 * k); ctx.fill_preserve(); ctx.set_source_rgba(*GOLD, k); ctx.set_line_width(8); ctx.stroke()
            ctx.set_source_surface(s1, -w1 / 2, -h1 / 2); ctx.paint_with_alpha(k)
            ctx.restore()
        flash(ctx, 0.8 * (1 - prog(d, 0.0, 0.14)))
    wipe(ctx, prog(lt, tp - 0.32, tp))


def B_why(ctx, s):
    t, lt = s.t, s.lt
    tu = s.w(6)                                                     # "ده هوا مستعمل!": disgust
    g = prog(lt, tu - 0.1, tu + 0.4)
    ctx.save(); camera(ctx, t, 1.0 + 0.05 * ease(lt / s.span) + kick(lt, s.w(8), 0.07), 540, 1000)
    C.bg_burst(ctx, t, mix(CYAN, (0.45, 0.75, 0.3), g), GOLD, cy=900)
    char(ctx, "E", 540, GROUND + 40, s=1.65, t=t, mood="shock" if g < 0.5 else "disgust", talk=s.talk("E"),
         arms="nose" if g >= 0.5 else "shrug", tint=GREEN_T, tint_k=0.55 * g, look=(0, 0) if g < 0.5 else (-0.4, 0.2))
    if g > 0:
        stink_lines(ctx, 540, 900, t, g)
        for k in range(3):
            fly(ctx, 540 + (k - 1) * 120, 760 + 60 * k, t, k * 2.1)
    ctx.restore()
    k = prog(lt, s.w(8) - 0.12, s.w(8) + 0.25)                      # price tag on "مستعمل"
    if k > 0:
        ctx.save(); ctx.translate(540, 520 - 300 * (1 - ease_out(k)))
        ctx.move_to(0, -400); ctx.line_to(0, -40); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        C.price_tag(ctx, 0, 40, 1.15, "مستعمل", rot=0.25 * math.sin(lt * 5) * math.exp(-max(0, lt - s.w(8)) * 1.2) + 0.05)
        ctx.restore()


def B_spread(ctx, s):
    t, lt = s.t, s.lt
    tl_ = s.w(7)                                                    # "لفّت الأرض كلها"
    ta = s.w(10)                                                    # "وجت عندك"
    if lt < tl_ - 0.16:
        ctx.save(); camera(ctx, t, 1.0 + kick(lt, s.w(3), 0.05), 540, 960)
        C.bg_space(ctx, t)
        tb = s.w(3)
        rnd = random.Random(21)                                     # the breath bursts into a swarm of atoms...
        kk = ease_out(prog(lt, tb - 0.1, tb + 0.7))
        if kk > 0.03:                                               # (none stacked on the cloud text before the burst)
            for k in range(220):
                ang = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(0.1, 1) ** 0.6 * 520 * kk
                C.atom_dot(ctx, 540 + r * math.cos(ang) + 8 * math.sin(t * 3 + k), 900 + r * math.sin(ang) * 1.1, 6 + 4 * rnd.random())
        if 0.01 < lt < tb + 0.12:                                   # ...from "النَّفَس الواحد": ONE breath, a little puff on top
            kp = back(prog(lt, 0.0, 0.35)) * (1 + 0.35 * prog(lt, tb - 0.25, tb + 0.12))
            a = 1 - prog(lt, tb, tb + 0.12)
            ctx.save(); ctx.translate(540, 900); ctx.scale(kp, kp)
            cloud(ctx, 0, 0, 2.6, 0.95 * a)
            C.ar_draw(ctx, "نَفَس واحد", 0, 4, 64, INK, 0, INK, alpha=a)
            ctx.restore()
        n0 = int(22 * prog(lt, s.w(4), tl_ - 0.25))                  # "أكتر من خيالك": a 1 followed by ~22 zeros
        if lt > s.w(4) - 0.05:
            big_number(ctx, n0, 540, 520, 56)
        ctx.restore()
        char(ctx, "P", 930, 1400, s=0.8, t=t, mood="smug", talk=s.talk("P"), arms="point", flip=True, look=(-0.6, -0.5))
    else:
        d = lt - tl_
        ctx.save(); camera(ctx, t, 1.0 + 0.04 * ease(d / 3), 540, 960)
        C.bg_space(ctx, t)
        C.cartoon_earth(ctx, 540, 760, 230, t, mood="happy", spin=t * 1.2)
        rnd = random.Random(5)
        for k in range(70):                                         # atoms swirl round the whole planet
            r0 = rnd.uniform(270, 420); a0 = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(0.8, 1.6)
            ang = a0 + sp * d * 1.6
            x, y = 540 + r0 * math.cos(ang), 760 + r0 * 0.45 * math.sin(ang)
            if lt > ta:                                             # ...then pour down into Electron's nose
                u = ease_in(prog(lt, ta + 0.01 * k, ta + 0.01 * k + 0.8))
                x, y = lerp(x, 540, u), lerp(y, 1080, u)
            behind = math.sin(ang) < 0 and lt <= ta
            if not behind:
                C.atom_dot(ctx, x, y, 8)
        char(ctx, "E", 540, GROUND + 90, s=1.05, t=t, mood="shock", look=(0, -0.8), sweat=prog(lt, ta, ta + 0.4))
        ctx.restore()
        flash(ctx, 0.7 * (1 - prog(d + 0.16, 0.0, 0.16)))
    wipe(ctx, prog(lt, tl_ - 0.32, tl_), d=-1)


def B_react(ctx, s):
    t, lt = s.t, s.lt
    th = s.w(3)                                                     # holds her breath from "نَفَس"
    end = s.L["dur"]
    tg = end + 0.55                                                 # ...until she can't: GASP (loops into the hook)
    hold = prog(lt, th, th + 0.25) * (lt < tg)
    blue = prog(lt, th, tg)
    gasp = lt >= tg
    ctx.save(); camera(ctx, t, 1.0 + 0.07 * ease(lt / tg) + kick(lt, tg, 0.1), 540, 1000, shake=0.35 * blue * (not gasp))
    C.bg_burst(ctx, t, mix(CYAN, BLUE_T, blue), GOLD, cy=900)
    if gasp:
        d = lt - tg
        char(ctx, "E", 540, GROUND + 40, s=1.65, t=t, mood="inhale", talk=1.0, arms="up", inflate=0.6 * math.exp(-d * 3),
             hop=0.5 * math.exp(-d * 4))
    else:
        mood = "angry" if hold < 0.5 else "hold"
        char(ctx, "E", 540, GROUND + 40, s=1.65, t=t, mood=mood, talk=s.talk("E") if hold < 0.5 else 0.0,
             arms="hips", inflate=0.18 * hold, tint=BLUE_T, tint_k=0.6 * blue, sweat=blue,
             squash=0.03 * math.sin(lt * 30) * blue)
    char(ctx, "P", 930, GROUND + 40, s=0.95, t=t, mood="deadpan", look=(-0.7, 0), arms="hold", item=C.tea_glass, flip=True)
    ctx.restore()
    C.impact_star(ctx, 540, 640, 210, lt, 0.0, col=GOLD, text="خلاص!", dur=0.8)
    if gasp:
        C.confetti(ctx, lt, tg, 540, 820, n=46, dur=1.6)
        flash(ctx, 0.6 * (1 - prog(lt - tg, 0, 0.12)))



SHOTS = [B_hook, B_guess, B_slam, B_why, B_spread, B_react]
TRANS = [None, "flash", None, "wipe", "wipe", "flash"]


def SFX(tl):
    L = tl.lines
    def w(i, k): return L[i]["words"][k][1]
    def s(i): return L[i]["start"]
    return [(s(0), "pop", .35), (w(0, 1), ("inflate", s(1) - w(0, 1)), .45), (s(1), "slide_down", .45), (w(1, 3), "pop", .4),
            (s(2), "boing", .45), (w(2, 3), "sparkle", .4), (w(2, 6) - 0.2, "whoosh", .45), (w(2, 6), "ding", .45),
            (s(3) - 0.16, "whoosh", .35), (w(3, 6), "scratch", .35), (w(3, 8), "pop", .45), (w(4, 3), "sparkle", .45),
            (w(4, 7) - 0.2, "whoosh", .45), (w(4, 10), "sparkle", .4), (s(5), "boing", .4),
            (s(5) + L[5]["dur"] + 0.55, "gasp", .6), (s(5) + L[5]["dur"] + 0.55, "pop", .4)]
