"""Idiom Zoo 6-7 s value short (TEST for moaz's extra lane, Dec 8 2026).

Takes the chorus of an episode whose second hook line SINGS the meaning ("It's a piece of cake,
a piece of cake, / Easy as a breeze, no sweat to make!") and renders just that window with the
current engine at the new bar. The window ends where the chorus repeats, so the loop back to
frame 0 is seamless in the music and in the words.

Frame 0: the phrase + "WHAT DOES IT MEAN?" (curiosity). When the meaning line is sung, a
"= <meaning>" card lands and stays to the end. From February 2027 (moaz, Dec 8) a follow chip
("New idiom every day", or IZ_NUDGE="Next: ..." to tease the next ultra) pops in over the last
~1.5 s of the loop, after the meaning has landed, and clears before frame 0. IZ_NUDGE="" turns it
off (the Dec/Jan sets aired without it). First comment = a question/tease in the manifest.

    python3 iz_micro.py IZ002 out_micro/IZ-M01.mp4
    IZ_NUDGE="Next: why is Bruno spinning?" python3 iz_micro.py IZ002 out_micro/IZ-M01.mp4
"""
import os, sys, json, math
import numpy as np
import soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iz_engine as E
from iz_engine import D, IZ, INK, WHITE, prog, ease, ease_out_back

ep_dir, out_mp4 = sys.argv[1], sys.argv[2]
cfg = json.load(open(os.path.join(ep_dir, "config.json")))
aligned = json.load(open(os.path.join(ep_dir, "aligned.json")))
hooks = [l for l in aligned if l["section"] == "hook"]
WINDOW = os.environ.get("IZ_WINDOW", "hook")
if WINDOW == "explain":
    # Kid-rap episodes (Feb-Mar 2027, April 2027 ultras): the chorus only shouts the phrase, so the micro is
    # Kiki's two-bar explain verse ("Nope, it means ..."). It starts on her first word and ends where the
    # payoff starts, a whole number of bars, so the loop back to frame 0 is seamless.
    ex = [l for l in aligned if l["section"] == "explain"]
    nxt = aligned[aligned.index(ex[-1]) + 1]
    TA = ex[0]["t0"] - 0.12
    TB = nxt["t0"] - 0.04
    _w = [w for l in ex for w in l["words"]]
    _k = [i for i, w in enumerate(_w) if w[0].lower().startswith("mean")]
    # the card lands on the first word of the meaning ("it means YOU'RE clumsy..."), else on the line that sings it
    TM = _w[_k[0] + 1][1] if _k and _k[0] + 1 < len(_w) else ex[1]["t0"]
    if os.environ.get("IZ_TB"):                 # loop end measured on the vocal stem (seconds after Kiki's first
        TB = ex[0]["t0"] + float(os.environ["IZ_TB"])   # word): the aligned payoff start can be early or late
    hooks = ex                                  # captions start at the window
else:
    TA = hooks[0]["t0"] - 0.12                  # just before "It's a piece of cake"
    TM = hooks[1]["t0"]                         # the line that sings the meaning
    TB = hooks[2]["t0"] - 0.04                  # the chorus repeats here -> seamless loop
MEANING = cfg["meaning"]
PHRASE = cfg["idiom"].upper()


PHRASE_SIZE = 70
MAX_PILL_W = 1080 - 110                         # pill incl. padding must clear both edges (rotated -0.03)


def phrase_lines(ctx):
    """One pill if it fits, else the most balanced two-line split; returns (lines, extra y)."""
    one = f'"{PHRASE}"'
    D.font(ctx, PHRASE_SIZE)
    if D.text_w(ctx, one) + 36 <= MAX_PILL_W:
        return [one], 0
    words = PHRASE.split()
    best = None
    for k in range(1, len(words)):
        a, b = '"' + " ".join(words[:k]), " ".join(words[k:]) + '"'
        wmax = max(D.text_w(ctx, a), D.text_w(ctx, b))
        if best is None or wmax < best[0]:
            best = (wmax, [a, b])
    assert best[0] + 36 <= MAX_PILL_W, f"phrase too long even on two lines: {PHRASE}"
    return best[1], 44


MEANING_SIZE = 56


def meaning_lines(ctx):
    """The "= meaning" card: one pill if it fits, else two balanced pills (March 2027 fix: long
    meanings such as "be upset about something you can't change" ran off both edges)."""
    one = "= " + MEANING.lower()
    D.font(ctx, MEANING_SIZE)
    if D.text_w(ctx, one) + 36 <= MAX_PILL_W:
        return [one]
    words = one.split()
    best = None
    for k in range(2, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        wmax = max(D.text_w(ctx, a), D.text_w(ctx, b))
        if best is None or wmax < best[0]:
            best = (wmax, [a, b])
    assert best[0] + 36 <= MAX_PILL_W, f"meaning too long even on two lines: {MEANING}"
    return best[1]


def micro_hud(ctx, t, vignette=True):
    tt = t - TA
    _izc = sys.modules.get("iz_pack_common")
    if _izc is not None and hasattr(_izc, "draw_fixed"):
        if WINDOW == "explain":                 # the episode's explain sign sits where the phrase + meaning
            getattr(_izc, "_FIXED", {}).pop("sign", None)   # cards go; the "= meaning" card replaces it
        else:
            _izc.draw_fixed(ctx, t)
    # top: the phrase, fully on screen at frame 0 (no pop-in), with the question under it.
    # A phrase too wide for one pill (e.g. "BITE OFF MORE THAN YOU CAN CHEW") wraps onto two
    # balanced lines and pushes the question / meaning down (Feb 2027 fix: it was cut at both edges).
    lines, dy = phrase_lines(ctx)
    for i, s in enumerate(lines):
        ctx.save(); ctx.translate(W / 2, 230 - (len(lines) - 1) * 44 + i * 88); ctx.rotate(-0.03)
        D.label(ctx, s, 0, 0, PHRASE_SIZE, INK, IZ.BELLY)
        ctx.restore()
    kq = 1 - ease(prog(t, TM - 0.1, TM + 0.2))
    if kq > 0.03:
        D.label(ctx, "WHAT DOES IT MEAN?", W / 2, 345 + dy, 46, WHITE, INK, alpha=kq)
    km = ease_out_back(prog(t, TM + 0.05, TM + 0.4))
    if km > 0.03:
        mlines = meaning_lines(ctx)
        for i, s in enumerate(mlines):
            ctx.save(); ctx.translate(W / 2, 352 + dy + i * 70); ctx.scale(km, km); ctx.rotate(0.02)
            D.label(ctx, s, 0, 0, MEANING_SIZE, INK, (1.0, 0.86, 0.25))
            ctx.restore()
    follow_chip(ctx, t)
    IZ.iz_tag(ctx)


NUDGE = os.environ.get("IZ_NUDGE", "New idiom every day")


def follow_chip(ctx, t):
    """White pill + Kiki-teal dot + pulsing red follow button, above the sung captions (y 1545)."""
    if not NUDGE:
        return
    t0 = max(TB - 1.5, TM + 0.45); t1 = TB - 0.08
    if not (t0 <= t < t1):
        return
    a = ease_out_back(prog(t, t0, t0 + 0.35))
    if a < 0.03:
        return
    o = 1 - prog(t, t1 - 0.2, t1)
    size = 48; D.font(ctx, size); tw = D.text_w(ctx, NUDGE)
    w, h = tw + 64 + 124, 96
    ctx.save(); ctx.translate(W / 2, 1405); ctx.scale(a * 1.2, a * 1.2); ctx.rotate(-0.02)
    D.rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, h / 2); ctx.set_source_rgba(0, 0, 0, 0.3 * o); ctx.fill()
    D.rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*WHITE, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(7); ctx.stroke()
    bx = -w / 2 + 52
    ctx.arc(bx, 0, 30, 0, 6.2832); ctx.set_source_rgba(0.14, 0.72, 0.66, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(5); ctx.stroke()
    D.text(ctx, NUDGE, bx + 44 + tw / 2, 2, size, INK, alpha=o)
    px = w / 2 - 52; pr = 32 * (1 + 0.1 * np.sin((t - t0) * 9))
    ctx.arc(px, 0, pr, 0, 6.2832); ctx.set_source_rgba(0.93, 0.16, 0.22, o); ctx.fill()
    ctx.set_source_rgba(*WHITE, o); ctx.set_line_width(7)
    ctx.move_to(px - 13, 0); ctx.line_to(px + 13, 0); ctx.move_to(px, -13); ctx.line_to(px, 13); ctx.stroke()
    ctx.restore()


W, H = E.W, E.H
dur = E.setup_only(os.path.join(ep_dir, "master.wav"), os.path.join(ep_dir, "aligned.json"), cfg)
if WINDOW == "explain":                         # start on the explain act's first frame: no flash of the gag scene
    _a0 = E._TL.act_start("explain")
    if _a0 is not None and TA < _a0:
        TA = math.ceil(_a0 * E.NEWBAR["fps"]) / E.NEWBAR["fps"]
    # the loop end (TB) is measured on the vocal stem and can fall after the aligned payoff start: keep the
    # explain act (palette, props, camera, SFX) running to the end of the window, so the last frames never flash
    # the payoff scene and no act-change whoosh or ding lands inside the loop
    _sp = [tuple(x) for x in E._TL.spans]
    for _i, (_a, _t0, _t1) in enumerate(_sp):
        if _a == "explain" and _i + 1 < len(_sp) and _sp[_i + 1][1] < TB + 0.5:
            _na, _n0, _n1 = _sp[_i + 1]
            _sp[_i] = (_a, _t0, TB + 0.5)
            _sp[_i + 1] = (_na, TB + 0.5, max(_n1, TB + 0.6))
    E._TL.spans = _sp
    E._TL.payoff0 = max(E._TL.payoff0, TB + 0.5)
    # first explain shot: the wide frame, not "top" (top pushes Bruno + Kiki down under the caption bar);
    # the cut to exp_k on Kiki's second line stays
    E.FRAMES["top"] = E.FRAMES["wide"]
    _sh = []
    for _s in E.make_shots(E._TL.spans, E._TL.bpm):   # no stub shot (a cut) in the last 0.6 s of the loop
        if _sh and _s[2] == _sh[-1][2] == "explain" and TB - 0.6 < _s[0] < TB + 0.5:
            _sh[-1] = (_sh[-1][0], _s[1]) + tuple(_sh[-1][2:])
        else:
            _sh.append(tuple(_s))
    E._TL.shots = _sh
    # the engine holds a line 0.3 s past its end, so at frame 0 the gag line (Bruno) was still "active": his
    # caption showed and his mouth moved to Kiki's voice. In the window only Kiki's two explain lines exist,
    # and a new line takes over as soon as it starts.
    def _active(t, _ex=ex):
        cand = [ln for ln in _ex if ln["t0"] - 0.15 <= t < ln["t1"] + 0.3]
        if cand:
            return cand[-1]
        return _ex[0] if t < _ex[0]["t0"] else None
    E.active_line = _active
    if _a0 is not None:
        # frame 0 = the settled explain scene, the same picture the loop ends on: no palette glide from the
        # gag act, no prop pop-in, no cut punch (each is a jump on every loop and a weak first frame)
        _ap, _cam = E.act_params, E.camera
        E.act_params = lambda t: _ap(max(t, _a0 - 0.1 + E.TRANS + 0.02))
        E.camera = lambda t: _cam(max(t, _a0 + 0.25))
        _izc0 = sys.modules.get("iz_pack_common")
        if _izc0 is not None and hasattr(_izc0, "pop"):
            _pop = _izc0.pop
            _izc0.pop = lambda t, act="explain": 1.0 if act == "explain" else _pop(t, act)
E.draw_hud = micro_hud
_caps = E.draw_captions
def micro_captions(ctx, t):                     # no leftover caption from the verse before the window
    if WINDOW == "explain":                     # and none for the payoff line after it: the last sung line holds
        _caps(ctx, min(max(t, hooks[0]["t0"] + 0.02), hooks[-1]["t1"] - 0.01))   # frame 0: Kiki's first line
    elif t >= hooks[0]["t0"] - 0.03:
        _caps(ctx, t)
E.draw_captions = micro_captions
# audio: song + the engine's own SFX layer, cut to the window with tiny fades
song, ssr = sf.read(os.path.join(ep_dir, "master.wav"), dtype="float32", always_2d=True)
CLEAN = os.environ.get("IZ_CLEAN", "1") != "0"     # Feb 2027 on (moaz, Dec 9): tonal SFX + audio gate
if CLEAN:
    sys.path.insert(0, os.environ.get("MICRO_TESTS", "/mnt/project-files/studio/micro_tests"))
    import micro_clean_audio as MCA


def clean_sfx_track(n, sr):
    """E.sfx_track with the same cues, but the band-passed white-noise whoosh on each act
    change is replaced by a tonal swoosh (the pop and ding were already tonal)."""
    out = np.zeros(n, dtype=np.float32)

    def add(sig, t):
        i = int(t * sr)
        if 0 <= i < n:
            j = min(n, i + len(sig)); out[i:j] += sig[: j - i]
    whoosh = MCA.whoosh(sr, 0.42, 1.0)
    whoosh *= 0.16 / (np.abs(whoosh).max() + 1e-9)
    Lp = int(0.07 * sr); tp = np.arange(Lp) / sr
    pop = (np.sin(2 * np.pi * (900 - 6000 * tp) * tp) * np.exp(-tp * 55)).astype(np.float32) * 0.16
    Ld = int(0.7 * sr); td = np.arange(Ld) / sr
    ding = ((np.sin(2 * np.pi * 1320 * td) + 0.5 * np.sin(2 * np.pi * 1980 * td)) * np.exp(-td * 6)).astype(np.float32) * 0.10
    TL = E._TL
    for act, t0, t1 in TL.spans[1:]:
        add(whoosh, t0 - 0.21)
    starts = {sp[1] for sp in TL.spans}
    for t0, t1, act, name, tilt in TL.shots:
        if act in ("gag", "explain") and all(abs(t0 - s0) > 0.05 for s0 in starts):
            add(pop, t0)
    add(ding, TL.payoff0 + 0.1)
    return out


if CLEAN:
    fx = clean_sfx_track(len(song), ssr)
    MCA.assert_tonal(fx, ssr, what="IZ SFX layer")
else:
    fx = E.sfx_track(len(song), ssr)
mix = song + fx[:, None]
over = np.abs(mix) > 0.9
mix[over] = np.sign(mix[over]) * (0.9 + 0.1 * np.tanh((np.abs(mix[over]) - 0.9) / 0.1))
a, b = int(TA * ssr), int(TB * ssr)
clip = mix[a:b].copy()
fi, fo = int(0.012 * ssr), int(0.03 * ssr)
clip[:fi] *= np.linspace(0, 1, fi)[:, None]; clip[-fo:] *= np.linspace(1, 0, fo)[:, None]
wav = out_mp4 + ".mix.wav"
os.makedirs(os.path.dirname(out_mp4) or ".", exist_ok=True)
sf.write(wav, clip, ssr)
fps = E.NEWBAR["fps"]
i0, n = int(round(TA * fps)), int((TB - TA) * fps)
import multiprocessing as mp
with mp.get_context("fork").Pool(4) as pool:
    E.core.encode(pool.imap(E.frame_bytes_newbar, range(i0, i0 + n), chunksize=2), wav, out_mp4, fps=fps)
print(f"OK {TB - TA:.2f}s window {TA:.2f}-{TB:.2f} of {dur:.1f}s -> {out_mp4}")
if CLEAN:                                          # independent check of the final file (sung mode)
    MCA.gate(out_mp4)
