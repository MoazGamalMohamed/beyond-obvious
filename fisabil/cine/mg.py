# -*- coding: utf-8 -*-
"""فى سبيل العلم — CINEMATIC line «فيزياء الخطر», v3: a TENSION SCENARIO with a CHARACTER inside the car.

Reference = @physicsofdanger (stakes scenario + cinematic 3D scenes). A cartoon driver (Pixar-style stills from
stills_story/) is taken through a tension arc — calm → scared → the bolt STRIKES → he braces → he's safe → the
Faraday cage → the RIGHT way to act — with a dynamic camera (depth-parallax), flash/shake on the strike, sparing
kinetic Arabic, and a PROCEDURAL SUSPENSE SCORE that builds to the strike and releases. Free + automatable.
VO is added later through the locked two-voice gate.

    python fisabil/cine/mg.py frames OUT.png [scene]
    python fisabil/cine/mg.py render OUT.mp4
"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.path.dirname(HERE)
FONTS = os.path.join(FS, "assets", "fonts")
STILLS = os.path.join(HERE, "stills_story")

W = int(os.environ.get("CINE_W", "1080"))
H = int(os.environ.get("CINE_H", "1920"))
FPS = int(os.environ.get("CINE_FPS", "30"))

INK = (10, 12, 20); NIGHT = (18, 26, 44); PAPER = (244, 245, 250)
GOLD = (245, 200, 92); ELEC = (130, 214, 255); RED = (236, 86, 74); GREEN = (120, 216, 150)

sys.path.insert(0, HERE)
import cine_sample as CS   # depth_of + _parallax (shared, same W/H)
import tension_score


# ---------- easing ----------
def clamp(a, lo=0.0, hi=1.0): return max(lo, min(hi, a))
def smooth(a): a = clamp(a); return a * a * (3 - 2 * a)
def ease_out(a): a = clamp(a); return 1 - (1 - a) ** 3
def ease_in(a): a = clamp(a); return a ** 3
def back(a):
    a = clamp(a); c = 1.9
    return 1 + (c + 1) * (a - 1) ** 3 + c * (a - 1) ** 2
def seg(t, a, b): return clamp((t - a) / max(1e-6, b - a))


# ---------- fonts / arabic ----------
def font(px, w="Bold"): return ImageFont.truetype(os.path.join(FONTS, f"Tajawal-{w}.ttf"), int(px))
def ar(d, xy, txt, f, fill, anchor="mm", alpha=255):
    d.text(xy, txt, font=f, fill=(fill if len(fill) == 4 else fill + (int(alpha),)),
           anchor=anchor, direction="rtl", features=["calt"], language="ar")
def ar_w(txt, f):
    b = ImageDraw.Draw(Image.new("RGB", (4, 4))).textbbox((0, 0), txt, font=f, direction="rtl",
                                                          features=["calt"], language="ar")
    return b[2] - b[0]


def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def glow(base, lay, r=16, passes=2, boost=1.15):
    g = lay
    for _ in range(passes): g = g.filter(ImageFilter.GaussianBlur(r))
    if boost != 1:
        a = np.asarray(g).astype(np.float32); a[..., 3] = np.clip(a[..., 3] * boost, 0, 255); g = Image.fromarray(a.astype(np.uint8))
    return Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), g), lay)
def shake(a): return (0, 0) if a <= 0 else (int(np.random.uniform(-a, a)), int(np.random.uniform(-a, a)))


# ---------- cinematic stills + dynamic camera ----------
_IMG = {}; _DEP = {}
def _cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def _still(sid):
    if sid not in _IMG:
        p = os.path.join(STILLS, sid + ".jpg")
        _IMG[sid] = _cover(Image.open(p).convert("RGB"), W, H) if os.path.exists(p) else None
    return _IMG[sid]

def still_cam(sid, t, dur, z0=1.06, z1=1.17, dx=30.0, dy=0.0, settle=0.0):
    im = _still(sid)
    if im is None:
        return bg_grad(INK, NIGHT, (40, 56, 92), 0.5)
    if sid not in _DEP:
        _DEP[sid] = CS.depth_of(im)
    p = ease_out(seg(t, 0, dur))
    zoom = z0 + (z1 - z0) * p
    if settle:
        zoom += settle * (1 - ease_out(seg(t, 0, 0.5)))
    fr = CS._parallax(np.asarray(im, np.float32), _DEP[sid], zoom, dx * (p - 0.5) * 2.0, dy * (p - 0.5) * 2.0)
    return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")


def scrim(base, top_frac, bot_frac=1.0, strength=205, invert=False):
    arr = np.zeros((H, W, 4), np.uint8)
    y0 = int(H * top_frac); y1 = int(H * bot_frac)
    g = np.linspace(0 if not invert else 1, 1 if not invert else 0, max(1, y1 - y0))
    arr[y0:y1, :, 3] = (g * strength).astype(np.uint8)[:, None]
    return Image.alpha_composite(base.convert("RGBA"), Image.fromarray(arr))


def bg_grad(top, bot, glow_c=None, g=0.0, gy=0.4):
    yy = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(top, np.float32)[None, None] * (1 - yy) + np.array(bot, np.float32)[None, None] * yy
    arr = np.repeat(arr, W, 1)
    if glow_c:
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((X - 0.5 * W) / (0.7 * W)) ** 2 + ((Y - gy * H) / (0.6 * H)) ** 2)
        arr += np.clip(1 - r, 0, 1)[..., None] * np.array(glow_c, np.float32) * g
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")


def rain(base, t, amount=70, col=(170, 196, 230)):
    lay = layer(); d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(int(t * FPS) % 999)
    for _ in range(amount):
        x = rng.uniform(0, W); y = rng.uniform(0, H); ln = rng.uniform(22, 48)
        d.line([(x, y), (x - 7, y + ln)], fill=col + (60,), width=2)
    return Image.alpha_composite(base.convert("RGBA"), lay)


def flashwin(base, amt, col=(226, 240, 255)):
    if amt <= 0: return base
    return Image.alpha_composite(base.convert("RGBA"), Image.new("RGBA", (W, H), col + (int(230 * clamp(amt)),)))


def bolt(base, x0, y0, x1, y1, seed, inten=1.0, width=12):
    rng = np.random.default_rng(seed); segs = 11; pts = []
    for i in range(segs + 1):
        f = i / segs
        pts.append((x0 + (x1 - x0) * f + (0 if i in (0, segs) else rng.uniform(-40, 40)), y0 + (y1 - y0) * f))
    lay = layer(); d = ImageDraw.Draw(lay)
    d.line(pts, fill=ELEC + (int(255 * inten),), width=width, joint="curve")
    for _ in range(3):
        k = int(rng.integers(2, segs - 1)); bx, by = pts[k]
        d.line([(bx, by), (bx + rng.uniform(-90, 90), by + rng.uniform(50, 140))], fill=ELEC + (int(180 * inten),),
               width=max(2, width // 2), joint="curve")
    base = glow(base, lay, 18, 2, 1.3)
    core = layer(); ImageDraw.Draw(core).line(pts, fill=(255, 255, 255, int(255 * inten)), width=max(2, width // 2), joint="curve")
    return Image.alpha_composite(base, core)


def current(base, cx, cy, rw, rh, t, flow=1.0):
    lay = layer(); d = ImageDraw.Draw(lay); m = max(1, int(32 * flow))
    for i in range(m):
        a = t * 3 + i * 2 * math.pi / m
        x = cx + rw * math.cos(a); y = cy + rh * math.sin(a); r = 6 + 3 * math.sin(t * 9 + i)
        d.ellipse([x - r, y - r, x + r, y + r], fill=ELEC + (235,))
    return glow(base, lay, 9, 2, 1.3)


# ---------- kinetic text / pills ----------
def kinetic(base, txt, cy, t, t0, px=92, color=PAPER, weight="Black", hold=99, accent=None, maxw=0.86):
    p = seg(t, t0, t0 + 0.42)
    if p <= 0: return base
    sc = back(p) if p < 1 else 1.0
    al = int(255 * smooth(seg(t, t0, t0 + 0.18)))
    if t > t0 + hold: al = int(al * clamp(1 - (t - t0 - hold) / 0.3))
    if al <= 0: return base
    bw = ar_w(txt, font(px, weight))
    if bw > maxw * W: px = px * (maxw * W) / bw
    f = font(px * (0.6 + 0.4 * sc), weight)
    lay = layer(); d = ImageDraw.Draw(lay)
    ar(d, (W // 2 + 3, cy + 4), txt, f, (0, 0, 0), "mm", int(al * 0.72))
    ar(d, (W // 2, cy), txt, f, (accent or color), "mm", al)
    return Image.alpha_composite(base.convert("RGBA"), lay)


def pill(base, txt, cy, t, t0, color=ELEC):
    al = int(235 * smooth(seg(t, t0, t0 + 0.3)))
    if al <= 0: return base
    f = font(40, "Bold"); w = ar_w(txt, f)
    lay = layer(); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([W // 2 - w // 2 - 32, cy - 38, W // 2 + w // 2 + 32, cy + 38], 38,
                         fill=(color[0], color[1], color[2], int(al * 0.26)), outline=color + (al,), width=3)
    ar(dl, (W // 2, cy), txt, f, color, "mm", al)
    return Image.alpha_composite(base.convert("RGBA"), lay)


BAR = 70
def finish(arr): arr[:BAR] = 0; arr[H - BAR:] = 0; return arr
def out_rgb(base, cam=(0, 0)):
    arr = np.asarray(base.convert("RGB"), np.uint8)
    if cam != (0, 0): arr = np.roll(np.roll(arr, cam[1], 0), cam[0], 1)
    return finish(arr.copy())


# ============================================================ TENSION ARC
STRIKE_SCENE = 3       # the interior "struck" face (sc_struck) is index 3
STRIKE_LOCAL = 0.12    # the blinding flash on his face lands 0.12 s into sc_struck

def sc_calm(t, dur):
    """Driver inside the car, worried; a storm closing in. Distant lightning flickers. Tension opens."""
    base = still_cam("calm", t, dur, 1.03, 1.14, dx=22)
    fl = 0.5 * max(0.0, math.sin(t * 2.3)) * (0.3 + 0.7 * seg(t, 0, dur)) * (abs(math.sin(t * 7)) > 0.85)
    base = rain(base, t, 60)
    base = flashwin(base, fl * 0.5)
    base = scrim(base, 0.0, 0.2, 150, invert=True)
    base = scrim(base, 0.70, 1.0, 200)
    # one quiet, serious framing line only — the acting carries the feeling
    base = kinetic(base, "الصاعقة ممكن تضرب عربيتك في أي لحظة", int(H * 0.80), t, 0.5, 50,
                   weight="Bold", hold=dur - 0.8)
    return out_rgb(base, shake(int(2 * fl)))

def sc_scared(t, dur):
    """Close on his face as the storm bears down — no words; the performance carries it."""
    base = still_cam("scared", t, dur, 1.05, 1.16, dx=-18)
    fl = (abs(math.sin(t * 6)) > 0.8) * 0.5 * (0.4 + 0.6 * seg(t, 0, dur))
    base = flashwin(base, fl * 0.45)
    return out_rgb(base, shake(int(3 * fl)))

def sc_strike(t, dur):
    """Exterior wide: the bolt tears down onto the car. Builds to the impact that cuts to his face."""
    land = dur - 0.12                      # the bolt reaches the car just before we cut inside
    base = still_cam("strike", t, dur, 1.12, 1.03, dx=0, settle=0.10)
    base = rain(base, t, 70)
    if t >= land - 0.5:                    # the bolt descends over the last half-second
        prog = clamp((t - (land - 0.5)) / 0.5)
        y1 = int(H * (0.06 + 0.40 * prog))
        base = bolt(base, int(W * 0.5), int(H * 0.02), int(W * 0.52), y1, 6, 0.5 + 0.5 * prog, 11)
    base = flashwin(base, clamp((t - (land - 0.35)) / 0.35) * 0.85)   # glow swells into the cut
    return out_rgb(base, shake(int(3 + 9 * clamp((t - (land - 0.4)) / 0.4))))

def sc_struck(t, dur):
    """INSIDE the car at the moment of impact: the man flinches, a blinding flash fills the cabin, hard shake.
    Reuses the frightened in-car shot so the person reacting is on screen exactly as the bolt lands."""
    base = still_cam("scared", t, dur, 1.26, 1.10, dx=8, settle=0.06)
    base = rain(base, t, 55)
    if t < 0.4:                            # the bolt rips across the windshield in front of him
        base = bolt(base, int(W * 0.12), int(H * 0.30), int(W * 0.9), int(H * 0.26),
                    6, clamp(1 - t / 0.4), 12)
    flash = max(0.0, 1.0 - t / 0.55) + (abs(math.sin(t * 22)) > 0.9) * 0.18   # blinding, then decaying
    base = flashwin(base, min(1.0, flash))
    return out_rgb(base, shake(int(22 * clamp(1 - t / 0.6) + 2)))

def sc_relief(t, dur):
    """He opens his eyes — unharmed. The turn is shown, not told."""
    base = still_cam("relief", t, dur, 1.05, 1.15, dx=20)
    return out_rgb(base)

def sc_cage(t, dur):
    """THE WHY: the car's metal shell is a Faraday cage — charge races around the OUTSIDE. Serious, factual."""
    base = still_cam("cage", t, dur, 1.04, 1.15, dx=16, settle=0.05)
    fl = smooth(seg(t, 0.35, 1.1))
    if fl > 0:   # a cyan charge glow wrapping the metal shell + one bright arc skating across its upper edge
        cy = int(H * 0.585); xs = int(W * 0.5)
        glo = layer(); dg = ImageDraw.Draw(glo)
        dg.ellipse([xs - int(W * 0.42), cy - int(H * 0.085), xs + int(W * 0.42), cy + int(H * 0.11)],
                   fill=(ELEC[0], ELEC[1], ELEC[2], int(78 * fl)))
        base = Image.alpha_composite(base.convert("RGBA"), glo.filter(ImageFilter.GaussianBlur(46)))
        sweep = (t * 0.9) % 1.0            # a single bright arc travels left->right along the shell
        cx = int(W * (0.16 + 0.68 * sweep)); span = int(W * 0.16)
        yy = cy - int(H * 0.012 * math.sin(sweep * math.pi))
        base = bolt(base, cx - span, yy + 6, cx + span, yy - 6, 9, fl * 0.9, 6)
        base = bolt(base, cx - span // 2, yy, cx + span, yy + 8, 5, fl * 0.55, 5)
    base = scrim(base, 0.0, 0.2, 150, invert=True)
    base = scrim(base, 0.58, 1.0, 216)
    base = kinetic(base, "جسم العربية المعدني بيمرّر الشحنة على السطح برّه", int(H * 0.72), t, 0.4, 50, hold=99)
    base = kinetic(base, "قفص فاراداي", int(H * 0.80) + 10, t, 1.6, 88, accent=ELEC + (255,))
    return out_rgb(base, shake(int(2 * math.sin(t * 18))))

def sc_right(t, dur):
    """THE RIGHT WAY to deal with it — the payoff he asked for."""
    base = still_cam("safe", t, dur, 1.05, 1.14, dx=-18)
    base = scrim(base, 0.0, 0.2, 150, invert=True)
    base = scrim(base, 0.34, 1.0, 216)
    base = pill(base, "الصح تعمل إيه؟", int(H * 0.14), t, 0.1, GOLD)
    rows = [("✓", "اقعد جوّه واقفل الشبابيك", GREEN, 0.3),
            ("✓", "سيب إيدك بعيد عن أي معدن", GREEN, 0.75),
            ("✕", "متبقاش في عربية مكشوفة أو موتوسيكل", RED, 1.25)]
    mx = int(W * 0.84); tr = int(W * 0.77); mr = int(W * 0.037)
    for i, (mk, txt, col, t0) in enumerate(rows):
        al = int(255 * smooth(seg(t, t0, t0 + 0.3)))
        if al <= 0: continue
        y = int(H * 0.52) + i * int(H * 0.082); dx = int(70 * (1 - ease_out(seg(t, t0, t0 + 0.4))))
        fpx = 46
        while ar_w(txt, font(fpx, "Bold")) > tr - int(W * 0.05) and fpx > 28: fpx -= 2
        lay = layer(); d = ImageDraw.Draw(lay)
        d.ellipse([mx - mr, y - mr, mx + mr, y + mr], fill=col + (int(al * 0.95),))
        ar(d, (mx, y - 2), mk, font(int(mr * 1.1), "Black"), (10, 12, 20), "mm", al)
        ar(d, (tr - dx, y), txt, font(fpx, "Bold"), PAPER, "rm", al)
        base = Image.alpha_composite(base.convert("RGBA"), lay)
    return out_rgb(base)

def sc_outro(t, dur):
    base = still_cam("safe", t, dur, 1.14, 1.04, dx=16)
    base = scrim(base, 0.0, 0.5, 180, invert=True)
    base = scrim(base, 0.68, 1.0, 200)
    base = kinetic(base, "فيزياء الخطر", int(H * 0.26), t, 0.15, 92, accent=GOLD + (255,))
    base = kinetic(base, "معلومة بتنقذ حياتك كل أسبوع", int(H * 0.26) + 125, t, 0.7, 54)
    base = kinetic(base, "المرة الجاية: ليه الصاعقة بتختار أطول حاجة؟", int(H * 0.8), t, 1.5, 44, accent=ELEC + (255,))
    return out_rgb(base)


SCENES = [(sc_calm, 3.0), (sc_scared, 2.2), (sc_strike, 1.7), (sc_struck, 2.4),
          (sc_relief, 2.6), (sc_cage, 4.3), (sc_right, 4.4), (sc_outro, 3.4)]
CF = 6

GRADE = ("[0:v]tmix=frames=2,eq=contrast=1.05:saturation=1.06,unsharp=5:5:0.4,format=gbrp,split[a][b];"
         "[b]gblur=sigma=20,curves=all='0/0 0.74/0 1/1'[bl];[a][bl]blend=all_mode=screen:all_opacity=0.28,"
         "noise=alls=5:allf=t+u,vignette=PI/5.5,scale=out_color_matrix=bt709,format=yuv420p[v]")


def _strike_abs():
    """Absolute time of the bolt in the final (crossfaded) timeline."""
    start = 0.0
    for i in range(STRIKE_SCENE):
        start += SCENES[i][1] - CF / FPS
    return start + STRIKE_LOCAL


def render(out):
    total = sum(d for _, d in SCENES) - CF / FPS * (len(SCENES) - 1)
    score = os.path.join("/tmp", "cine_score.wav")
    tension_score.build(total + 0.3, _strike_abs(), score)
    cmd = (["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", score,
            "-filter_complex", GRADE + f";[1:a]loudnorm=I=-15:TP=-1.5:LRA=11[a]",
            "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}",
            "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print("[mg] total ≈ %.1fs  strike@%.2fs -> %s" % (total, _strike_abs(), out))
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE); tail = None
    for si, (fn, dur) in enumerate(SCENES):
        n = max(1, int(round(dur * FPS))); buf = []
        for i in range(n):
            np.random.seed(si * 1000 + i)
            fr = fn(i / FPS, dur).astype(np.float32)
            if tail is not None and i < len(tail):
                a = (i + 1) / (len(tail) + 1)
                proc.stdin.write(np.clip(tail[i] * (1 - a) + fr * a, 0, 255).astype(np.uint8).tobytes())
            else:
                buf.append(fr.astype(np.uint8))
                if len(buf) > CF: proc.stdin.write(buf.pop(0).tobytes())
        tail = [x.astype(np.float32) for x in buf]
        print(f"[mg] scene {si} ({fn.__name__}) done")
    for fr in tail: proc.stdin.write(fr.astype(np.uint8).tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode: raise SystemExit("ffmpeg failed")
    print("[mg] wrote", out, os.path.getsize(out))


def frames(out, which=None):
    cells = []
    for si, (fn, dur) in enumerate(SCENES):
        if which is not None and fn.__name__ != which and str(si) != which: continue
        for frac in ((0.4, 0.8) if which else (0.6,)):
            np.random.seed(si * 7 + int(frac * 10))
            cells.append(Image.fromarray(fn(dur * frac, dur)))
    th = 560; thumbs = [c.resize((int(th * W / H), th)) for c in cells]
    g = Image.new("RGB", (sum(x.width for x in thumbs) + 8 * (len(thumbs) + 1), th + 16), (20, 20, 20)); x = 8
    for c in thumbs: g.paste(c, (x, 8)); x += c.width + 8
    g.save(out); print("[mg] frames ->", out, g.size)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "frames"
    arg = sys.argv[2] if len(sys.argv) > 2 else ("frames.png" if cmd == "frames" else "mg.mp4")
    which = sys.argv[3] if len(sys.argv) > 3 else None
    {"frames": lambda: frames(arg, which), "render": lambda: render(arg)}[cmd]()
