# -*- coding: utf-8 -*-
"""فى سبيل العلم — CINEMATIC line ("فيزياء الخطر / Physics of Danger") — look-test renderer.

Self-contained, FREE stack only. Proves the reference's cinematic look without any paid tool:
  * cinematic imagery   : Wikimedia Commons PD / CC0 / CC-BY photos (licence-checked, no SA/NC, no watermark)
  * real motion         : 2.5-D DEPTH PARALLAX (Depth-Anything-V2-Small, CPU) + slow push-ins  -> not a slideshow
  * physics illustration: a procedural Faraday-cage field-line animation (drawn, fully controlled, on-message)
  * film finish         : ffmpeg grade (teal/warm curves, bloom, grain, vignette, light motion blur, letterbox)
  * Arabic captions      : PIL + raqm shaping with the bundled Tajawal font
  * music               : the bundled CC-BY bed (Investigations, Kevin MacLeod), -15 LUFS, ducked fades
VO is intentionally NOT here: the spoken layer goes through the locked two-voice gate once the LOOK is approved.

  python fisabil/cine/cine_sample.py fetch            # download the beats' photos (run on a CI runner; container 429s)
  python fisabil/cine/cine_sample.py render OUT.mp4   # build the look-test
  python fisabil/cine/cine_sample.py preview OUT.png  # one grid of still frames (no network / no depth) for a quick look

Sample topic: "ليه الصاعقة مش بتأذيك وانت جوّه العربية؟" — lightning can't hurt you inside a car (Faraday cage).
Physics is from the US National Weather Service / NOAA lightning-safety guidance: a hard-topped metal vehicle
protects you because the metal shell carries the current around the outside to the ground, NOT the rubber tyres.
"""
import os, sys, io, json, math, hashlib, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.path.dirname(HERE)
MEDIA = os.path.join(HERE, "media")
FONTS = os.path.join(FS, "assets", "fonts")
MUSIC = os.path.join(FS, "music", "Investigations.mp3")   # CC-BY, Kevin MacLeod (incompetech.com)

W = int(os.environ.get("CINE_W", "1080"))
H = int(os.environ.get("CINE_H", "1920"))
FPS = int(os.environ.get("CINE_FPS", "30"))
CF = 10                      # crossfade frames between beats (~0.33 s)
BAR = 70                     # cinematic letterbox bar height (drawn into the frame)

# ---- palette (cinematic, cool-dramatic) ----
INK   = (9, 11, 17)
PAPER = (242, 243, 247)
GOLD  = (240, 196, 92)
CYAN  = (96, 196, 232)
ELEC  = (130, 210, 255)
RED    = (232, 86, 74)
GREEN = (120, 214, 150)


# =============================================================== fonts / arabic
def font(px, weight="Bold"):
    return ImageFont.truetype(os.path.join(FONTS, f"Tajawal-{weight}.ttf"), px)


def ar_size(txt, f):
    im = Image.new("RGB", (4, 4)); d = ImageDraw.Draw(im)
    b = d.textbbox((0, 0), txt, font=f, direction="rtl", features=["calt"], language="ar")
    return b[2] - b[0], b[3] - b[1]


def ar_draw(d, xy, txt, f, fill, anchor="ma"):
    d.text(xy, txt, font=f, fill=fill, anchor=anchor, direction="rtl", features=["calt"], language="ar")


def ar_wrap(txt, f, maxw):
    """Greedy word-wrap of Arabic text to a pixel width; returns list of lines (display order handled by raqm)."""
    words = txt.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if ar_size(t, f)[0] <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


# =============================================================== small image helpers
def _fit_cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def _vignette(w, h, strength=0.65):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2
    r = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2)
    v = np.clip(1.0 - strength * np.clip(r - 0.4, 0, 1) ** 1.6, 0, 1)
    return v[..., None]


def _bars(arr):
    arr[:BAR] = 0; arr[H - BAR:] = 0
    return arr


# =============================================================== depth (optional, CPU)
_DEPTH = None
_DEPTH_TRIED = False


def depth_of(im):
    """Return a HxW float depth in [0,1] (1 = near). Falls back to a radial prior if the model is unavailable."""
    global _DEPTH, _DEPTH_TRIED
    if not _DEPTH_TRIED:
        _DEPTH_TRIED = True
        try:
            from transformers import pipeline
            _DEPTH = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=-1)
            print("[cine] depth model loaded")
        except Exception as e:
            print("[cine] depth model unavailable, using radial prior ->", repr(e)[:120])
            _DEPTH = None
    if _DEPTH is not None:
        try:
            d = np.asarray(_DEPTH(im.convert("RGB"))["depth"], dtype=np.float32)
            d = (d - d.min()) / (d.max() - d.min() + 1e-6)
            return np.asarray(Image.fromarray((d * 255).astype(np.uint8)).resize((im.width, im.height), Image.BILINEAR),
                              dtype=np.float32) / 255.0
        except Exception as e:
            print("[cine] depth failed on a frame ->", repr(e)[:80])
    # fallback: centre is "near"
    yy, xx = np.mgrid[0:im.height, 0:im.width].astype(np.float32)
    r = np.sqrt(((xx - im.width / 2) / (im.width / 2)) ** 2 + ((yy - im.height / 2) / (im.height / 2)) ** 2)
    return np.clip(1.0 - r / 1.6, 0, 1)


def _parallax(base, depth, zoom, dx, dy):
    """Sample base (HxWx3 float) with a per-pixel displacement ∝ depth (near pixels move more) plus a global zoom."""
    h, w = base.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2
    # global zoom about centre
    sx = (xx - cx) / zoom + cx
    sy = (yy - cy) / zoom + cy
    # parallax: near (depth~1) shifts more than far
    d = depth - 0.5
    sx = sx - dx * d
    sy = sy - dy * d
    sx = np.clip(sx, 0, w - 1); sy = np.clip(sy, 0, h - 1)
    x0 = np.floor(sx).astype(np.int32); y0 = np.floor(sy).astype(np.int32)
    x1 = np.clip(x0 + 1, 0, w - 1); y1 = np.clip(y0 + 1, 0, h - 1)
    wx = (sx - x0)[..., None]; wy = (sy - y0)[..., None]
    out = (base[y0, x0] * (1 - wx) * (1 - wy) + base[y0, x1] * wx * (1 - wy) +
           base[y1, x0] * (1 - wx) * wy + base[y1, x1] * wx * wy)
    return out


# =============================================================== captions
def caption_layer(lines, big=False, accent=None):
    """Lower-third caption as an RGBA layer: soft gradient scrim + Tajawal text (optional one accent line in gold)."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fpx = 82 if big else 64
    f = font(fpx, "ExtraBold" if big else "Bold")
    lh = int(fpx * 1.34)
    block_h = lh * len(lines)
    y0 = H - BAR - 150 - block_h
    # scrim
    scrim_top = max(0, y0 - 70)
    grad = np.zeros((H, W, 4), np.uint8)
    for yy in range(scrim_top, H - BAR):
        a = int(np.clip((yy - scrim_top) / max(1, (H - BAR - scrim_top)) * 210, 0, 210))
        grad[yy, :, 3] = a
    lay = Image.alpha_composite(lay, Image.fromarray(grad, "RGBA"))
    d = ImageDraw.Draw(lay)
    for i, ln in enumerate(lines):
        col = accent if (accent and i == len(lines) - 1) else PAPER
        y = y0 + i * lh + lh // 2
        # subtle shadow for legibility
        ar_draw(d, (W // 2 + 2, y + 3), ln, f, (0, 0, 0, 180), anchor="mm")
        ar_draw(d, (W // 2, y), ln, f, col + (255,), anchor="mm")
    return lay


def kicker_layer(txt, color=CYAN):
    """A small top 'chapter' kicker under the top bar."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(40, "Bold")
    w, _ = ar_size(txt, f)
    x = (W - w) // 2; y = BAR + 44
    d.rounded_rectangle((x - 34, y - 34, x + w + 34, y + 34), 34, fill=(color[0], color[1], color[2], 46))
    ar_draw(d, (W // 2, y), txt, f, color + (255,), anchor="mm")
    return lay


# =============================================================== procedural physics illustration (Faraday cage)
def car_silhouette(cx, cy, scale):
    """Points of a simple side-view car body (closed polygon) + two wheel centres."""
    s = scale
    body = [(-220, 40), (-210, -10), (-150, -12), (-120, -70), (30, -78), (95, -14),
            (210, -8), (218, 40), (-220, 40)]
    pts = [(cx + x * s, cy + y * s) for x, y in body]
    wheels = [(cx - 130 * s, cy + 48 * s), (cx + 130 * s, cy + 48 * s)]
    return pts, wheels, 46 * s


def _glow(layer, radius, times=1):
    g = layer
    for _ in range(times):
        g = g.filter(ImageFilter.GaussianBlur(radius))
    return g


def faraday_frame(t, dur):
    """One frame (RGB np.uint8) of the animated Faraday-cage illustration. t in seconds."""
    im = Image.new("RGB", (W, H), INK)
    # cinematic radial background
    bg = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.42) / (H / 2)) ** 2)
    glowbg = np.clip(1 - r, 0, 1)[..., None]
    bg = np.array(INK, np.float32) + glowbg * np.array((12, 30, 40), np.float32)
    im = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")

    cx, cy, scale = W // 2, int(H * 0.46), 1.35
    body, wheels, wr = car_silhouette(cx, cy, scale)

    # --- animation phases ---
    strike = 0.55                      # bolt hits the roof
    flow0, flow1 = 0.75, 2.4           # current flows down the shell
    flash = max(0.0, 1.0 - abs(t - strike) / 0.18)

    # electric-field lines hugging the exterior (concentric offset outlines)
    nshell = 5
    prog_flow = np.clip((t - flow0) / (flow1 - flow0), 0, 1)
    for k in range(1, nshell + 1):
        off = 26 + k * 20
        a = int(150 * (1 - (k - 1) / nshell) * prog_flow)
        if a <= 0:
            continue
        shell = _offset_poly(body, off)
        d.line(shell + [shell[0]], fill=ELEC + (min(255, a + 40),), width=max(3, 7 - k))

    # the car body
    d.polygon(body, fill=(26, 34, 52, 255), outline=(150, 176, 210, 255))
    d.line(body, fill=(170, 196, 230, 255), width=5)
    for wx, wy in wheels:
        d.ellipse((wx - wr, wy - wr, wx + wr, wy + wr), fill=(20, 22, 30, 255), outline=(90, 100, 120, 255), width=4)
        d.ellipse((wx - wr * 0.4, wy - wr * 0.4, wx + wr * 0.4, wy + wr * 0.4), fill=(60, 66, 80, 255))

    # cabin "E ≈ 0" calm interior
    if t > flow0 + 0.2:
        fz = font(66, "ExtraBold")
        d.text((cx - 10, cy - int(36 * scale)), "E≈0", font=fz, fill=GREEN + (255,), anchor="mm")

    # lightning bolt striking the roof
    if t >= strike - 0.05:
        bolt = _bolt((cx - 30, int(cy - 220 * scale)), (cx - 30, int(cy - 78 * scale)), seed=3)
        bl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
        bd.line(bolt, fill=ELEC + (255,), width=8, joint="curve")
        im = Image.alpha_composite(im.convert("RGBA"), _glow(bl, 14, 2)).convert("RGB")
        im = Image.alpha_composite(im.convert("RGBA"), bl).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")

    # whole-frame flash on strike
    if flash > 0:
        ov = Image.new("RGBA", (W, H), (210, 232, 255, int(150 * flash)))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")

    # ground + arrows to earth (current drains to ground)
    gy = cy + int(70 * scale)
    d.line((120, gy, W - 120, gy), fill=(90, 110, 140, 200), width=5)
    if prog_flow > 0.3:
        for gx in (cx - 230, cx + 230):
            aa = int(200 * prog_flow)
            d.line((gx, cy + 30, gx, gy - 6), fill=GOLD + (aa,), width=6)
            d.polygon([(gx - 12, gy - 20), (gx + 12, gy - 20), (gx, gy - 2)], fill=GOLD + (aa,))

    # label (sits under the car, clear of the lower-third caption zone)
    lf = font(72, "Black")
    ly = min(cy + int(210 * scale), H - BAR - 430)
    ar_draw(d, (W // 2, ly), "قفص فاراداي", lf, GOLD + (255,), anchor="mm")
    return np.asarray(im, np.uint8)


def _offset_poly(poly, off):
    """Push a polygon outward from its centroid by `off` px (cheap outline offset for the shell field-lines)."""
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    out = []
    for x, y in poly:
        dx, dy = x - cx, y - cy
        n = math.hypot(dx, dy) + 1e-6
        out.append((x + dx / n * off, y + dy / n * off - off * 0.15))
    return out


def _bolt(p0, p1, seg=7, spread=26, seed=0):
    rng = np.random.default_rng(seed)
    pts = [p0]
    for i in range(1, seg):
        f = i / seg
        x = p0[0] + (p1[0] - p0[0]) * f + rng.uniform(-spread, spread)
        y = p0[1] + (p1[1] - p0[1]) * f
        pts.append((x, y))
    pts.append(p1)
    return pts


# =============================================================== title / hook card
def title_frame(t, dur, big, sub, accent=GOLD):
    im = Image.new("RGB", (W, H), INK)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.4) / (H / 2)) ** 2)
    g = np.clip(1 - r, 0, 1)[..., None]
    arr = np.array(INK, np.float32) + g * np.array((14, 32, 44), np.float32)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    # animated drifting grain dots (subtle life)
    rng = np.random.default_rng(7)
    for _ in range(60):
        x = rng.uniform(0, W); y = (rng.uniform(0, H) + t * 18) % H
        d.ellipse((x, y, x + 2, y + 2), fill=(ELEC[0], ELEC[1], ELEC[2], 40))
    fade = min(1.0, t / 0.6) * min(1.0, (dur - t) / 0.5)
    fb = font(96, "Black")
    lines = ar_wrap(big, fb, W - 180)
    lh = int(96 * 1.3); y0 = int(H * 0.42) - lh * len(lines) // 2
    for i, ln in enumerate(lines):
        ar_draw(d, (W // 2 + 2, y0 + i * lh + 3), ln, fb, (0, 0, 0, int(170 * fade)), anchor="mm")
        ar_draw(d, (W // 2, y0 + i * lh), ln, fb, PAPER + (int(255 * fade),), anchor="mm")
    if sub:
        fs = font(58, "Bold")
        ar_draw(d, (W // 2, y0 + len(lines) * lh + 40), sub, fs, accent + (int(255 * fade),), anchor="mm")
    return np.asarray(im, np.uint8)


# =============================================================== BEATS
# kind: title | photo | faraday
# cap: list of Arabic caption lines ; accent: gold line index handled as the last line
# FLUX.1-schnell (Apache-2.0, commercial-safe, no watermark) cinematic stills — generated free (fisabil/cine/gen_flux.py)
# and committed under stills/<sid>.jpg. Each prompt is staged to be ON-MESSAGE and free of text/plates/faces.
FLUX_SPACE = "black-forest-labs/FLUX.1-schnell"
BEATS = [
    dict(kind="title", dur=3.2, big="لو صاعقة ضربت العربية وانت جوّه…",
         sub="فيزياء الخطر", cap=None),
    dict(kind="photo", dur=4.6, sid="storm_car", seed=7, move=(1.14, 44, 20), kicker="الخطر",
         flux="cinematic wide shot, a lone car on an empty desert highway at night under a violent lightning "
              "storm, multiple lightning bolts, dramatic volumetric light, moody teal and amber color grade, "
              "wet reflective asphalt, photorealistic 35mm anamorphic film still, rain, high detail",
         cap=["الصاعقة فيها ملايين الفولت", "وحرارتها أسخن من سطح الشمس ٥ مرات"]),
    dict(kind="photo", dur=4.4, sid="inside_car", seed=21, move=(1.10, -44, 16), kicker="الموقف",
         flux="cinematic view from inside a car at night during a thunderstorm, rain streaming down the "
              "windshield, a bright lightning bolt flashing outside, calm driver silhouette from behind, soft "
              "dashboard glow, safe interior, moody cinematic color grade, 35mm film still, shallow depth of field",
         cap=["وبتضرب العربية وانت جوّه…", "بس إنت مش بيحصلّك حاجة"], accent=GREEN),
    dict(kind="photo", dur=4.2, sid="tyre", seed=33, move=(1.16, 36, 26), kicker="الخرافة",
         flux="cinematic extreme close-up of a car rubber tyre on wet asphalt at night, rain droplets, "
              "reflections, dramatic rim lighting, shallow depth of field, photorealistic film still, moody",
         cap=["الناس فاكرة إن الكاوتش هو اللي بيعزلك", "غلط."], accent=RED),
    dict(kind="photo", dur=4.0, sid="metal_body", seed=44, move=(1.12, 40, 18), kicker="الحقيقة",
         flux="cinematic close-up of a glossy car metal body panel, polished reflective steel surface with water "
              "droplets, dramatic studio lighting, deep blue reflections, photorealistic, 35mm film still, high detail",
         cap=["اللي بيحميك هو جسم العربية", "المعدن نفسه"], accent=GOLD),
    dict(kind="faraday", dur=6.2, kicker="الفيزياء",
         cap=["المعدن بيسيّب الشحنة تمشي على بَرّه", "وتنزل الأرض — جوّه المجال يساوي صفر"]),
    dict(kind="photo", dur=4.6, sid="faraday_demo", seed=59, move=(1.13, -40, 22), kicker="اللي يفيدك",
         flux="cinematic photograph of a Faraday cage demonstration in a dark science museum, brilliant electric "
              "arcs and sparks striking the outside of a metal mesh cage, a person sitting calmly safe inside, "
              "dramatic blue electricity, long exposure, high detail",
         cap=["سيب إيدك بعيد عن المعدن وقفّل الشبابيك", "عربية مكشوفة أو موتوسيكل = مفيش حماية"], accent=GOLD),
    dict(kind="title", dur=3.6, big="معلومة بتنقذ حياتك كل أسبوع",
         sub="المرة الجاية: ليه الصاعقة بتختار أطول حاجة؟", cap=None, accent=CYAN),
]


# =============================================================== beat -> frames
STILLS = os.path.join(HERE, "stills")


def _load_photo(b):
    sid = b.get("sid", "x")
    for p in (os.path.join(STILLS, sid + ".jpg"), os.path.join(MEDIA, sid + ".jpg")):
        if os.path.exists(p):
            return Image.open(p).convert("RGB")
    # stand-in gradient so the renderer still runs before the still is generated
    arr = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    arr[..., 0] = 20 + 60 * (xx / W); arr[..., 1] = 24 + 40 * (yy / H); arr[..., 2] = 48 + 90 * (1 - yy / H)
    return Image.fromarray(arr.astype(np.uint8))


def gen_beat(b):
    dur, n = b["dur"], max(1, int(round(b["dur"] * FPS)))
    cap = b.get("cap")
    cap_layer = None
    if cap:
        lines = []
        for ln in cap:
            lines += ar_wrap(ln, font(64, "Bold"), W - 150)
        cap_layer = caption_layer(lines, accent=b.get("accent"))
    kick = kicker_layer(b["kicker"]) if b.get("kicker") else None

    if b["kind"] == "photo":
        base_im = _fit_cover(_load_photo(b), W, H)
        base = np.asarray(base_im, np.float32)
        depth = depth_of(base_im)
        zoom0, dxA, dyA = b["move"]
        vig = _vignette(W, H)
        for i in range(n):
            f = i / max(1, n - 1)
            e = f * f * (3 - 2 * f)                     # smoothstep ease
            zoom = 1.0 + (zoom0 - 1.0) * e
            dx = dxA * (e - 0.5) * 2
            dy = dyA * (e - 0.5) * 2
            fr = _parallax(base, depth, zoom, dx, dy)
            fr = fr * (0.5 + 0.5 * vig)                 # gentle in-frame vignette
            yield _compose(fr, cap_layer, kick, i, n)

    elif b["kind"] == "faraday":
        for i in range(n):
            fr = faraday_frame(i / FPS, dur).astype(np.float32)
            yield _compose(fr, cap_layer, kick, i, n)

    else:  # title
        for i in range(n):
            fr = title_frame(i / FPS, dur, b["big"], b.get("sub"), b.get("accent", GOLD)).astype(np.float32)
            yield _compose(fr, None, None, i, n)


def _compose(fr, cap_layer, kick, i, n):
    im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
    if kick is not None:
        im = Image.alpha_composite(im, kick)
    if cap_layer is not None:
        # caption fades in over the first 0.4 s
        a = min(1.0, i / 12)
        if a < 1.0:
            cl = cap_layer.copy(); cl.putalpha(cl.getchannel("A").point(lambda v: int(v * a)))
        else:
            cl = cap_layer
        im = Image.alpha_composite(im, cl)
    arr = np.asarray(im.convert("RGB"), np.uint8).copy()
    return _bars(arr)


# =============================================================== assemble (ffmpeg grade + music)
# Gentle "film finish": FLUX stills are already cinematically coloured, so grade lightly — contrast, a whisper of
# cool-shadow / warm-highlight, bloom on highlights, grain, vignette, light motion blur. (A heavy grade turned
# everything magenta; keep saturation near 1.)
GRADE = (
    "[0:v]tmix=frames=2,"
    "eq=contrast=1.04:saturation=1.03,"
    "curves=b='0/0.02 1/0.94',"
    "unsharp=5:5:0.4,format=gbrp,split[base][bh];"          # gbrp: blend MUST run in RGB (screen in YUV ruins colour)
    "[bh]gblur=sigma=18,curves=all='0/0 0.78/0 1/1'[bloom];"
    "[base][bloom]blend=all_mode=screen:all_opacity=0.26,"
    "noise=alls=5:allf=t+u,vignette=PI/5.5,scale=out_color_matrix=bt709,format=yuv420p[v]"
)


def render(out):
    total = sum(b["dur"] for b in BEATS) - CF / FPS * (len(BEATS) - 1)
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", MUSIC,
           "-filter_complex",
           GRADE + f";[1:a]loudnorm=I=-15:TP=-1.5:LRA=11,afade=t=in:st=0:d=1.2,"
           f"afade=t=out:st={max(0,total-1.6):.2f}:d=1.6[a]",
           "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}",
           "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    print("[cine] total ≈ %.1fs ; encoding -> %s" % (total, out))
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    tail = None
    for bi, b in enumerate(BEATS):
        buf = []
        for i, fr in enumerate(gen_beat(b)):
            if tail is not None and i < len(tail):
                a = (i + 1) / (len(tail) + 1)
                fr = (tail[i] * (1 - a) + fr * a)
                proc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
            else:
                buf.append(fr.astype(np.uint8) if fr.dtype != np.uint8 else fr)
                if len(buf) > CF:
                    proc.stdin.write(buf.pop(0).tobytes())
        tail = [x.astype(np.float32) for x in buf]
        print(f"[cine] beat {bi} ({b['kind']}) done")
    for fr in tail:
        proc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode:
        raise SystemExit("ffmpeg failed")
    print("[cine] wrote", out, os.path.getsize(out), "bytes")


# =============================================================== media fetch (runner)
def fetch():
    sys.path.insert(0, os.path.join(FS, "films"))
    import importlib
    fm = importlib.import_module("fetch_media")
    os.makedirs(MEDIA, exist_ok=True)
    creds = {}
    for b in BEATS:
        if b["kind"] != "photo":
            continue
        slug = hashlib.sha1(b["q"][0].encode()).hexdigest()[:14]
        out = os.path.join(MEDIA, slug + ".jpg")
        cands = []
        for q in b["q"]:
            try:
                cands += [dict(r, q=q) for r in fm.search(q, n=6)]       # Wikimedia Commons (PD/CC0/CC-BY)
            except Exception as e:
                print("[fetch] commons error", q, repr(e)[:70])
            cands += [dict(r, q=q) for r in _openverse(q, n=6)]          # Openverse fallback
        got = False
        for r in cands:
            try:
                im = _dl(r["url"])
                if min(im.size) < 700:
                    continue
                _fit_cover(im, W, H).save(out, quality=92)               # vertical cover for the short
                creds[slug] = dict(q=r["q"], title=r.get("title", ""), author=r.get("author", ""),
                                   license=r.get("license", ""), page=r.get("page", ""))
                print("[fetch] %-38s <- %s (%s)" % (r["q"][:38], str(r.get("title", ""))[:44], r.get("license", "")))
                got = True; break
            except Exception as e:
                continue
        if not got:
            print("[fetch] !! no image for", b["q"], "-> procedural fallback")
    json.dump(creds, open(os.path.join(MEDIA, "credits.json"), "w"), ensure_ascii=False, indent=1)
    print("[fetch] credits ->", os.path.join(MEDIA, "credits.json"))


def _dl(url):
    import requests
    r = requests.get(url, headers={"User-Agent": "FiSabilCineBot/1.0 (educational; free-licence only)"}, timeout=40)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content)).convert("RGB")


def _openverse(q, n=6):
    """CC0 / PD / CC-BY images from Openverse (commercial-use + modification only; never SA/NC). Returns candidates."""
    import requests
    try:
        r = requests.get("https://api.openverse.org/v1/images/",
                         params=dict(q=q, license="cc0,pdm,by", license_type="commercial,modification",
                                     size="large", page_size=n, mature="false"),
                         headers={"User-Agent": "FiSabilCineBot/1.0 (educational; free-licence only)"}, timeout=40)
        r.raise_for_status()
        out = []
        for it in r.json().get("results", []):
            lic = (it.get("license") or "").lower()
            if "sa" in lic or "nc" in lic:
                continue
            if (it.get("width") or 0) < 1200:
                continue
            out.append(dict(url=it.get("url"), title=(it.get("title") or q)[:80],
                            author=(it.get("creator") or "")[:120],
                            license=f"CC {it.get('license','').upper()} {it.get('license_version','')}".strip(),
                            page=it.get("foreign_landing_url") or it.get("detail_url") or ""))
        return out
    except Exception as e:
        print("[fetch] openverse error", repr(e)[:80]); return []


# =============================================================== preview grid (no network, no depth)
def _preview_frame(b):
    cap = b.get("cap")
    cap_layer = None
    if cap:
        lines = []
        for ln in cap:
            lines += ar_wrap(ln, font(64, "Bold"), W - 150)
        cap_layer = caption_layer(lines, accent=b.get("accent"))
    kick = kicker_layer(b["kicker"]) if b.get("kicker") else None
    if b["kind"] == "photo":
        base_im = _fit_cover(_load_photo(b), W, H)
        base = np.asarray(base_im, np.float32)
        depth = depth_of(base_im)                       # radial fallback here (no model) -> fast
        zoom0, dxA, dyA = b["move"]
        fr = _parallax(base, depth, 1.0 + (zoom0 - 1.0) * 0.6, dxA * 0.2, dyA * 0.2)
        fr = fr * (0.5 + 0.5 * _vignette(W, H))
    elif b["kind"] == "faraday":
        fr = faraday_frame(b["dur"] * 0.72, b["dur"]).astype(np.float32)
    else:
        fr = title_frame(b["dur"] * 0.5, b["dur"], b["big"], b.get("sub"), b.get("accent", GOLD)).astype(np.float32)
    return Image.fromarray(_compose(fr, cap_layer, kick, 99, 100))


def preview(out):
    global _DEPTH_TRIED, _DEPTH
    _DEPTH_TRIED, _DEPTH = True, None                    # radial depth only -> fast, no model download
    cols = []
    for b in BEATS:
        cols.append(_preview_frame(b))
    th = 520
    thumbs = [im.resize((int(th * W / H), th)) for im in cols]
    gw = sum(t.width for t in thumbs) + 10 * (len(thumbs) + 1)
    grid = Image.new("RGB", (gw, th + 20), (0, 0, 0))
    x = 10
    for t in thumbs:
        grid.paste(t, (x, 10)); x += t.width + 10
    grid.save(out)
    print("[cine] preview grid ->", out, grid.size)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "preview"
    arg = sys.argv[2] if len(sys.argv) > 2 else ("preview.png" if cmd == "preview" else "cine_sample.mp4")
    os.makedirs(MEDIA, exist_ok=True)
    {"fetch": lambda: fetch(), "render": lambda: render(arg), "preview": lambda: preview(arg)}[cmd]()
