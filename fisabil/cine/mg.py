# -*- coding: utf-8 -*-
"""فى سبيل العلم — CINEMATIC line «فيزياء الخطر»: 3D-CARTOON + MOTION-GRAPHICS engine.

Every beat is a full-frame 3D-cartoon FLUX still of the SAME car character (stills_cartoon.py), given a dynamic
camera (depth-parallax push/pan, reused from cine_sample) and a motion-graphics overlay drawn in code: kinetic
Arabic typography, particle electricity, flash cuts, screen shake, kicker pills. Hard COLD-OPEN hook in the first
half-second. Free + automatable (PIL/numpy + ffmpeg). VO is added later through the locked two-voice gate.

    python fisabil/cine/mg.py frames OUT.png [scene]
    python fisabil/cine/mg.py render OUT.mp4
"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.path.dirname(HERE)
FONTS = os.path.join(FS, "assets", "fonts")
ASSETS = os.path.join(HERE, "assets_mg")
STILLS = os.path.join(HERE, "stills_cartoon")
MUSIC = os.path.join(FS, "music", "Investigations.mp3")

W = int(os.environ.get("CINE_W", "1080"))
H = int(os.environ.get("CINE_H", "1920"))
FPS = int(os.environ.get("CINE_FPS", "30"))

INK = (10, 12, 20); NIGHT = (18, 26, 44); PAPER = (244, 245, 250)
GOLD = (245, 200, 92); ELEC = (130, 214, 255); RED = (236, 86, 74); GREEN = (120, 216, 150)

sys.path.insert(0, HERE)
import cine_sample as CS   # depth_of + _parallax (shared, same W/H)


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


# ---------- cartoon stills + dynamic camera ----------
_IMG = {}; _DEP = {}
def _cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def _still(sid):
    if sid not in _IMG:
        p = os.path.join(STILLS, sid + ".jpg")
        if not os.path.exists(p) and sid == "cage":
            p = os.path.join(ASSETS, "scene_cage.png")
        _IMG[sid] = _cover(Image.open(p).convert("RGB"), W, H) if os.path.exists(p) else None
    return _IMG[sid]

def still_cam(sid, t, dur, z0=1.06, z1=1.17, dx=38.0, dy=0.0, settle=0.0):
    """Full-frame cartoon still with a depth-parallax push-in + slow pan. settle>0 adds an early overshoot punch-in."""
    im = _still(sid)
    if im is None:
        return bg_grad(INK, NIGHT, (40, 56, 92), 0.5)
    if sid not in _DEP:
        _DEP[sid] = CS.depth_of(im)
    p = ease_out(seg(t, 0, dur))
    zoom = z0 + (z1 - z0) * p
    if settle:
        zoom += settle * (1 - ease_out(seg(t, 0, 0.5)))   # lands from a punch-in
    px = dx * (p - 0.5) * 2.0
    fr = CS._parallax(np.asarray(im, np.float32), _DEP[sid], zoom, px, dy * (p - 0.5) * 2.0)
    return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")


def scrim(base, top_frac, bot_frac=1.0, strength=205, invert=False):
    """Darken a vertical band for caption legibility (fades in downward, or upward if invert)."""
    arr = np.zeros((H, W, 4), np.uint8)
    y0 = int(H * top_frac); y1 = int(H * bot_frac)
    g = np.linspace(0 if not invert else 1, 1 if not invert else 0, max(1, y1 - y0))
    arr[y0:y1, :, 3] = (g * strength).astype(np.uint8)[:, None]
    return Image.alpha_composite(base.convert("RGBA"), Image.fromarray(arr))


# ---------- atmosphere / fx ----------
def bg_grad(top, bot, glow_c=None, g=0.0, gy=0.4):
    yy = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(top, np.float32)[None, None] * (1 - yy) + np.array(bot, np.float32)[None, None] * yy
    arr = np.repeat(arr, W, 1)
    if glow_c:
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((X - 0.5 * W) / (0.7 * W)) ** 2 + ((Y - gy * H) / (0.6 * H)) ** 2)
        arr += np.clip(1 - r, 0, 1)[..., None] * np.array(glow_c, np.float32) * g
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")


def rain(base, t, amount=90, col=(170, 196, 230)):
    lay = layer(); d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(int(t * FPS) % 999)
    for _ in range(amount):
        x = rng.uniform(0, W); y = rng.uniform(0, H); ln = rng.uniform(22, 48)
        d.line([(x, y), (x - 7, y + ln)], fill=col + (70,), width=2)
    return Image.alpha_composite(base.convert("RGBA"), lay)


def bolt(base, x0, y0, x1, y1, seed, inten=1.0, width=11):
    rng = np.random.default_rng(seed); segs = 10; pts = []
    for i in range(segs + 1):
        f = i / segs
        pts.append((x0 + (x1 - x0) * f + (0 if i in (0, segs) else rng.uniform(-36, 36)), y0 + (y1 - y0) * f))
    lay = layer(); d = ImageDraw.Draw(lay)
    d.line(pts, fill=ELEC + (int(255 * inten),), width=width, joint="curve")
    for _ in range(2):
        k = int(rng.integers(2, segs - 1)); bx, by = pts[k]
        d.line([(bx, by), (bx + rng.uniform(-80, 80), by + rng.uniform(40, 120))], fill=ELEC + (int(180 * inten),),
               width=max(2, width // 2), joint="curve")
    base = glow(base, lay, 16, 2, 1.25)
    core = layer(); ImageDraw.Draw(core).line(pts, fill=(255, 255, 255, int(255 * inten)), width=max(2, width // 2), joint="curve")
    return Image.alpha_composite(base, core)


def current(base, cx, cy, rw, rh, t, flow=1.0):
    """charge particles racing around an ellipse that hugs the car shell."""
    lay = layer(); d = ImageDraw.Draw(lay); m = max(1, int(30 * flow))
    for i in range(m):
        a = t * 3 + i * 2 * math.pi / m
        x = cx + rw * math.cos(a); y = cy + rh * math.sin(a); r = 6 + 3 * math.sin(t * 9 + i)
        d.ellipse([x - r, y - r, x + r, y + r], fill=ELEC + (235,))
    return glow(base, lay, 9, 2, 1.3)


# ---------- kinetic text / pills ----------
def kinetic(base, txt, cy, t, t0, px=100, color=PAPER, weight="Black", hold=99, accent=None, maxw=0.86):
    p = seg(t, t0, t0 + 0.42)
    if p <= 0: return base
    sc = back(p) if p < 1 else 1.0
    al = int(255 * smooth(seg(t, t0, t0 + 0.18)))
    if t > t0 + hold: al = int(al * clamp(1 - (t - t0 - hold) / 0.3))
    if al <= 0: return base
    bw = ar_w(txt, font(px, weight))                       # fit base size to the frame width (never clip)
    if bw > maxw * W: px = px * (maxw * W) / bw
    f = font(px * (0.55 + 0.45 * sc), weight)
    lay = layer(); d = ImageDraw.Draw(lay)
    ar(d, (W // 2 + 3, cy + 4), txt, f, (0, 0, 0), "mm", int(al * 0.7))
    ar(d, (W // 2, cy), txt, f, (accent or color), "mm", al)
    return Image.alpha_composite(base.convert("RGBA"), lay)


def pill(base, txt, cy, t, t0, color=ELEC):
    al = int(235 * smooth(seg(t, t0, t0 + 0.3)))
    if al <= 0: return base
    f = font(42, "Bold"); w = ar_w(txt, f)
    lay = layer(); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([W // 2 - w // 2 - 34, cy - 40, W // 2 + w // 2 + 34, cy + 40], 40,
                         fill=(color[0], color[1], color[2], int(al * 0.26)), outline=color + (al,), width=3)
    ar(dl, (W // 2, cy), txt, f, color, "mm", al)
    return Image.alpha_composite(base.convert("RGBA"), lay)


BAR = 70
def finish(arr): arr[:BAR] = 0; arr[H - BAR:] = 0; return arr
def out_rgb(base, cam=(0, 0)):
    arr = np.asarray(base.convert("RGB"), np.uint8)
    if cam != (0, 0): arr = np.roll(np.roll(arr, cam[1], 0), cam[0], 1)
    return finish(arr.copy())


# ============================================================ SCENES (cold-open → curiosity → myth → reveal → payoff)
def sc_hook(t, dur):
    """COLD OPEN: already mid-storm; the bolt hits the car at t≈0.4 with a white flash + hard shake."""
    strike = 0.42; flash = max(0.0, 1 - abs(t - strike) / 0.12)
    base = still_cam("strike", t, dur, 1.14, 1.02, dx=-20, settle=0.10)   # snap-in then settle
    base = rain(base, t, 80)
    if t >= strike - 0.02:
        base = bolt(base, W // 2 - 20, int(H * 0.04), W // 2 - 20, int(H * 0.40), 3, clamp(1 - (t - strike) / 0.45), 12)
    if flash > 0:
        base = Image.alpha_composite(base.convert("RGBA"), Image.new("RGBA", (W, H), (226, 240, 255, int(210 * flash))))
    base = scrim(base, 0.58, 1.0, 215)
    base = kinetic(base, "صاعقة ضربت العربية", int(H * 0.70), t, 0.45, 104, hold=0.85, accent=PAPER + (255,))
    base = kinetic(base, "واللي جوّه؟ مبسوط!", int(H * 0.70), t, 1.65, 104, hold=0.95, accent=GREEN + (255,))
    base = kinetic(base, "ليه؟", int(H * 0.70) + 165, t, 2.45, 120, accent=GOLD + (255,))
    return out_rgb(base, shake(int(16 * flash)))


def sc_calm(t, dur):
    base = still_cam("calm", t, dur, 1.05, 1.15, dx=26)
    base = scrim(base, 0.0, 0.26, 150, invert=True)
    base = scrim(base, 0.62, 1.0, 205)
    base = pill(base, "الحيرة", int(H * 0.14), t, 0.1, GOLD)
    base = kinetic(base, "الصاعقة فيها ملايين الفولت", int(H * 0.72), t, 0.3, 60, hold=99)
    base = kinetic(base, "وهو مَحصلّوش حاجة!", int(H * 0.78) + 20, t, 1.1, 84, accent=GREEN + (255,))
    return out_rgb(base)


def sc_danger(t, dur):
    base = still_cam("strike", t, dur, 1.18, 1.30, dx=18, dy=-24)   # push toward the bolt
    base = scrim(base, 0.0, 0.26, 150, invert=True)
    base = scrim(base, 0.58, 1.0, 215)
    base = pill(base, "الخطر", int(H * 0.14), t, 0.1, RED)
    v = int(100 * ease_out(seg(t, 0.3, 1.4)))
    base = kinetic(base, f"{v} مليون فولت", int(H * 0.70), t, 0.3, 104, accent=GOLD + (255,))
    base = kinetic(base, "أسخن من الشمس بخمس مرات", int(H * 0.77) + 24, t, 1.5, 56)
    return out_rgb(base, shake(int(3 * (v < 100))))


def sc_myth(t, dur):
    base = still_cam("tyre", t, dur, 1.08, 1.18, dx=-30)
    base = scrim(base, 0.0, 0.26, 150, invert=True)
    base = scrim(base, 0.58, 1.0, 210)
    base = pill(base, "الخرافة", int(H * 0.14), t, 0.1, GOLD)
    base = kinetic(base, "الناس فاكرة الكاوتش هو اللي بيعزلك", int(H * 0.70), t, 0.3, 54, hold=99)
    p = seg(t, 1.1, 1.45)
    if p > 0:
        cx, cy = W // 2, int(H * 0.40); al = int(255 * smooth(seg(t, 1.1, 1.3))); r = int(150 * back(p))
        lay = layer(); dl = ImageDraw.Draw(lay)
        dl.line([cx - r, cy - r, cx + r, cy + r], fill=RED + (al,), width=32)
        dl.line([cx - r, cy + r, cx + r, cy - r], fill=RED + (al,), width=32)
        base = Image.alpha_composite(base.convert("RGBA"), lay)
        base = kinetic(base, "غلط!", int(H * 0.81), t, 1.3, 120, accent=RED + (255,))
    return out_rgb(base, shake(int(10 * max(0, 1 - abs(t - 1.3) / 0.12))))


def sc_reveal(t, dur):
    """THE WOW: the cartoon car with charge racing around its metal shell — the Faraday cage."""
    base = still_cam("cage", t, dur, 1.03, 1.14, dx=16, settle=0.06)
    base = current(base, W // 2, int(H * 0.40), 330, 300, t, smooth(seg(t, 0.4, 1.2)))
    base = scrim(base, 0.0, 0.24, 150, invert=True)
    base = scrim(base, 0.60, 1.0, 215)
    base = pill(base, "الحقيقة", int(H * 0.13), t, 0.1, ELEC)
    base = kinetic(base, "اللي بيحميك جسم العربية المعدني", int(H * 0.72), t, 0.4, 56, hold=99)
    base = kinetic(base, "قفص فاراداي", int(H * 0.79) + 24, t, 1.5, 96, accent=GOLD + (255,))
    return out_rgb(base, shake(int(2 * math.sin(t * 20))))


def sc_physics(t, dur):
    base = still_cam("charge", t, dur, 1.06, 1.17, dx=28)
    base = scrim(base, 0.0, 0.24, 150, invert=True)
    base = scrim(base, 0.58, 1.0, 212)
    base = pill(base, "الفيزياء", int(H * 0.14), t, 0.1, ELEC)
    if t > 0.9:
        cx, cy = W // 2, int(H * 0.40)
        al = int(255 * smooth(seg(t, 0.9, 1.2)))
        lay = layer(); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([cx - 120, cy - 54, cx + 120, cy + 54], 24, fill=(10, 14, 22, int(al * 0.8)),
                             outline=GREEN + (al,), width=3)
        ar(dl, (cx, cy), "E = 0", font(62, "ExtraBold"), GREEN, "mm", al)
        base = Image.alpha_composite(base.convert("RGBA"), lay)
    base = kinetic(base, "الشحنة بتمشي على السطح برّه", int(H * 0.72), t, 0.4, 54, hold=99)
    base = kinetic(base, "جوّه العربية المجال صفر", int(H * 0.78) + 22, t, 1.2, 70, accent=GREEN + (255,))
    return out_rgb(base)


def sc_useful(t, dur):
    base = still_cam("safe", t, dur, 1.05, 1.15, dx=-22)
    base = scrim(base, 0.0, 0.24, 160, invert=True)
    base = scrim(base, 0.40, 1.0, 215)
    base = pill(base, "اللي يفيدك", int(H * 0.14), t, 0.1, GOLD)
    rows = [("✓", "اقفل الشبابيك واقعد جوّه", GREEN, 0.3),
            ("✓", "سيب إيدك بعيد عن المعدن", GREEN, 0.75),
            ("✕", "عربية مكشوفة أو موتوسيكل = مفيش حماية", RED, 1.25)]
    mx = int(W * 0.84); tr = int(W * 0.77); mr = int(W * 0.037)   # marker centre, text right edge, marker radius
    for i, (mk, txt, col, t0) in enumerate(rows):
        al = int(255 * smooth(seg(t, t0, t0 + 0.3)))
        if al <= 0: continue
        y = int(H * 0.52) + i * int(H * 0.082)
        dx = int(70 * (1 - ease_out(seg(t, t0, t0 + 0.4))))
        fpx = 48
        while ar_w(txt, font(fpx, "Bold")) > tr - int(W * 0.05) and fpx > 30:
            fpx -= 2
        lay = layer(); d = ImageDraw.Draw(lay)
        d.ellipse([mx - mr, y - mr, mx + mr, y + mr], fill=col + (int(al * 0.95),))
        ar(d, (mx, y - 2), mk, font(int(mr * 1.1), "Black"), (10, 12, 20), "mm", al)
        ar(d, (tr - dx, y), txt, font(fpx, "Bold"), PAPER, "rm", al)
        base = Image.alpha_composite(base.convert("RGBA"), lay)
    return out_rgb(base)


def sc_outro(t, dur):
    base = still_cam("driveoff", t, dur, 1.16, 1.04, dx=20)   # pull back as it drives away
    base = scrim(base, 0.0, 0.52, 170, invert=True)
    base = kinetic(base, "فيزياء الخطر", int(H * 0.24), t, 0.15, 96, accent=GOLD + (255,))
    base = kinetic(base, "معلومة بتنقذ حياتك كل أسبوع", int(H * 0.24) + 130, t, 0.7, 56)
    base = scrim(base, 0.68, 1.0, 200)
    base = kinetic(base, "المرة الجاية: ليه الصاعقة بتختار أطول حاجة؟", int(H * 0.80), t, 1.5, 46, accent=ELEC + (255,))
    return out_rgb(base)


SCENES = [(sc_hook, 3.6), (sc_calm, 3.0), (sc_danger, 3.0), (sc_myth, 3.3),
          (sc_reveal, 4.6), (sc_physics, 3.8), (sc_useful, 4.4), (sc_outro, 3.6)]
CF = 6

GRADE = ("[0:v]tmix=frames=2,eq=contrast=1.05:saturation=1.07,unsharp=5:5:0.4,format=gbrp,split[a][b];"
         "[b]gblur=sigma=20,curves=all='0/0 0.74/0 1/1'[bl];[a][bl]blend=all_mode=screen:all_opacity=0.30,"
         "noise=alls=5:allf=t+u,vignette=PI/5.5,scale=out_color_matrix=bt709,format=yuv420p[v]")


def render(out):
    total = sum(d for _, d in SCENES) - CF / FPS * (len(SCENES) - 1)
    aud = (["-stream_loop", "-1", "-i", MUSIC] if os.path.exists(MUSIC) else [])
    af = (f";[1:a]loudnorm=I=-15:TP=-1.5:LRA=11,afade=t=in:st=0:d=1,"
          f"afade=t=out:st={max(0, total - 1.4):.2f}:d=1.4[a]") if aud else ""
    maps = ["-map", "[v]"] + (["-map", "[a]", "-c:a", "aac", "-b:a", "192k"] if aud else [])
    cmd = (["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + aud +
           ["-filter_complex", GRADE + af] + maps +
           ["-t", f"{total:.2f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart", out])
    print("[mg] total ≈ %.1fs -> %s" % (total, out))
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
        for frac in ((0.35, 0.75) if which else (0.6,)):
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
