"""Idiom Zoo — shared music-video engine (per-episode visuals live in a PACK module).

Every Idiom Zoo episode has the same shape, so the engine owns everything shared and each
idiom only supplies a small PACK:

  ACT   source block            what the pack paints
  gag     verse 1               Bruno takes the idiom literally (the joke)
  hook    chorus                the repeated idiom; both bounce to the beat
  explain verse 2               Kiki explains the real meaning / origin
  payoff  final verse (outro)   the warm payoff + a screenshot-able recap card

The engine drives timeline, forced-alignment captions (karaoke), beat camera, the brand
intro/tag, the recap card and the −14 LUFS encode. A PACK module provides:
  PALETTE : {act: {top,bot, ...numeric/tuple fields...}}   (interpolated across act cuts)
  paint_back(ctx, t, act, P)   : backdrop + episode props for this act (P = interp palette)
  stage_duo(ctx, t, act, beat) : draw Kiki + Bruno for this act

Run:  python3 iz_engine.py <audio> --aligned a.json --config ep.json --out <dir>
      (config has "pack":"iz_pack_rain"; the engine imports it.)
"""
import os, sys, json, math, argparse, subprocess, importlib, random
import multiprocessing as mp
import numpy as np
import soundfile as sf
from scipy.signal import butter, lfilter

_KIT_LOCAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_kit")   # Dec 14: canonical copy
RENDER_KIT = os.environ.get("IZ_RENDER_KIT") or (_KIT_LOCAL if os.path.isdir(_KIT_LOCAL)
                                                 else "/mnt/project-files/studio/concepts/render_kit")
sys.path.insert(0, RENDER_KIT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core, draw as D, idiomzoo as IZ
from core import W, H, SR, FPS, prog, ease, ease_out_back, ease_out, clamp, lerp
from draw import INK, WHITE

# shared character slots / floor
BRUNO_X, KIKI_X = 398, 690
GROUND_Y = 1300
TRANS = 0.6  # seconds to glide between acts

ACT_OF_VERSE = ["gag", "explain", "explain", "explain"]


# ======================= timeline =======================
def vocal_env(a):
    b, aa = butter(2, [250 / (SR / 2), 3500 / (SR / 2)], btype="band")
    v = lfilter(b, aa, a).astype(np.float32)
    hop = SR // FPS
    n = int(math.ceil(len(v) / hop))
    pad = np.pad(v, (0, n * hop - len(v)))
    rms = np.sqrt((pad.reshape(n, hop) ** 2).mean(1))
    rms = rms / (np.percentile(rms, 92) + 1e-9)
    return np.clip(rms, 0, 1.0) ** 0.7


def norm_txt(s):
    import re
    return re.sub(r"[^a-z ]", "", s.lower())


def build_lines(data, hook_phrase):
    hp = hook_phrase.lower()
    out = []
    for k, d in enumerate(data):
        sec = d.get("section")
        hook = (sec == "hook") if sec else (hp in norm_txt(d["text"]))
        out.append(dict(who=d["who"], text=d["text"], t0=float(d["t0"]), t1=float(d["t1"]),
                        words=d.get("words"), section=sec, hook=bool(hook), idx=k))
    # positional chorus flag (only needed for the no-section fallback)
    for k, ln in enumerate(out):
        if ln["section"] is None:
            ln["chorus"] = bool(ln["hook"] or (k > 0 and out[k - 1]["hook"]))
        else:
            ln["chorus"] = (ln["section"] == "hook")
    return out


def segment_acts(lines):
    """Group lines into act blocks -> ordered [(act, t0, t1)].
    Uses explicit per-line 'section' when present; else derives from chorus runs."""
    if lines and lines[0].get("section"):
        spans, cur = [], None
        for ln in lines:
            act = ln["section"]
            if cur and cur[0] == act:
                cur[1].append(ln)
            else:
                cur = [act, [ln]]
                spans.append(cur)
        return [(c[0], c[1][0]["t0"], c[1][-1]["t1"]) for c in spans]
    # fallback: derive from verse/chorus structure (IZ-001 legacy aligned.json)
    blocks, cur = [], None
    for ln in lines:
        kind = "chorus" if ln["chorus"] else "verse"
        if cur and cur[0] == kind:
            cur[1].append(ln)
        else:
            cur = [kind, [ln]]
            blocks.append(cur)
    last_chorus = max((i for i, b in enumerate(blocks) if b[0] == "chorus"), default=-1)
    spans, vc = [], 0
    for i, b in enumerate(blocks):
        idxs = b[1]
        t0, t1 = idxs[0]["t0"], idxs[-1]["t1"]
        if b[0] == "chorus":
            act = "hook"
        elif i > last_chorus:
            act = "payoff"
        else:
            act = ACT_OF_VERSE[min(vc, len(ACT_OF_VERSE) - 1)]
            vc += 1
        spans.append((act, t0, t1))
    return spans



# ======================= v2 look: camera shots, color, energy (Nov 28) =======================
# moaz: "the video needs to hook the user ... colors, change of frames". Shorts editing practice:
# a visual change every ~1-3 s, punch-ins on cuts, saturated color, motion on the beat. The camera
# below cuts between framings inside each act (faster on the hook), with a push-in per shot and a
# zoom "punch" on every cut; act changes get a color wipe + whoosh. HUD (captions, hook text,
# recap card) stays fixed on top, so text is never cropped.
import colorsys
FRAMES = {                      # (scale, centre x, centre y) of the visible window
    "wide": (1.00, W / 2, H / 2),
    "med":  (1.20, 544, 1040),
    "cu_b": (1.52, BRUNO_X, 960),
    "cu_k": (1.52, KIKI_X, 960),
    "mid_b": (1.30, BRUNO_X, 900),
    "mid_k": (1.30, KIKI_X, 900),
    # Dec 25: was (1.24, W / 2, 760), which put the caption bar across both faces in every explain opening
    "top":  (1.12, W / 2, 880),
    # Dec 7: explain shots stay near the centre so wide signs/diagrams are never cropped (VIRAL E2)
    "exp_k": (1.16, 590, 960),
    "exp_b": (1.16, 490, 960),
}
SEQ = {"gag": ["wide", "cu_b", "med", "cu_k", "wide", "cu_b", "med"],
       "hook": ["med", "cu_b", "cu_k", "wide"],
       "explain": ["top", "exp_k", "wide", "exp_b", "med"],
       "payoff": ["wide"]}
SHOT_LEN = {"gag": 2.1, "explain": 2.5, "payoff": 99.0}
WIPE = ((1.0, 0.86, 0.30), (0.98, 0.45, 0.62), (0.36, 0.86, 0.90), (0.62, 0.52, 0.98))
SAT = 1.28


def make_shots(spans, bpm):
    beat = 60.0 / bpm
    shots, nhook = [], 0
    for act, t0, t1 in spans:
        ln = 2 * beat if act == "hook" else SHOT_LEN.get(act, 2.2)
        seq = (getattr(_PACK, "SHOTS", None) or {}).get(act) or SEQ.get(act, ["wide"])   # Dec 22: a pack may pick its own shots
        k, t = 0, t0
        while t < t1 - 0.05:
            e = t + ln
            if t1 - e < 0.6:
                e = t1
            tilt = 0.0
            if act == "hook":
                tilt = (0.035 if nhook % 2 == 0 else -0.035) if seq[k % len(seq)] != "wide" else 0.0
                nhook += 1
            shots.append((t, e, act, seq[k % len(seq)], tilt))
            k += 1
            t = e
    return shots


def _sat(c, k=SAT):
    h, l, s_ = colorsys.rgb_to_hls(*c[:3])
    return colorsys.hls_to_rgb(h, l, min(1.0, s_ * k))


def camera(t):
    """(scale, cx, cy, rot) for time t from the shot list."""
    sh = None
    for x in _TL.shots:
        if x[0] - 1e-6 <= t:
            sh = x
        else:
            break
    if sh is None:
        return 1.0, W / 2, H / 2, 0.0
    t0, t1, act, name, tilt = sh
    sc, cx, cy = FRAMES[name]
    p = clamp((t - t0) / max(0.01, t1 - t0), 0, 1)
    sc *= 1.0 + 0.045 * p                                    # slow push-in within the shot
    sc *= 1.0 + 0.07 * (1.0 - ease(prog(t, t0, t0 + 0.22)))  # punch on the cut
    if tilt:
        sc = max(sc, 1.10)
    half_w, half_h = W / (2 * sc), H / (2 * sc)
    pad = 1.0 + 1.6 * abs(tilt)                              # keep rotated corners inside the canvas
    cx = clamp(cx, half_w * pad, W - half_w * pad) if half_w * pad < W / 2 else W / 2
    cy = clamp(cy, half_h * pad, H - half_h * pad) if half_h * pad < H / 2 else H / 2
    return sc, cx, cy, tilt * math.sin(min(1.0, p * 3) * math.pi / 2)


def hook_energy(ctx, t, P):
    """Behind the duo during the hook: slow rotating light rays (adds motion + color)."""
    if P["act"] != "hook":
        return
    a = 0.085 * P["blend"]
    cx, cy = W / 2, 1000
    ctx.save()
    for k in range(14):
        a0 = k * 2 * math.pi / 14 + t * 0.35
        ctx.move_to(cx, cy)
        ctx.line_to(cx + 2400 * math.cos(a0), cy + 2400 * math.sin(a0))
        ctx.line_to(cx + 2400 * math.cos(a0 + 0.16), cy + 2400 * math.sin(a0 + 0.16))
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.fill()
    ctx.restore()


def confetti(ctx, t, P):
    if P["act"] != "hook":
        return
    cols = ((1.0, 0.84, 0.30), (0.98, 0.45, 0.62), (0.36, 0.86, 0.90), (0.62, 0.52, 0.98), (0.50, 0.90, 0.50))
    for i in range(30):
        ph = (t * (0.32 + 0.05 * (i % 4)) + i * 0.137) % 1.0
        x = (i * 157 + 40 * math.sin(t * 1.7 + i)) % W
        y = -40 + (H * 0.72) * ph
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * 3 + i)
        ctx.rectangle(-9, -5, 18, 10)
        ctx.set_source_rgba(*cols[i % 5], 0.9 * P["blend"]); ctx.fill()
        ctx.restore()


def act_wipe(ctx, t):
    """A bright diagonal band sweeps across at every act change (paired with a whoosh)."""
    for i, (act, t0, t1) in enumerate(_TL.spans[1:]):
        p = prog(t, t0 - 0.16, t0 + 0.16)
        if 0.0 < p < 1.0:
            x = -700 + (W + 1400) * ease(p)
            ctx.save()
            ctx.move_to(x - 260, 0); ctx.line_to(x + 160, 0); ctx.line_to(x - 160, H); ctx.line_to(x - 580, H)
            ctx.close_path(); ctx.set_source_rgba(*WIPE[i % len(WIPE)], 0.92); ctx.fill()
            ctx.move_to(x + 200, 0); ctx.line_to(x + 260, 0); ctx.line_to(x - 60, H); ctx.line_to(x - 120, H)
            ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
            ctx.restore()


def sfx_track(n, sr):
    """Whoosh on act changes, soft pop on gag/explain cuts, a ding when the recap card lands."""
    rng = np.random.default_rng(7)
    out = np.zeros(n, dtype=np.float32)

    def add(sig, t):
        i = int(t * sr)
        if i < 0 or i >= n:
            return
        j = min(n, i + len(sig))
        out[i:j] += sig[: j - i]

    L = int(0.42 * sr)
    tt = np.arange(L) / sr
    noise = rng.standard_normal(L).astype(np.float32)
    b, a = butter(2, [700 / (sr / 2), 5200 / (sr / 2)], btype="band")
    whoosh = lfilter(b, a, noise).astype(np.float32)
    whoosh *= (np.sin(np.pi * tt / tt[-1]) ** 2).astype(np.float32)
    whoosh *= 0.22 / (np.abs(whoosh).max() + 1e-9)
    Lp = int(0.07 * sr)
    tp = np.arange(Lp) / sr
    pop = (np.sin(2 * np.pi * (900 - 6000 * tp) * tp) * np.exp(-tp * 55)).astype(np.float32) * 0.16
    Ld = int(0.7 * sr)
    td = np.arange(Ld) / sr
    ding = ((np.sin(2 * np.pi * 1320 * td) + 0.5 * np.sin(2 * np.pi * 1980 * td)) * np.exp(-td * 6)).astype(np.float32) * 0.10
    for act, t0, t1 in _TL.spans[1:]:
        add(whoosh, t0 - 0.21)
    starts = {s[1] for s in _TL.spans}
    for t0, t1, act, name, tilt in _TL.shots:
        if act in ("gag", "explain") and all(abs(t0 - s0) > 0.05 for s0 in starts):
            add(pop, t0)
    add(ding, _TL.payoff0 + 0.1)
    if endcard_on():                       # end card: pop on the follow chip, a two-note chime on the tease
        te = end_t()
        add(pop * 0.8, te); add(ding * 0.7, te + 0.55)
        hi = ((np.sin(2 * np.pi * 1760 * td) + 0.5 * np.sin(2 * np.pi * 2640 * td)) * np.exp(-td * 5)).astype(np.float32) * 0.07
        add(hi, te + 0.8)
    return out


class TLbox:
    def __init__(self, env, dur, lines, bpm, cfg):
        self.env, self.dur, self.lines, self.bpm, self.cfg = env, dur, lines, bpm, cfg
        self.spans = segment_acts(lines)
        self.hook_starts = [ln["t0"] for ln in lines if ln["hook"]]
        vs = next((i for i, v in enumerate(env) if v > 0.12), 0) / FPS
        self.vocal_start = vs
        self.payoff0 = next((s[1] for s in self.spans if s[0] == "payoff"), dur)
        self.shots = make_shots(self.spans, bpm)

    def act_start(self, act):
        return next((s[1] for s in self.spans if s[0] == act), None)


_TL = None
_CFG = None
_PACK = None


def act_at(t):
    cur = _TL.spans[0][0]
    for act, t0, t1 in _TL.spans:
        if t >= t0 - 0.05:
            cur = act
    return cur


def act_params(t):
    """Interpolated pack palette params at time t (smooth glide across act cuts)."""
    spans = _TL.spans
    cur_i = 0
    for i, (k, t0, t1) in enumerate(spans):
        if t >= t0 - 0.05:
            cur_i = i
    key, t0, _ = spans[cur_i]
    prev_key = spans[cur_i - 1][0] if cur_i > 0 else key
    k = ease(prog(t, t0 - 0.1, t0 - 0.1 + TRANS))
    A, B = _PACK.PALETTE[prev_key], _PACK.PALETTE[key]
    out = {}
    for name in B:
        a, b = A.get(name, B[name]), B[name]
        if isinstance(b, tuple):
            out[name] = tuple(lerp(a[i], b[i], k) for i in range(len(b)))
        elif isinstance(b, (int, float)):
            out[name] = lerp(a, b, k)
        else:
            out[name] = b
    for name in ("top", "bot", "floor"):
        if name in out and isinstance(out[name], tuple):
            out[name] = _sat(out[name])
    out["act"], out["blend"] = key, k
    return out


def active_line(t):
    for ln in _TL.lines:
        if ln["t0"] - 0.15 <= t < ln["t1"] + 0.3:
            return ln
    return None


def mouth(who, t):
    i = int(t * FPS)
    if i < 0 or i >= len(_TL.env):
        return 0.0
    ln = active_line(t)
    if ln and (ln["who"] == who or ln["who"] == "both") and ln["t0"] <= t < ln["t1"] + 0.1:
        return float(_TL.env[i])
    return 0.0


# ======================= shared props =======================
def clouds(ctx, t, dark):
    for i in range(6):
        cx = (i * 215 + 30 * math.sin(t * 0.25 + i)) % (W + 300) - 150
        cy = 150 + (i % 3) * 120
        s = 1.0 + 0.3 * (i % 2)
        col = (0.80 - 0.35 * dark, 0.82 - 0.33 * dark, 0.88 - 0.30 * dark)
        for dx, dy, r in ((-90, 10, 70), (0, -14, 92), (95, 8, 74), (20, 26, 64)):
            ctx.arc(cx + dx * s, cy + dy * s, r * s, 0, 2 * math.pi)
            ctx.set_source_rgba(*col, 0.92)
            ctx.fill()


def rain(ctx, t, inten, n=130):
    if inten <= 0.02:
        return
    m = int(n * inten)
    for i in range(m):
        sp = 900 + (i % 5) * 160
        x = (i * 83 + 17 * i) % W
        y = ((i * 211) + t * sp) % (H + 120) - 60
        ln = 26 + (i % 4) * 8
        ctx.move_to(x, y)
        ctx.line_to(x - 7, y + ln)
        ctx.set_source_rgba(0.80, 0.88, 0.98, 0.45 * inten)
        ctx.set_line_width(3)
        ctx.stroke()


def ground(ctx, col):
    import cairo
    y0 = GROUND_Y
    c1 = tuple(c * 0.7 for c in col)
    g = cairo.LinearGradient(0, y0, 0, H)
    g.add_color_stop_rgb(0, *col)
    g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(0, y0, W, H - y0)
    ctx.set_source(g)
    ctx.fill()
    ctx.move_to(0, y0)
    ctx.line_to(W, y0)
    ctx.set_source_rgba(1, 1, 1, 0.12)
    ctx.set_line_width(4)
    ctx.stroke()


def mini_pet(ctx, kind, a=1.0, s=1.3):
    """A small but unmistakable cat or dog (body + head + ears + tail + legs)."""
    ctx.save()
    ctx.scale(s, s)
    body = (0.62, 0.60, 0.66) if kind == "cat" else (0.82, 0.63, 0.42)
    ear = body if kind == "cat" else (0.55, 0.42, 0.30)
    ctx.set_line_cap(1)
    if kind == "cat":
        ctx.move_to(22, 8); ctx.curve_to(46, 4, 50, -26, 30, -36)
    else:
        ctx.move_to(22, 6); ctx.curve_to(42, 10, 48, -6, 40, -20)
    ctx.set_source_rgba(*body, 0.95 * a); ctx.set_line_width(7); ctx.stroke()
    for lx in (-14, -4, 6, 16):
        ctx.move_to(lx, 16); ctx.line_to(lx, 25)
        ctx.set_source_rgba(*body, 0.95 * a); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, -22, -6, 44, 26, 12)
    ctx.set_source_rgba(*body, 0.95 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 0.9 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, -16, 18, 0, 2 * math.pi)
    ctx.set_source_rgba(*body, 0.97 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 0.9 * a); ctx.set_line_width(3); ctx.stroke()
    for sgn in (-1, 1):
        if kind == "cat":
            ctx.move_to(sgn * 5, -30); ctx.line_to(sgn * 16, -46); ctx.line_to(sgn * 18, -27); ctx.close_path()
        else:
            ctx.move_to(sgn * 10, -26); ctx.curve_to(sgn * 30, -24, sgn * 28, -1, sgn * 15, 3); ctx.line_to(sgn * 6, -18); ctx.close_path()
        ctx.set_source_rgba(*ear, 0.95 * a); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.8 * a); ctx.set_line_width(2.5); ctx.stroke()
    for ex in (-7, 7):
        ctx.arc(ex, -18, 2.8, 0, 2 * math.pi); ctx.set_source_rgba(*INK, a); ctx.fill()
    ctx.move_to(-3, -12); ctx.line_to(3, -12); ctx.line_to(0, -8); ctx.close_path()
    ctx.set_source_rgba(0.2, 0.14, 0.16, a); ctx.fill()
    if kind == "cat":
        for sgn in (-1, 1):
            for wy in (-12, -9):
                ctx.move_to(sgn * 5, wy); ctx.line_to(sgn * 22, wy - 2)
                ctx.set_source_rgba(*INK, 0.5 * a); ctx.set_line_width(1.5); ctx.stroke()
    ctx.restore()


def signboard(ctx, cx, cy, lines, a=1.0, w=560, fg=INK, bg=(1.0, 0.95, 0.86)):
    """A wooden sign / speech card the pack can drop in (e.g. a chore, a secret)."""
    if a < 0.03:
        return
    h = 70 + 70 * len(lines)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(a, a)
    D.rrect(ctx, -w / 2, -h / 2, w, h, 26)
    D.fill_stroke(ctx, bg, lw=7)
    for i, (txt, sz, col) in enumerate(lines):
        yy = -h / 2 + 70 + i * 70                      # Dec 22: text block centred in the board (was 24 px high)
        D.text(ctx, txt, 0, yy, sz, legible(col, bg), WHITE, sw=0)
    ctx.restore()


def _lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def legible(col, bg, ratio=3.6):
    """Dec 22: darken a text colour (same hue) until its WCAG contrast on bg is at least `ratio`."""
    col = tuple(col[:3])
    for _ in range(40):
        if (_lum(bg) + 0.05) / (_lum(col) + 0.05) >= ratio:
            break
        col = tuple(v * 0.94 for v in col)
    return col


def bruno(ctx, t, mood, pose, look, scale=1.06, dx=0, dy=0):
    IZ.dog(ctx, BRUNO_X + dx, GROUND_Y + dy, scale, t, mouth("bruno", t), mood, look, pose)


def kiki(ctx, t, mood, pose, look, scale=1.02, dx=0, dy=0):
    IZ.parrot(ctx, KIKI_X + dx, GROUND_Y + dy, scale, t, mouth("kiki", t), mood, look, pose, flip=True)


# ======================= compositor =======================
LANE_LABEL = {"idiom": "IDIOM", "word_origin": "WORD ORIGIN", "world_proverb": "WORLD PROVERB",
              "animal_fact": "ANIMAL FACT", "body": "BODY FACT", "life_skill": "LIFE SKILL", "confusable": "WORD MIX-UP"}
LANE_JOINER = {"word_origin": "comes from", "animal_fact": "the truth", "body": "the truth",
               "life_skill": "the trick", "confusable": "the truth"}
COVER_MAX = 1.2   # s; the cold open is also the feed thumbnail (VIRAL_PLAYBOOK.md)


def cover_end():
    return min(max(_TL.vocal_start, 0.5), COVER_MAX)


def draw_cover_world(ctx, t):
    """Cold open / first frame: Bruno mid-gag (the gag act ~1 s in, mid-action). The teasing
    cover line (cfg["cover"], <= ~5 words, no emoji/arrows: Fredoka lacks those glyphs) is
    drawn by draw_hud, so it stays crisp."""
    g0 = _TL.act_start("gag")
    tg = (g0 if g0 is not None else 0.0) + 1.0 + t
    cu = getattr(_PACK, "COVER_U", None)       # Dec 21: a pack may open on a later gag moment (its climax)
    sp = next((x for x in _TL.spans if x[0] == "gag"), None)
    if cu is not None and sp is not None:
        tg = sp[1] + cu * (sp[2] - sp[1]) + t
    P = dict(_PACK.PALETTE["gag"])
    for name in ("top", "bot", "floor"):
        if isinstance(P.get(name), tuple):
            P[name] = _sat(P[name])
    P["act"], P["blend"] = "gag", 1.0
    beat = 60.0 / _TL.bpm
    _PACK.paint_back(ctx, tg, "gag", P)
    _PACK.stage_duo(ctx, tg, "gag", beat)


def draw_cover(ctx, t):
    draw_cover_world(ctx, t)
    draw_hud(ctx, t)


def draw_world(ctx, t):
    """The moving scene only (camera, backdrop, characters, confetti). Under the new-bar
    harness this layer is supersampled and motion-blurred; the HUD is drawn after."""
    if t < cover_end():
        draw_cover_world(ctx, t)
        return
    P = act_params(t)
    act = P["act"]
    beat = 60.0 / _TL.bpm
    bph = (t / beat) % 1.0
    pulse = max(0.0, math.cos(bph * 2 * math.pi))
    sx = sy = 0.0
    for hs in _TL.hook_starts:
        dx, dy = D.shake(t, hs, dur=0.5, amp=12)
        sx += dx; sy += dy
    csc, ccx, ccy, rot = camera(t)
    zoom = csc * (1.0 + 0.012 * pulse)
    ctx.save()
    ctx.translate(W / 2 + sx, H / 2 + sy)
    ctx.scale(zoom, zoom)
    ctx.rotate(rot)
    ctx.translate(-ccx, -ccy)
    _PACK.paint_back(ctx, t, act, P)
    hook_energy(ctx, t, P)
    _PACK.stage_duo(ctx, t, act, beat)
    confetti(ctx, t, P)
    ctx.restore()


def draw_hud(ctx, t, vignette=True):
    """Fixed overlay: vignette, act wipe, hook pops, recap card, brand tag (captions separate)."""
    import cairo
    if vignette:
        rg = cairo.RadialGradient(W / 2, H * 0.42, 240, W / 2, H * 0.42, H * 0.72)
        rg.add_color_stop_rgba(0, 0, 0, 0, 0.0)
        rg.add_color_stop_rgba(1, 0, 0, 0, 0.22)
        ctx.rectangle(0, 0, W, H)
        ctx.set_source(rg)
        ctx.fill()
    if t < cover_end():
        line = _CFG.get("cover") or _CFG["hook_text"]
        ctx.save(); ctx.translate(W / 2, 260); ctx.rotate(-0.03)
        D.label(ctx, line, 0, 0, 66, INK, IZ.BELLY)
        ctx.restore()
        IZ.iz_tag(ctx)
        return
    if "iz_pack_common" in sys.modules:          # explain sign in screen space: never cropped by the camera
        sys.modules["iz_pack_common"].draw_fixed(ctx, t)
    act_wipe(ctx, t)
    for hs in _TL.hook_starts:
        if ease_out_back(prog(t, hs, hs + 0.3)) >= 0.03:  # scale(0) guard (integration note #5)
            D.pop(ctx, _CFG["hook_text"], t, hs, hs + 1.4, y=250, fg=INK, bg=IZ.BELLY, size=58)
    lane = _CFG.get("lane", "idiom")   # Dec 6: sung lanes beyond idioms (HANDOFF "Sung lanes")
    label = _CFG.get("label") or LANE_LABEL.get(lane, "IDIOM")
    IZ.recap_card(ctx, t, _TL.payoff0 + 0.1, _CFG["idiom"], _CFG["meaning"], _CFG["example"],
                  label=label, joiner=LANE_JOINER.get(lane, "means"))
    follow_nudge(ctx, t)
    IZ.iz_tag(ctx)


NUDGE_DEFAULT = "Tomorrow: Bruno gets a NEW one wrong"


# ---- end card (Dec 8, moaz): every batch from February 2027 on, and anything rebuilt ----
# After the LAST sung word (so always after the payoff) the song's ~2.8 s instrumental tail
# carries a short end card: the open loop pops first (a TOMORROW card with the next episode's
# question), then the follow chip with the reason to follow ("Follow for the answer!"), both
# held on the last frame. (Dec 14: order swapped so the chip reads as the answer to the tease.)
# config: "next_tease" (no meaning in it), "follow" (chip text), "endcard": false = old nudge.
FOLLOW_IZ = "Follow: a new song every day"
ENDCARD_LEN = 1.9      # the video ends this long after the end card starts (the song has faded by then)
_BANK = None


def endcard_on():
    return _CFG.get("endcard", True) and _CFG.get("nudge", "x") != ""


def end_t():
    """End card start: 0.15 s after the last sung word, leaving at least 1.6 s."""
    last = max(ln["t1"] for ln in _TL.lines) if _TL.lines else _TL.dur - 2.0
    return min(last + 0.15, _TL.dur - 1.6)


def _plain(s):
    return " ".join("".join(c for c in s if ord(c) < 0x2190).split())


def next_tease():
    """config next_tease, else the next bank entry's title question (before the quoted phrase)."""
    global _BANK
    if _CFG.get("next_tease"):
        return _CFG["next_tease"]
    try:
        if _BANK is None:
            here = os.path.dirname(os.path.abspath(__file__))
            for p in (os.path.join(here, "idiom_bank.json"),
                      "/mnt/project-files/studio/idiomzoo/pipeline/idiom_bank.json"):
                if os.path.exists(p):
                    _BANK = json.load(open(p))["queue"]; break
        n = int(_CFG["id"].split("-")[1]) + 1
        nxt = next(x for x in _BANK if x.get("id") == f"IZ-{n:03d}")
        q = _plain(nxt["title"].split('"')[0])
        return q or f'"{nxt["idiom"]}"'
    except Exception:
        return NUDGE_DEFAULT


def _wrap(ctx, s, size, maxw):
    D.font(ctx, size); out = [""]
    for w in s.split():
        c = (out[-1] + " " + w).strip()
        if not out[-1] or D.text_w(ctx, c) <= maxw:
            out[-1] = c
        else:
            out.append(w)
    return out


def tease_card(ctx, t, t0, text, y=1560):
    """Open loop: a cream card with the tease under Kiki's teal TOMORROW tab."""
    k = ease_out_back(prog(t, t0, t0 + 0.4))
    if k < 0.03:  # scale(0) guard
        return
    size = 60; ls = _wrap(ctx, text, size, 820)
    if len(ls) > 2:
        size = 50; ls = _wrap(ctx, text, size, 880)
    D.font(ctx, size)
    w = max(560, max(D.text_w(ctx, x) for x in ls) + 110)
    lh = size * 1.2; h = len(ls) * lh + 76
    bob = 7 * math.sin((t - t0) * 5.0)
    ctx.save(); ctx.translate(W / 2, y + bob); ctx.scale(k, k); ctx.rotate(0.015)
    D.rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 40); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()
    D.rrect(ctx, -w / 2, -h / 2, w, h, 40); ctx.set_source_rgb(*IZ.CREAM); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for j, x in enumerate(ls):
        D.text(ctx, x, 0, -h / 2 + 46 + lh * (j + 0.5), size, INK)
    D.font(ctx, 40); lw = D.text_w(ctx, "TOMORROW") + 40
    ctx.save(); ctx.translate(-w / 2 + 40 + lw / 2, -h / 2 - 4); ctx.rotate(-0.05)
    D.label(ctx, "TOMORROW", 0, 0, 40, WHITE, IZ.TEAL)
    ctx.restore(); ctx.restore()


FOLLOW_ANSWER = "Follow for the answer!"


def follow_text(tease):
    """Dec 14 (moaz: "smartly add follow or subscribe"): the follow chip gives a reason. When
    tomorrow's tease is a question the chip promises its answer, so following closes the loop;
    otherwise it falls back to the daily-song promise. config "follow" overrides both."""
    if _CFG.get("follow"):
        return _CFG["follow"]
    return FOLLOW_ANSWER if tease.rstrip().rstrip("!").endswith("?") else FOLLOW_IZ


def end_card(ctx, t):
    """Open loop first, then the reason to follow: the TOMORROW question pops right after the
    last sung word, and 0.45 s later the follow chip answers why to follow (about 1.2-1.5 s on
    screen, held on the last frame)."""
    te = end_t()
    if t < te:
        return
    tz = next_tease()
    tease_card(ctx, t, te, tz)
    follow_nudge(ctx, t, follow_text(tz), te + 0.45, _TL.dur + 1.0)


def follow_nudge(ctx, t, txt=None, t0=None, t1=None):
    """Indirect follow cue (VIRAL CRITERIA #11): an on-brand 'come back tomorrow' chip with a
    winking + button over the last ~3 s. It clears 0.3 s before the end so the loop back to
    the cover stays clean. Text per episode via config "nudge"; "nudge": "" turns it off.
    With the end card on (default since Dec 8) end_card() calls it after the last sung word."""
    if txt is None:
        if endcard_on():
            return end_card(ctx, t)
        txt = _CFG.get("nudge", NUDGE_DEFAULT)
        t0, t1 = _TL.dur - 3.3, _TL.dur - 0.3
    if not txt or not (t0 <= t < t1):
        return
    a = ease_out_back(prog(t, t0, t0 + 0.35))
    if a < 0.03:  # scale(0) guard
        return
    o = 1 - prog(t, t1 - 0.25, t1)
    D.font(ctx, 46)
    tw = D.text_w(ctx, txt) + 36
    bx = -tw / 2 - 52                      # + button sits left of the chip
    ctx.save(); ctx.translate(W / 2 + 26, 222); ctx.scale(a, a); ctx.rotate(-0.02)
    D.label(ctx, txt, 0, 0, 46, INK, IZ.BELLY, alpha=o)
    bob = 1 + 0.10 * max(0.0, math.sin((t - t0) * 7.0))   # the wink: a little pulse
    ctx.save(); ctx.translate(bx, 0); ctx.scale(bob, bob)
    ctx.arc(0, 0, 34, 0, 2 * math.pi)
    ctx.set_source_rgba(0.95, 0.27, 0.33, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, o)
    ctx.rectangle(-17, -5, 34, 10); ctx.fill(); ctx.rectangle(-5, -17, 10, 34); ctx.fill()
    ctx.restore(); ctx.restore()


def draw(ctx, t):
    draw_world(ctx, t)
    draw_hud(ctx, t)


CAP_COL = {"kiki": (0.34, 0.90, 0.78), "bruno": (0.98, 0.80, 0.42), "both": (1.0, 0.95, 0.80)}


def draw_captions(ctx, t):
    if _TL is not None and _TL.lines and t >= end_t():
        return                                  # the end card owns the screen (a cut-off last chant keeps no caption)
    ln = active_line(t)
    if not ln:
        return
    toks = ln.get("words")
    if toks:
        toks = [(x[0], float(x[1]), float(x[2])) for x in toks]
    else:
        ws = ln["text"].split()
        d = (ln["t1"] - ln["t0"]) / max(1, len(ws))
        toks = [(x, ln["t0"] + i * d, ln["t0"] + (i + 1) * d) for i, x in enumerate(ws)]
    chunks = [toks[i:i + 4] for i in range(0, len(toks), 4)]
    chunk = chunks[-1]
    for ch in chunks:
        if t < ch[-1][2] or ch is chunks[-1]:
            chunk = ch
            break
    act = 0
    for i, (ww, a, b) in enumerate(chunk):
        if t >= a:
            act = i
    disp = [ww for ww, _, _ in chunk]
    size, y = 76, 1545
    D.font(ctx, size)
    widths = [D.text_w(ctx, ww) for ww in disp]
    space = size * 0.32 + 0.05 * max(widths)    # Dec 16: the active word grows x1.1; keep its gaps open ("abookworm")
    total = sum(widths) + space * (len(disp) - 1)
    if total > 960:
        size = int(size * 960 / total)
        D.font(ctx, size)
        widths = [D.text_w(ctx, ww) for ww in disp]
        space = size * 0.32 + 0.05 * max(widths)
        total = sum(widths) + space * (len(disp) - 1)
    ph = size * 1.7
    D.rrect(ctx, W / 2 - total / 2 - 40, y - ph * 0.6, total + 80, ph, ph / 2)
    ctx.set_source_rgba(0.05, 0.06, 0.12, 0.55)
    ctx.fill()
    hl = CAP_COL.get(ln["who"], (0.6, 0.95, 0.9))
    x = W / 2 - total / 2
    for i, (ww, wd) in enumerate(zip(disp, widths)):
        cx = x + wd / 2
        if i == act:
            ctx.save()
            ctx.translate(cx, y)
            ctx.scale(1.1, 1.1)
            D.text(ctx, ww, 0, 0, size, hl, INK, sw=size * 0.18)
            ctx.restore()
        else:
            D.text(ctx, ww, cx, y, size, WHITE, INK, sw=size * 0.18)
        x += wd + space


def frame_bytes(i):
    t = i / FPS
    surf, ctx = D.new_surface()
    draw(ctx, t)
    draw_captions(ctx, t)
    surf.flush()
    return bytes(surf.get_data())


# ---- New-bar finish (Dec 2026, shared with studio/samples_newbar/bo_duo_demo.py) --------
# 60 fps; the moving world is supersampled (x1.34) and motion-blurred (2 sub-frames over a
# 0.6 shutter); the HUD + karaoke captions are drawn ONCE at native resolution on top, so text
# stays crisp; then a light grade + bloom + grain + vignette. Encoded at CRF 18 by core.encode.
# Set cfg["newbar"] = False (or IZ_NEWBAR=0) to render the old 30 fps look.
NEWBAR = dict(fps=60, ss=1.34, mblur=2, shutter=0.6)
_VIG = {}


def _vig(h, w):
    k = (h, w)
    if k not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * 0.46) / (h * 0.64)) ** 2)
        _VIG[k] = (1.0 - 0.15 * np.clip((d - 0.62) / 0.7, 0, 1) ** 2)[..., None]
    return _VIG[k]


def _finish(a):
    """Grade + bloom + grain + vignette on a BGRA float array (cairo byte order)."""
    from PIL import Image, ImageFilter
    x = np.clip(a[..., :3] / 255.0, 0, 1)
    x = x + 0.09 * (x - 0.5); x[..., 2] *= 1.015; x[..., 0] *= 0.99
    luma = 0.0722 * x[..., 0] + 0.7152 * x[..., 1] + 0.2126 * x[..., 2]
    bright = np.clip((luma - 0.92) / 0.08, 0, 1)[..., None] * x
    bimg = Image.fromarray((np.clip(bright, 0, 1) * 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(8))
    x = 1 - (1 - x) * (1 - 0.18 * np.asarray(bimg).astype(np.float32) / 255.0)
    x = x + np.random.default_rng().normal(0, 0.007, x.shape).astype(np.float32)
    x = x * _vig(a.shape[0], a.shape[1])
    out = np.empty(a.shape[:2] + (4,), np.uint8)
    out[..., :3] = (np.clip(x, 0, 1) * 255).astype(np.uint8); out[..., 3] = 255
    return out


def _surf_np(surf, w, h):
    st = surf.get_stride()
    return np.ascontiguousarray(np.frombuffer(surf.get_data(), np.uint8).reshape(h, st // 4, 4)[:, :w, :])


def _world_np(t):
    import cairo
    ss = NEWBAR["ss"]
    Ws, Hs = int(round(W * ss)), int(round(H * ss))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Ws, Hs)
    ctx = cairo.Context(surf)
    ctx.scale(ss, ss)
    draw_world(ctx, t)
    surf.flush()
    return _surf_np(surf, Ws, Hs)


def frame_bytes_newbar(i):
    import cairo
    from PIL import Image
    fps, mb = NEWBAR["fps"], NEWBAR["mblur"]
    t0 = i / fps
    acc = None
    for j in range(mb):
        tt = t0 + (j / mb) * (NEWBAR["shutter"] / fps)
        arr = _world_np(tt).astype(np.float32)
        acc = arr if acc is None else acc + arr
    acc /= mb
    acc = np.asarray(Image.fromarray(acc.astype(np.uint8), "RGBA").resize((W, H), Image.LANCZOS))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)
    buf[:, :W, :3] = acc[..., :3]; buf[:, :W, 3] = 255
    surf.mark_dirty()
    ctx = cairo.Context(surf)
    draw_hud(ctx, t0, vignette=False)          # the finish adds its own vignette
    draw_captions(ctx, t0)
    surf.flush()
    return _finish(_surf_np(surf, W, H).astype(np.float32)).tobytes()


def use_newbar(cfg):
    env = os.environ.get("IZ_NEWBAR")
    if env is not None:
        return env.strip() not in ("0", "false", "no")
    return cfg.get("newbar", True)


def build(audio_path, aligned_path, cfg, out_dir):
    global _TL, _CFG, _PACK
    _CFG = cfg
    _PACK = importlib.import_module(cfg["pack"])
    tmp = "/tmp/_iz_mux.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", audio_path,
                    "-ar", str(SR), "-ac", "1", tmp], check=True)
    a, sr = sf.read(tmp, dtype="float32")
    if a.ndim > 1:
        a = a.mean(1)
    dur = len(a) / SR
    env = vocal_env(a)
    lines = build_lines(json.load(open(aligned_path)), cfg["hook_phrase"])
    _TL = TLbox(env, dur, lines, cfg.get("bpm", 112), cfg)
    if endcard_on():                       # cut the silent end of the song's tail: no dead air under the card
        dur = _TL.dur = min(dur, end_t() + ENDCARD_LEN)
    os.makedirs(out_dir, exist_ok=True)
    n = int(dur * FPS)
    # v2: lay the SFX (whoosh / pop / ding) under the song, soft-limit, then encode (-14 LUFS there)
    song, ssr = sf.read(audio_path, dtype="float32", always_2d=True)
    fx = sfx_track(len(song), ssr)
    mix = song + fx[:, None]
    over = np.abs(mix) > 0.9
    mix[over] = np.sign(mix[over]) * (0.9 + 0.1 * np.tanh((np.abs(mix[over]) - 0.9) / 0.1))
    mixed = os.path.join(out_dir, "mix_sfx.wav")
    sf.write(mixed, mix, ssr)
    out = os.path.join(out_dir, "song_video.mp4")
    if use_newbar(cfg):
        fps = NEWBAR["fps"]; n = int(dur * fps)
        with mp.get_context("fork").Pool(4) as pool:
            frames = pool.imap(frame_bytes_newbar, range(n), chunksize=2)
            core.encode(frames, mixed, out, fps=fps)
    else:
        with mp.get_context("fork").Pool(4) as pool:
            frames = pool.imap(frame_bytes, range(n), chunksize=4)
            core.encode(frames, mixed, out)
    print(f"OK {dur:.1f}s ({n} frames) acts={[s[0] for s in _TL.spans]} -> {out}")
    return os.path.join(out_dir, "song_video.mp4")


def setup_only(audio_path, aligned_path, cfg):
    """Build the timeline + pack without rendering (for frame QC)."""
    global _TL, _CFG, _PACK
    _CFG = cfg
    _PACK = importlib.import_module(cfg["pack"])
    tmp = "/tmp/_iz_probe.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", audio_path,
                    "-ar", str(SR), "-ac", "1", tmp], check=True)
    a, sr = sf.read(tmp, dtype="float32")
    if a.ndim > 1:
        a = a.mean(1)
    dur = len(a) / SR
    env = vocal_env(a)
    lines = build_lines(json.load(open(aligned_path)), cfg["hook_phrase"])
    _TL = TLbox(env, dur, lines, cfg.get("bpm", 112), cfg)
    if endcard_on():                       # cut the silent end of the song's tail: no dead air under the card
        dur = _TL.dur = min(dur, end_t() + ENDCARD_LEN)
    return dur


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--aligned", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    build(a.audio, a.aligned, cfg, a.out)
