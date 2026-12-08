# -*- coding: utf-8 -*-
"""FS-A01 — لو الشمس انطفت فجأة؟ (Set A, what-if). Script + storyboard (one shot per line, beats keyed to words)."""
import math, random
import fs_cartoon as C
from fs_cartoon import (W, H, INK, WHITE, GOLD, GOLD_D, GOLD_L, CYAN, CYAN_D, NAVY, RED, PINK, GREEN_T, BLUE_T,
                        clamp, lerp, prog, ease, ease_out, ease_in, back, mix, ellipse, rrect, fill_ink)
from fs_shots import *

EP = dict(
    code="FS-A01", kind="لو",
    title="لو الشمس انطفت فجأة دلوقتي؟ ☀️",
    hook="لو الشمس انطفت فجأة؟",
    stamp=("٨:٢٠", "reveal"),
    music="Sneaky_Snitch.mp3",
    credit="Sneaky Snitch — Kevin MacLeod (incompetech.com), CC BY 4.0",
    lines=[
        ("E", "لو الشمس انطفت فجأة دلوقتي… هنحس على طول؟",             {"id": "hook",   "cap": "لو الشمس انطفت فجأة؟"}),
        ("E", "يا نهار أبيض! يلا نجري بسرعة!",                              {"id": "guess",  "cap": "يلا نجري بسرعة!"}),
        ("P", "تجري على فين؟ مش هنحس بحاجة غير بعد تمن دقايق.",        {"id": "reveal", "cap": "مش هنحس بحاجة غير بعد ٨ دقايق"}),
        ("P", "عشان نور الشمس لسه في السكة لينا.",                      {"id": "why",    "cap": "نورها لسه في السكة"}),
        ("P", "وبعدها فجأة… ضلمة! والأرض تسيب مدارها وتطير بعيد في خط مستقيم.", {"id": "slam", "cap": "ضلمة! والأرض تطير بعيد"}),
        ("E", "يعني آخر غروب في التاريخ… وفاتني أصوّره؟!",             {"id": "react",  "cap": "فاتني أصوّر آخر غروب!"}),
    ],
)

HEADER = "لو الشمس انطفت فجأة؟"          # persistent cover/hook line (visible from frame 0)
TAIL = 1.3
CAPTION = ("لو الشمس انطفت فجأة دلوقتي… هتعرف إمتى؟ 🌞 الإجابة هتفاجئك!\n"
           "#فى_سبيل_العلم #علوم #الشمس #مصر #معلومة")
PIN = "تفتكر هتعمل إيه في التمن دقايق دول؟ 👀"
SCREEN_TEXT = ["يا نهار أبيض!", "ضلمة!", "فاتني!", "آخر غروب", "٨:٢٠", "؟"]

def A_hook(ctx, s):
    t, lt = s.t, s.lt
    z = 1.0 + 0.09 * ease(lt / s.span) + kick(lt, s.w(2), 0.05)
    ctx.save(); camera(ctx, t, z, 540, 1000)
    C.bg_desert(ctx, t, sun=lambda c: C.cartoon_sun(c, 815, 560, 150, t, 1.0))
    off = s.since(2)
    mood = "happy" if off < 0 else "shock"
    look = (0.0, 0.0) if s.since(5) > 0 else (-0.6, -0.6) if off > 0 else (0.5, -0.3)
    char(ctx, "E", 620, GROUND, s=1.5, t=t, mood=mood, talk=s.talk("E"), look=look, shades=1.0 if off < 0 else 0.0,
         arms=((-0.3, 0.8), (1.05, -0.95)), item=lambda c, x, y, R, tt: C.phone(c, x, y, R, tt),
         hop=0.12 * abs(math.sin(t * 5)) if off < 0 else 0.0)
    ctx.restore()
    # thought bubble: the sun switched off (she imagines it) -- synced to "الشمس" / "انطفت"
    kb = ease_out(prog(lt, s.w(1) - 0.05, s.w(1) + 0.3)) * (1 - prog(lt, s.w(5), s.w(5) + 0.25))
    on = 1.0 - prog(lt, s.w(2), s.w(2) + 0.08)

    def inside(c):
        C.cartoon_sun(c, -70, 0, 70, t, lit=on, mood="happy")
        C.light_switch(c, 105, 0, 0.62, on)
    C.thought_bubble(ctx, 300, 640, 430, 300, kb, inside)


def A_guess(ctx, s):
    t, lt = s.t, s.lt
    t2 = s.w(2)
    if lt < t2:                                                     # close-up scream
        z = 1.0 + kick(lt, 0.0, 0.10, 5)
        ctx.save(); camera(ctx, t, z, 540, 1000, shake=0.8 * (1 - prog(lt, 0.0, 0.7)) + 0.2)
        C.bg_burst(ctx, t, RED, GOLD, cy=900)
        char(ctx, "E", 540, 1420, s=2.0, t=t, mood="panic", talk=max(0.6, s.talk("E")), arms="up", sweat=1.0,
             squash=0.06 * math.sin(lt * 30) * (1 - prog(lt, 0, 0.5)))
        ctx.restore()
        C.impact_star(ctx, 540, 560, 230, lt, 0.0, col=GOLD, text="يا نهار أبيض!", dur=t2 + 0.05)
    else:                                                           # runs for her life (in circles)
        d = lt - t2
        ph = d * 2.6
        x = 540 + 300 * math.sin(ph); facing = 1 if math.cos(ph) > 0 else -1
        ctx.save(); camera(ctx, t, 1.0, 540, 960, shake=0.15)
        C.bg_desert(ctx, t, cam_x=0, sun=lambda c: C.cartoon_sun(c, 815, 560, 150, t, 1.0))
        for k in range(4):
            tt0 = t2 + k * 0.22
            C.dust(ctx, 540 + 300 * math.sin((tt0 - t2) * 2.6), GROUND, lt, tt0, n=6, s=1.0)
        C.motion_streaks(ctx, x - facing * 200, GROUND - 230, -facing, t, n=5, L=200, a=0.8)
        char(ctx, "E", x, GROUND, s=1.45, t=t, mood="panic", talk=s.talk("E"), run=d * 24, facing=facing,
             flip=facing < 0, sweat=1.0, lean=0.12)
        ctx.restore()
        flash(ctx, 0.7 * (1 - prog(d, 0, 0.12)))


def A_reveal(ctx, s):
    t, lt = s.t, s.lt
    stop = s.w(4)                                                   # "هنحس": she freezes
    z = 1.0 + 0.05 * ease(lt / s.span) + kick(lt, 0.0, 0.05) + kick(lt, s.w(8), 0.06)
    ctx.save(); camera(ctx, t, z, 540, 1050)
    C.bg_desert(ctx, t, sun=lambda c: C.cartoon_sun(c, 815, 560, 150, t, 1.0))
    running = lt < stop
    ex = 330
    if running:
        C.motion_streaks(ctx, ex + 190, GROUND - 230, 1, t, n=5, L=180, a=0.7)
    sq = 0.12 * math.exp(-max(0, lt - stop) * 8) if not running else 0.0
    char(ctx, "E", ex, GROUND, s=1.35, t=t, mood="panic" if running else "shock", talk=0.5 if running else 0.0,
         run=lt * 26 if running else None, flip=True, sweat=1.0 if running else 0.4, lean=0.1 if running else 0.0,
         squash=-sq, look=(-0.7, -0.3) if not running else (0, 0))
    # Proton: deadpan, tea in one hand, the other hand holding her back by the collar
    char(ctx, "P", 770, GROUND, s=1.42, t=t, mood="deadpan", talk=s.talk("P"), look=(-0.6, 0.1),
         arms=((-1.25, -0.35), (0.55, 0.15)), item=C.tea_glass)
    ctx.restore()
    k = prog(lt, s.w(8) - 0.05, s.w(8) + 0.3)                       # "تمن دقايق" -> stopwatch 8:20
    if k > 0:
        ctx.save(); ctx.translate(540, 640); ctx.scale(back(k), back(k)); ctx.rotate(0.06 * math.sin(t * 6))
        C.stopwatch(ctx, 0, 0, 150, t, "٨:٢٠", spin=t * 4)
        ctx.restore()
    C.impact_star(ctx, 300, 760, 120, lt, 0.0, col=WHITE, text="؟", dur=0.9)


def _road(ctx, sx, sy, ex, ey, t):
    ctx.save(); ctx.move_to(sx, sy); ctx.curve_to(sx + 260, sy + 340, ex - 260, ey - 260, ex, ey)
    ctx.set_dash([26, 22], -t * 80); ctx.set_source_rgba(1, 0.9, 0.5, 0.6); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def _bez(p0, p1, p2, p3, u):
    a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u * u; d = u ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1])


SUN_A = (190, 720); EARTH_A = (870, 1150)


def _space_scene(ctx, t, lit=1.0, photons=1.0, earth_mood="happy"):
    C.bg_space(ctx, t, dark=1 - lit)
    C.cartoon_sun(ctx, SUN_A[0], SUN_A[1], 190, t, lit=lit, mood="happy")
    if photons > 0:
        p = [(SUN_A[0] + 150, SUN_A[1] + 110), (SUN_A[0] + 330, SUN_A[1] + 470), (EARTH_A[0] - 420, EARTH_A[1] - 40),
             (EARTH_A[0] - 130, EARTH_A[1] - 30)]
        ctx.save(); ctx.move_to(*p[0]); ctx.curve_to(*p[1], *p[2], *p[3])
        ctx.set_dash([26, 22], -t * 80); ctx.set_source_rgba(1, 0.9, 0.5, 0.6); ctx.set_line_width(8); ctx.stroke(); ctx.restore()
        for k in range(6):
            u = ((t * 0.07 + k / 6) % 1.0)
            x, y = _bez(*p, u)
            C.photon_runner(ctx, x, y - 30, 34, t, t * 18 + k)
    C.cartoon_earth(ctx, EARTH_A[0], EARTH_A[1], 120, t, mood=earth_mood, spin=t * 0.4)


def A_why(ctx, s):
    t, lt = s.t, s.lt
    cx = lerp(420, 640, ease(lt / s.span))
    ctx.save(); camera(ctx, t, 1.05 + kick(lt, s.w(5), 0.05), cx, 960)
    _space_scene(ctx, t)
    ctx.restore()
    k = ease_out(prog(lt, s.w(5) - 0.1, s.w(5) + 0.25))              # "في السكة": the light is ON ITS WAY
    if k > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(back(k), back(k)); ctx.rotate(-0.06)
        C.stopwatch(ctx, 0, 0, 105, t, "٨:٢٠", spin=t * 4)
        ctx.restore()
    char(ctx, "P", 150, 1400, s=0.8, t=t, mood="smug", talk=s.talk("P"), arms="point", look=(0.6, -0.4))


def A_slam(ctx, s):
    t, lt = s.t, s.lt
    tb = s.w(2)                                                     # "ضلمة!"
    tf = s.w(6)                                                     # "وتطير": orbit snaps, Earth flies off straight
    dark = prog(lt, tb, tb + 0.06)
    z = 1.0 + kick(lt, s.w(1), 0.05) + kick(lt, tb, 0.08)
    ctx.save(); camera(ctx, t, z, 540, 960, shake=0.9 * math.exp(-max(0, lt - tb) * 3) * (lt >= tb))
    if dark < 1:
        _space_scene(ctx, t, lit=1.0, photons=1.0)
        flash(ctx, dark * 0.9, (0, 0, 0))
    else:
        C.bg_space(ctx, t, dark=0.85)
        C.cartoon_sun(ctx, SUN_A[0], SUN_A[1], 190, t, lit=0.0, mood="sleep", rays=False)
        # the orbit (dashed ring round the dead Sun) and the Earth riding it, then flung along the tangent
        cx, cy = SUN_A; orb_r = math.hypot(EARTH_A[0] - cx, EARTH_A[1] - cy)   # Earth stays where it was at the blackout
        a0 = math.atan2(EARTH_A[1] - cy, EARTH_A[0] - cx)
        ring_a = 0.55 * (1 - prog(lt, tf, tf + 0.3))
        if ring_a > 0:
            ctx.save(); ctx.set_dash([18, 18]); ctx.arc(cx, cy, orb_r, 0, 2 * math.pi)
            ctx.set_source_rgba(*CYAN, ring_a); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
        w_orb = 0.10
        if lt < tf:
            ang = a0 + w_orb * (lt - tb)
            ex, ey = cx + orb_r * math.cos(ang), cy + orb_r * math.sin(ang)
            vx, vy = 0, 0
        else:
            ang = a0 + w_orb * (tf - tb)
            px, py = cx + orb_r * math.cos(ang), cy + orb_r * math.sin(ang)
            tx, ty = -math.sin(ang), math.cos(ang)                  # tangent (direction of motion)
            if ty > 0:
                tx, ty = -tx, -ty
            d = lt - tf; dist = 260 * d + 520 * d * d
            ex, ey = px + tx * dist, py + ty * dist
            vx, vy = tx, ty
            ctx.save(); ctx.set_dash([30, 20]); ctx.move_to(px - tx * 300, py - ty * 300); ctx.line_to(px + tx * 2400, py + ty * 2400)
            ctx.set_source_rgba(*GOLD, 0.55 * prog(lt, tf, tf + 0.2)); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
            C.motion_streaks(ctx, ex - tx * 150, ey - ty * 150, -1 if tx > 0 else 1, t, n=6, L=220, a=0.9)
        C.cartoon_earth(ctx, ex, ey, 120, t, mood="shock", spin=t * 0.4)
        ellipse(ctx, ex, ey, 121, 121); ctx.set_source_rgba(0, 0, 0.05, 0.35); ctx.fill()
    ctx.restore()
    if dark >= 1:
        for x, who, sd in ((300, "E", 0.0), (590, "P", 1.3)):                    # just their eyes in the dark
            char(ctx, who, x, 1560, s=1.25, t=t, mood="shock" if who == "E" else "deadpan", eyes_only=True,
                 blink_seed=sd, look=(0.5, -0.6) if lt > tf else (0, 0))
    C.impact_star(ctx, 540, 760, 250, lt, tb, col=WHITE, text="ضلمة!", dur=1.0)


def A_react(ctx, s):
    t, lt = s.t, s.lt
    tc = s.w(5)                                                     # "وفاتني": the tears
    crying = lt >= tc
    C.bg_space(ctx, t, dark=0.9); flash(ctx, 0.55, (0, 0, 0.02))
    z = 1.0 + 0.06 * ease(lt / s.span) + kick(lt, tc, 0.07)
    ctx.save(); camera(ctx, t, z, 540, 1050, shake=0.12 if crying else 0.0)
    glow(ctx, 560, 1060, 520, (0.75, 0.9, 1.0), 0.35)                         # her phone light
    sob = 0.05 * math.sin(lt * 22) if crying else 0.0
    char(ctx, "E", 540, GROUND, s=1.6, t=t, mood="cry" if crying else "shock", talk=s.talk("E"), tears=1.0 if crying else 0.0,
         arms=((-0.4, 0.75), (0.75, -0.3)), item=lambda c, x, y, R, tt: C.phone(c, x, y, R, tt, flash=0.0), squash=sob,
         look=(0.4, -0.5) if not crying else (0, 0))
    char(ctx, "P", 930, GROUND - 40, s=1.25, t=t, mood="deadpan", eyes_only=True, look=(-0.8, 0.0), blink_seed=0.7)
    ctx.restore()
    k = prog(lt, s.w(1) - 0.05, s.w(1) + 0.3)                       # "آخر غروب": her (black) last-sunset photo
    if k > 0:
        ctx.save(); ctx.translate(560, 590); ctx.rotate(-0.08); ctx.scale(back(k), back(k))
        rrect(ctx, -190, -170, 380, 360, 14); fill_ink(ctx, WHITE, lw=8)
        ctx.rectangle(-160, -140, 320, 260); ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.fill()
        C.ar_draw(ctx, "آخر غروب", 0, 150, 40, INK)
        ctx.restore()
    C.impact_star(ctx, 840, 780, 150, lt, s.w(6), col=GOLD, text="فاتني!", dur=1.6, rot=0.1)



SHOTS = [A_hook, A_guess, A_reveal, A_why, A_slam, A_react]
TRANS = [None, None, "wipe", "wipe", None, "flash"]     # transition INTO each line


def SFX(tl):
    L = tl.lines
    def w(i, k): return L[i]["words"][k][1]
    def s(i): return L[i]["start"]
    return [(s(0) + 0.0, "pop", .35), (w(0, 2), "click", .6), (s(1), "boing", .45), (w(1, 2), "whoosh", .35),
            (w(1, 2) + 0.05, ("patter", s(2) - w(1, 2) + 0.3), .35), (s(2), "scratch", .45), (w(2, 4), "thud", .35),
            (w(2, 8), "ding", .45), (s(3) - 0.16, "whoosh", .4), (w(3, 5), "pop", .35), (w(4, 2), "thud", .7),
            (w(4, 6), "whoosh", .5), (s(5), "slide_down", .3), (w(5, 5), "wahwah", .55), (w(5, 6), "boing", .35)]
