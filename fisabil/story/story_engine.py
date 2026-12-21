# -*- coding: utf-8 -*-
"""«حصل فعلاً» — shared engine for the daily true-story shorts (line 4).

T001 (story.py) and T002 (story_t002.py) proved the look as bespoke files. For the full Dec 15 → Mar 31
slate (107 stories) the machinery is extracted here ONCE, and every episode becomes a small spec file
`st_tNNN.py` that only declares its beats, captions, palette, music and a few scene closures. All the
low-level drawing (skies, god-rays, haze, the lit-SILHOUETTE compositor + IK figure, captions, film grade,
the colour light-leak transitions) is reused from story.py — identical house look, no duplication.

A story file does:

    import story_engine as E
    SPEC = { ... }                 # beats / captions / line_beat / floor / music / payoff / tease
    @E.scene("desert")             # register the scenes SPEC names
    def _desert(c, t, u, p): ...
    E.run(SPEC)                    # CLI: frame T OUT | sheet OUT [a b] | render OUT [pkgdir pre]

Timeline is driven by the voice package when present (each spoken line gets its own beat window, honouring
FLOOR minimums); without a package it lays the beats out from FLOOR so the silent picture-and-music cut
still renders. Music is the real licensed bed, shaped by a beat-keyed envelope and sidechain-ducked under
the narration — all exactly as story.py. Free stack only (skia, Pillow, numpy, ffmpeg); renders locally.
"""
import math, os, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image

import story as S            # reuse EVERY primitive + the look (sky, rays, silo, rig poses, grade, captions…)
from story import (W, H, FPS, CX, CY, INK, INK2, PAPER, AMBER, GOLD, CYANW, LEAF,
                   col, clamp, seg, smooth, eout, ein, back, lerp, ar_num, lerp3)

SR = 44100
SKIES = {"DUSK": S.SKY_DUSK, "STORM": S.SKY_STORM, "FALL": S.SKY_FALL, "JUNG": S.SKY_JUNG,
         "RIVER": S.SKY_RIVER, "DAWN": S.SKY_DAWN, "VOID": S.SKY_VOID}

# audio gain per beat "mood" (music envelope breakpoints); the bed breathes with the story
AUDIO_GAIN = {"hook": 0.82, "calm": 0.64, "build": 0.82, "strike": 1.0, "fall": 0.95,
              "quiet": 0.46, "rise": 0.74, "peak": 0.96, "warm": 0.70, "end": 0.62}

SCENES = {}                  # name -> fn(c, t, u, params); story files fill this

# Global exposure lift: a gamma (<1) that brightens mid-tones while keeping blacks black, so the darker
# atmospheric scenes (dusk desert, night crowd, deep water) read clearly on a phone feed without washing
# out the brighter ones. Per-story override via SPEC["exposure"]. Applied to every frame + still so the
# previews match the delivered MP4.
EXPOSURE = 0.82
_LUT_CACHE = {}

# Hook hero: on the first beat, the main figure is rendered LARGE and close in the foreground (a recognisable
# subject in the first seconds, not a small central shape). The engine boosts the FIRST actor drawn on beat 0
# — no per-scene edits — and a story can opt out with SPEC["hero"]=False (e.g. a pure-landscape hook).
HERO_SCALE = 1.9        # multiply the hook figure's scale by this…
HERO_SMAX = 1.3         # …capped here (absolute)
HERO_SMIN = 1.05        # …and never smaller than this on the hook
HERO_FEET = 1500        # bring the hook figure's feet down to at least here (foreground presence)
_HERO_HOOK = False
_HERO_USED = False
def _expose(arr):
    g = SPEC.get("exposure", EXPOSURE) if SPEC else EXPOSURE
    if g == 1.0:
        return arr
    lut = _LUT_CACHE.get(g)
    if lut is None:
        lut = np.clip(255.0 * (np.arange(256) / 255.0) ** g, 0, 255).astype(np.uint8)
        _LUT_CACHE[g] = lut
    return lut[arr]


def scene(name):
    """Decorator to register a scene drawing function under `name`."""
    def deco(fn):
        SCENES[name] = fn
        return fn
    return deco


# ============================================================ reusable stage + actor helpers
def stage(c, sky_key, ground_y=None, ground_col=INK, edge=None, haze=None, t=0.0):
    """Sky + optional ground silhouette + optional bright ground edge + optional haze band — the base
    most scenes build on. Keeps every episode in the same atmospheric register."""
    S.sky(c, SKIES[sky_key])
    if haze:
        S.mist(c, t, haze[0], haze[1], haze[2])
    if ground_y is not None:
        S.soft_rect(c, 0, ground_y, W, H, ground_col, 0.98)
        S.soft_rect(c, 0, ground_y - 14, W, ground_y + 16, lerp3(ground_col, (60, 70, 90), 0.5), 0.5, blur=12)
        if edge:
            S.soft_rect(c, 0, ground_y - 4, W, ground_y + 4, edge, 0.5, blur=6)


# figure pose presets drawn in WHITE inside a silo() callback (recoloured to a lit silhouette)
def _stand(cc, hip, s, t, facing=1, arms_up=0.0, fear=0.0):
    hx, hy = hip
    br = 5 * math.sin(t * 1.4)
    if arms_up > 0:
        hands = ((hx - 70 * s, hy - (150 + 120 * arms_up) * s), (hx + 70 * s, hy - (150 + 120 * arms_up) * s))
    else:
        hands = ((hx - 54 * s, hy - 30 * s + br), (hx + 54 * s, hy - 26 * s - br))
    S.rig.figure(cc, hip, s=s, t=t, facing=facing, glow=False, lean=4,
                 hands=hands, feet=((hx - 40 * s, hy + 150 * s), (hx + 44 * s, hy + 150 * s)), fear=fear)


def _reach(cc, hip, s, t, facing=1):
    hx, hy = hip
    r = 0.5 + 0.5 * math.sin(t * 1.1)
    S.rig.figure(cc, hip, s=s, t=t, facing=facing, glow=False, lean=18,
                 hands=((hx + facing * (120 + 40 * r) * s, hy - 120 * s), (hx - facing * 20 * s, hy - 40 * s)),
                 feet=((hx - 40 * s, hy + 150 * s), (hx + 50 * s, hy + 150 * s)), fear=0.3)


def _kneel(cc, hip, s, t, facing=1, head=0.0):
    hx, hy = hip
    S.rig.figure(cc, (hx, hy + 40 * s), s=s * 0.9, t=t, facing=facing, glow=False, lean=34, head_tilt=lerp(28, 6, head),
                 hands=((hx - 40 * s, hy + 20 * s), (hx + 30 * s, hy + 30 * s)),
                 feet=((hx + 70 * s, hy + 120 * s), (hx + 96 * s, hy + 118 * s)), fear=0.2)


def actor(c, pose, hip, s=0.8, t=0.0, facing=1, rim=AMBER, rim_a=0.5, a=1.0, **kw):
    """Draw a lit silhouette figure in one of the shared poses. pose in
    {stand, walk, crawl, reach, fall, curl, kneel}."""
    global _HERO_USED
    if _HERO_HOOK and not _HERO_USED and a > 0.5:
        _HERO_USED = True
        s = min(max(s * HERO_SCALE, HERO_SMIN), HERO_SMAX)
        hip = (hip[0], max(hip[1], HERO_FEET))
    if pose == "walk":
        S.silo(c, lambda cc: S.pose_walk(cc, hip, s, t, facing=facing, cadence=kw.get("cadence", 4.2),
                                         reach=kw.get("reach", 0.0)), a=a, rim=rim, rim_a=rim_a)
    elif pose == "curl":
        S.silo(c, lambda cc: S.pose_curl(cc, hip, s, t), a=a, rim=rim, rim_a=rim_a)
    elif pose == "fall":
        S.silo(c, lambda cc: S.pose_fall(cc, hip, s, t, rot=kw.get("rot", 0.0)), a=a, rim=rim, rim_a=rim_a)
    elif pose == "reach":
        S.silo(c, lambda cc: _reach(cc, hip, s, t, facing), a=a, rim=rim, rim_a=rim_a)
    elif pose == "kneel":
        S.silo(c, lambda cc: _kneel(cc, hip, s, t, facing, kw.get("head", 0.0)), a=a, rim=rim, rim_a=rim_a)
    else:  # stand
        S.silo(c, lambda cc: _stand(cc, hip, s, t, facing, kw.get("arms_up", 0.0), kw.get("fear", 0.0)),
               a=a, rim=rim, rim_a=rim_a)


# ============================================================ shared payoff + endcard scenes
def count_grid(c, u, total, survived, label=None, name=None, lit_color=GOLD):
    """Generic 'N people → only `survived` lived' reveal: a grid of tiny figures, the doomed ones fade and
    drop, the survivor(s) stay lit; a counter ticks up to N then collapses to `survived`."""
    cols = 12
    rows = max(1, math.ceil(total / cols))
    gw, gh = 760, min(760, rows * 120)
    x0, y0 = CX - gw / 2, 540
    survivor = (total - survived) // 2                                 # centre the surviving band (so all-survived = all lit)
    msz = 1.0 if total <= 60 else max(0.55, 60.0 / total)              # shrink icons for big crowds
    for i in range(total):
        cx = x0 + (i % cols) * (gw / (cols - 1))
        cy = y0 + (i // cols) * (gh / max(1, rows - 1))
        appear = seg(u, 0.2 + (i % cols) * 0.02, 0.8 + (i % cols) * 0.02)
        is_surv = (i >= survivor) and (i < survivor + survived)
        if is_surv:
            lit = smooth(seg(u, 2.4, 3.4))
            S.glow(c, cx, cy - 10, (60 + 20 * lit) * msz, lit_color, 0.5 * lit * appear)
            S._mini(c, cx, cy, appear, color=lerp3(PAPER, lit_color, lit), rim=lit_color)
        else:
            fall = smooth(seg(u, 2.2 + i * 0.004, 3.1 + i * 0.004))
            S._mini(c, cx, cy + 24 * fall, appear * (1 - 0.86 * fall), color=(70, 74, 92), rim=(90, 96, 120))
    n = int(lerp(0, total, eout(seg(u, 0.2, 1.6)))) if u < 2.2 else survived
    S.N.text(c, ar_num(n), CX, 360, 150, lit_color if u > 2.4 else PAPER, seg(u, 0.1, 0.5), wt="Black")
    if name and u > 3.2 and rows <= 6:
        S.N.text(c, name, CX, 1380, 64, lit_color, smooth(seg(u, 3.2, 3.9)), wt="ExtraBold", maxw=W * 0.8)
    elif label:
        S.tag(c, label, u, 1.9)


@scene("count")
def _sc_count(c, t, u, p):
    stage(c, p.get("sky", "VOID"))
    S.glow(c, CX, CY + 120, 520, p.get("glow", (40, 46, 70)), 0.5)
    count_grid(c, u, p["total"], p.get("survived", 1), p.get("label"), p.get("name"), p.get("lit", GOLD))


@scene("bignum")
def _sc_bignum(c, t, u, p):
    """A huge count that is too large to place one icon each (e.g. 669 / 2500 / 2.4M saved): a big gold number
    over a symbolic crowd of lit figures. `num` = pre-formatted string, `label` = caption under the crowd."""
    stage(c, "VOID")
    S.glow(c, CX, CY + 60, 560, (46, 42, 60), 0.5)
    rise = smooth(seg(u, 1.3, 2.4))
    cols, rws = 16, 4
    for i in range(cols * rws):                                        # symbolic crowd of the saved
        gx = CX + ((i % cols) - (cols - 1) / 2) * 60
        gy = 980 + (i // cols) * 86
        ap = seg(u, 0.2 + (i % cols) * 0.02, 0.8 + (i % cols) * 0.02)
        S._mini(c, gx, gy, ap * 0.72, color=lerp3(PAPER, p.get("lit", GOLD), rise), rim=p.get("lit", GOLD))
    S.N.text(c, p["num"], CX, 500, 200, p.get("lit", GOLD), smooth(seg(u, 0.2, 0.8)), wt="Black")
    if p.get("label"):
        S.N.text(c, p["label"], CX, 1440, 54, PAPER, smooth(seg(u, 1.6, 2.3)), wt="ExtraBold", maxw=W * 0.84)


@scene("endcard")
def _sc_endcard(c, t, u, p):
    stage(c, "VOID")
    S.glow(c, CX, CY, 560, (46, 40, 60), 0.5)
    af = smooth(seg(u, 0.2, 0.7))
    if af > 0.01:
        c.drawRoundRect(skia.Rect.MakeLTRB(CX - 330, 300, CX + 330, 414), 56, 56,
                        skia.Paint(AntiAlias=True, Color=col((214, 70, 64), 0.94 * af)))
        S.N.text(c, "تابِعنا — كل يوم حكاية جديدة", CX, 358, 46, PAPER, af, wt="ExtraBold", maxw=600)
    S.N.text(c, "حصل فعلاً", CX, 700, 150, PAPER, smooth(seg(u, 0.9, 1.5)),
             0.84 + 0.16 * back(seg(u, 0.9, 1.6)), wt="Black")
    S.soft_rect(c, CX - 150, 790, CX + 150, 796, GOLD, smooth(seg(u, 1.2, 1.7)))
    S.N.text(c, "أغرب من الخيال", CX, 884, 74, GOLD, smooth(seg(u, 1.5, 2.1)), wt="ExtraBold")
    al = smooth(seg(u, 2.4, 2.9))
    if al > 0.01 and p.get("tease"):
        mot = p.get("motif", "spark")
        if mot == "bubble":
            S.blob(c, CX, 1300, 90, 90, (20, 40, 60), 0.9 * al); S.blob(c, CX - 18, 1278, 26, 26, CYANW, 0.5 * al, add=True)
        elif mot == "flash":
            S.glow(c, CX, 1300, 170, CYANW, 0.4 * al)
        else:
            S.glow(c, CX, 1300, 150, GOLD, 0.3 * al)
        S.N.text(c, p["tease"], CX, 1480, 46, GOLD, al, wt="Bold", maxw=W * 0.84)


# ============================================================ timeline (voice-driven, or FLOOR default)
SPEC = None; BEATS = []; BEAT_T = {}; BOUNDS = []; DUR = 0.0; VO = None


def _layout_default():
    """Lay the beats out back-to-back from FLOOR (silent picture cut)."""
    global BEATS, BEAT_T, BOUNDS, DUR
    BEATS = list(dict.fromkeys(SPEC["line_beat"]))
    t = 0.0; BEAT_T = {}
    for b in BEATS:
        BEAT_T[b] = t; t += SPEC["floor"][b]
    DUR = t
    BOUNDS = [BEAT_T[b] for b in BEATS[1:]]
    S.BOUNDS = BOUNDS


def load_vo(pkgdir, pre):
    """Place every spoken line in its own beat window (honouring FLOOR), build the narration wav, and set
    the timeline globals — generalised over whatever beat set this story uses."""
    global VO, DUR, BEATS, BEAT_T, BOUNDS
    HEAD, GAP, TAIL = 0.5, 0.30, 0.35
    lb = SPEC["line_beat"]; BEATS = list(dict.fromkeys(lb))
    segs = []; sr = SR
    for i in range(len(lb)):
        with wave.open(os.path.join(pkgdir, "%s_%02d.wav" % (pre, i))) as w:
            sr = w.getframerate(); nch = w.getnchannels()
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
        segs.append(a.reshape(-1, 2).mean(axis=1) if nch == 2 else a)
    lst = [0.0] * len(segs); ldur = [len(a) / sr for a in segs]
    BEAT_T = {}; cur = HEAD; bs = 0.0
    for b in BEATS:
        BEAT_T[b] = bs; cur = max(cur, bs)
        for j, i in enumerate([k for k in range(len(lb)) if lb[k] == b]):
            if j: cur += GAP
            lst[i] = cur; cur += ldur[i]
        bs = max(cur + TAIL, bs + SPEC["floor"][b]); cur = bs
    DUR = bs
    BOUNDS = [BEAT_T[b] for b in BEATS[1:]]; S.BOUNDS = BOUNDS
    buf = np.zeros(int(DUR * sr) + sr, dtype=np.float32)
    for i, a in enumerate(segs):
        s = int(lst[i] * sr); buf[s:s + len(a)] += a
    buf = np.clip(buf / (float(np.max(np.abs(buf))) or 1.0) * 0.97, -1, 1)
    narr = os.path.join(pkgdir, "_narration_built.wav")
    with wave.open(narr, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())
    VO = {"path": narr, "lst": lst, "ldur": ldur, "n": len(segs)}
    print("[engine] voice loaded: %d lines, DUR=%.2fs" % (len(segs), DUR))
    return VO


def _active_beat(t):
    b = BEATS[0]
    for x in BEATS:
        if t >= BEAT_T[x] - 1e-6:
            b = x
    return b


# ============================================================ captions (wrapped + large: no shrink-to-tiny)
def _wrap2(s, px, wt, maxw):
    """Wrap to at most two lines so each fits maxw at px, splitting at the word boundary that balances the
    two line widths. Keeps captions BIG instead of letting the shaper shrink a long line to one tiny run."""
    if S.N.text_img(s, px, PAPER, wt)[1] - px * 1.2 <= maxw:
        return [s]
    words = s.split(" ")
    if len(words) < 2:
        return [s]
    best = None
    for i in range(1, len(words)):
        a = " ".join(words[:i]); b = " ".join(words[i:])
        m = max(S.N.text_img(a, px, PAPER, wt)[1], S.N.text_img(b, px, PAPER, wt)[1])
        if best is None or m < best[0]:
            best = (m, [a, b])
    return best[1]


def bigcap(c, s, t, t0, t1, sub=None, y=600, px=96):
    """The hook caption — large, up to two lines, stating the impossible fact. When it anchors frame 0
    (t0<=0) it is fully up at t=0 so the feed thumbnail shows scene + hook; otherwise it pops in."""
    if t < t0 or t > t1 + 0.5:
        return
    hook0 = t0 <= 0.001
    inn = 1.0 if hook0 else seg(t, t0, t0 + 0.5)
    a = inn * (1 - seg(t, t1, t1 + 0.4))
    if a <= 0.003:
        return
    k = 1.0 if hook0 else back(seg(t, t0, t0 + 0.6)); sc = 0.82 + 0.18 * k
    lines = _wrap2(s, px, "Black", W * 0.9)
    step = px * 1.22; top = y - (len(lines) - 1) * step / 2
    S._band(c, y, a, int(120 + len(lines) * px * 0.62 + (70 if sub else 0)))
    for i, ln in enumerate(lines):
        S.N.text(c, ln, CX, top + i * step, px, PAPER, a, sc, wt="Black", maxw=W * 0.9)
    if sub:
        S.N.text(c, sub, CX, top + len(lines) * step + 4, 50, GOLD,
                 a * seg(t, t0 + 0.25, t0 + 0.7), wt="Bold", maxw=W * 0.82)


def caption(c, s, t, t0, t1, y=1500, px=74, color=PAPER):
    """A mid-film caption — up to two lines, readable on a phone, with a soft legibility band."""
    if t < t0 or t > t1 + 0.45:
        return
    a = seg(t, t0, t0 + 0.42) * (1 - seg(t, t1, t1 + 0.38))
    if a <= 0.003:
        return
    rise = (1 - eout(seg(t, t0, t0 + 0.55))) * 22
    lines = _wrap2(s, px, "Black", W * 0.9)
    step = px * 1.2; top = y - (len(lines) - 1) * step / 2 + rise
    S._band(c, y + rise, a, int(95 + len(lines) * px * 0.62))
    for i, ln in enumerate(lines):
        S.N.text(c, ln, CX, top + i * step, px, color, a, wt="Black", maxw=W * 0.9)


# ============================================================ captions
def _draw_caps(c, t):
    caps = SPEC["caps"]; lb = SPEC["line_beat"]
    if VO:
        lst = VO["lst"]; n = VO["n"]
        for i in range(n):
            if caps[i] is None:
                continue
            t0 = 0.0 if i == 0 else lst[i] - 0.1
            t1 = (lst[i + 1] - 0.15) if i + 1 < n else DUR
            if t < t0 - 0.05 or t > t1 + 0.5:
                continue
            if i == 0:
                bigcap(c, caps[0], t, 0.0, t1, sub=SPEC.get("sub"), y=600)
            elif lb[i] == SPEC.get("low_beat"):
                caption(c, caps[i], t, t0, t1, y=1510, px=80)
            else:
                caption(c, caps[i], t, t0, t1, px=74)
    else:
        # silent cut: one caption per beat window (first caption of each beat)
        for bi, b in enumerate(BEATS):
            t0 = BEAT_T[b]; t1 = (BOUNDS[bi] if bi < len(BOUNDS) else DUR)
            idx = lb.index(b)
            if caps[idx] is None:
                continue
            if bi == 0:
                bigcap(c, caps[0], t, 0.0, t1 - 0.2, sub=SPEC.get("sub"), y=600)
            else:
                caption(c, caps[idx], t, t0 + 0.3, t1 - 0.2,
                        y=1510 if b == SPEC.get("low_beat") else 1500,
                        px=80 if b == SPEC.get("low_beat") else 74)


# ============================================================ frame
def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(col(INK))
    b = _active_beat(t); u = t - BEAT_T[b]
    beat = SPEC["beats"][b]
    bi = BEATS.index(b)
    bend = (BOUNDS[bi] if bi < len(BOUNDS) else DUR)
    bdur = max(0.5, bend - BEAT_T[b])
    c.save()
    z = beat.get("z0", 1.05) + beat.get("zk", 0.08) * eout(seg(u, 0, bdur))
    cx, cy = beat.get("cam", (CX, 900))
    if SPEC.get("cam_clamp"):                     # never show past the frame edge (April specs opt in)
        cx = min(max(cx, CX / z), W - CX / z); cy = min(max(cy, CY / z), H - CY / z)
    sh = beat.get("shake", 0.0)
    if sh and "shake_at" in beat:
        sh *= max(0.0, 1 - abs(u - beat["shake_at"]) / 0.5)
    S.cam(c, z, cx, cy, shake=sh, t=t)
    global _HERO_HOOK, _HERO_USED
    _HERO_HOOK = (bi == 0 and SPEC.get("hero", True)); _HERO_USED = False
    SCENES[beat["scene"]](c, t, u, beat)
    c.restore()
    for fa in beat.get("flash", []):
        if abs(u - fa) < 0.08:
            S.flash(c, 1 - abs(u - fa) / 0.08, CYANW)
    # No fade-from-black at the open: frame 0 is the bright hook scene (it is the feed's first/thumbnail frame).
    S.grade(c, t, fade_in=0.0, fade_out=seg(t, DUR - 0.6, DUR))
    S.transition(c, t)
    _draw_caps(c, t)
    return _expose(surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])


# ============================================================ score + render (identical pipeline to story.py)
def score(out):
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), SPEC.get("bed", "../music/Darkest_Child.mp3"))
    tmp = out + ".raw.wav"; fo = max(0.0, DUR - 2.7)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "%.3f" % SPEC.get("bed_start", 0.0),
                    "-t", "%.3f" % DUR, "-i", src,
                    "-af", "afade=t=in:st=0:d=0.9,afade=t=out:st=%.2f:d=2.7" % fo,
                    "-ar", str(SR), "-ac", "1", tmp], check=True)
    with wave.open(tmp) as w:
        sr = w.getframerate(); data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    tt = np.arange(len(data)) / sr
    xs = [0.0]; ys = [AUDIO_GAIN.get(SPEC["beats"][BEATS[0]].get("audio", "calm"), 0.75)]
    for b in BEATS:
        xs.append(BEAT_T[b]); ys.append(AUDIO_GAIN.get(SPEC["beats"][b].get("audio", "calm"), 0.75))
    xs.append(DUR); ys.append(ys[-1] * 0.9)
    data = np.clip(data * np.interp(tt, xs, ys), -32768, 32767).astype(np.int16)
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(data.tobytes())
    os.remove(tmp)


def render(out, pkgdir=None, pre=None):
    if pkgdir and pkgdir != "-":
        load_vo(pkgdir, pre)
    music = out + ".music.wav"; score(music)
    n = int(DUR * FPS)
    head = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-"]
    tail = ["-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    if VO:
        fc = ("[0:v]" + S.VF + "[v];"
              "[2:a]apad,atrim=0:%.3f,volume=1.1,asplit=2[vo1][vo2];" % DUR +
              "[1:a][vo1]sidechaincompress=threshold=0.05:ratio=6:attack=25:release=350[duck];"
              "[duck][vo2]amix=inputs=2:normalize=0:dropout_transition=0,"
              "loudnorm=I=-16:TP=-1.5:LRA=11[a]")
        cmd = head + ["-i", music, "-i", VO["path"], "-filter_complex", fc, "-map", "[v]", "-map", "[a]"] + tail
    else:
        cmd = head + ["-i", music, "-vf", S.VF, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                      "-map", "0:v", "-map", "1:a"] + tail
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
        if i % 120 == 0: print("[engine] frame %d/%d" % (i, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(music); print("[engine] wrote", out)


def run(spec):
    """Entry point for a story file: set the spec, lay out the default timeline, run the CLI."""
    global SPEC
    SPEC = spec
    _layout_default()
    cmd = sys.argv[1]
    if cmd == "render":
        render(*sys.argv[2:5]) if len(sys.argv) > 4 else render(sys.argv[2])
        return
    if len(sys.argv) > 4 and cmd in ("frame", "sheet") and os.path.isdir(sys.argv[-2]):
        load_vo(sys.argv[-2], sys.argv[-1]); del sys.argv[-2:]
    if cmd == "frame":
        Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
    elif cmd == "sheet":
        a = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
        b = float(sys.argv[4]) if len(sys.argv) > 4 else DUR - 0.5
        ts = [lerp(a, b, i / 11) for i in range(12)]
        ims = [Image.fromarray(frame(x)).resize((360, 640)) for x in ts]
        sh = Image.new("RGB", (360 * 6, 640 * 2))
        for i, im in enumerate(ims): sh.paste(im, ((i % 6) * 360, (i // 6) * 640))
        sh.save(sys.argv[2]); print("sheet", [round(x, 1) for x in ts])
