"""lab_engine.py - Fi Sabil line 5 «طازة من المعمل» (fresh from the lab).

Bright daylight pop look: cream grid paper, four loud colours, thick ink
outlines, sticker pops, stamp slams, self-drawing charts.

A per-episode spec module provides:
  LINES  = [(caption_or_None, est_seconds), ...]   one entry per narration line
  SCENES = [fn(c, t, d), ...]                      one scene per line (t = local time, d = line duration)
  META   = {"code", "theme", "lead", "music", "music_start"}
Render: python lNNN_spec.py sheet OUT.png | frame T OUT.png | render OUT.mp4 [voice_dir]
"""
import math, os, subprocess, sys, functools, json
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("LAB_FONTS", os.path.join(HERE, "fonts"))

# ---------------------------------------------------------------- palette
def rgb(h, a=255):
    h = h.lstrip("#")
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(a))

PAPER, GRIDC = "#FFF6E5", "#EADCC2"
TOMATO, LEMON, MINT, GRAPE = "#FF5A45", "#FFD23F", "#2EC4B6", "#7B4FD6"
INK, WHITE, ASPHALT, GREY = "#1E1A2E", "#FFFFFF", "#4A4658", "#CFC6B8"
LEAD = {"sat": LEMON, "sun": TOMATO, "mon": MINT, "tue": TOMATO,
        "wed": GRAPE, "thu": TOMATO, "fri": GRAPE}

def paint(col, a=255, stroke=0, aa=True):
    p = skia.Paint(AntiAlias=aa, Color=rgb(col, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    return p

OUT = 9  # outline width

# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lin(t, t0, t1): return clamp((t - t0) / max(1e-6, t1 - t0))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x, s=1.9):
    x = clamp(x)
    if x <= 0: return 0.0
    x -= 1
    return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, x): return a + (b - a) * x

# ---------------------------------------------------------------- shapes
def blob(c, fn, col, a=255, outline=True, ow=OUT):
    """fn(c, paint) draws a shape; fill then ink outline."""
    fn(c, paint(col, a))
    if outline:
        fn(c, paint(INK, a, stroke=ow))

def rrect(c, x, y, w, h, r, col, a=255, outline=True, ow=OUT):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    blob(c, lambda cc, p: cc.drawRRect(rr, p), col, a, outline, ow)

def circle(c, x, y, r, col, a=255, outline=True, ow=OUT):
    blob(c, lambda cc, p: cc.drawCircle(x, y, r, p), col, a, outline, ow)

def poly(c, pts, col, a=255, outline=True, ow=OUT):
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    path.close()
    blob(c, lambda cc, p: cc.drawPath(path, p), col, a, outline, ow)

def line(c, x0, y0, x1, y1, col=INK, w=OUT, a=255):
    c.drawLine(x0, y0, x1, y1, paint(col, a, stroke=w))

def shadow(c, x, y, w, h, a=40):
    c.drawOval(skia.Rect.MakeXYWH(x, y, w, h), paint(INK, a))

# ---------------------------------------------------------------- Arabic text (Pillow + raqm -> skia image)
@functools.lru_cache(maxsize=512)
def _txt_img(s, size, col, weight, stroke, scol, maxw):
    s = s.replace("\u066b", ".")  # Arabic decimal sign has no glyph in Tajawal
    font = ImageFont.truetype(os.path.join(FONTS, f"Tajawal-{weight}.ttf"), size,
                              layout_engine=ImageFont.Layout.RAQM)
    dirn = "rtl" if any("\u0600" <= ch <= "\u06ff" for ch in s) else "ltr"
    lines = wrap(s, font, maxw, stroke, dirn) if maxw else [s]
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    boxes = [tmp.textbbox((0, 0), ln, font=font, direction=dirn, stroke_width=stroke) for ln in lines]
    asc, desc = font.getmetrics()
    lh = int(size * 1.3)
    top = min(b[1] for b in boxes)
    bot = max(b[3] for b in boxes)
    pad = 10 + stroke
    wmax = max(b[2] - b[0] for b in boxes) + 2 * pad
    hgt = (len(lines) - 1) * lh + (bot - top) + 2 * pad
    img = Image.new("RGBA", (wmax, hgt), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, (ln, b) in enumerate(zip(lines, boxes)):
        x = (wmax - (b[2] - b[0])) / 2 - b[0]
        d.text((x, i * lh + pad - top), ln, font=font, fill=col, direction=dirn,
               stroke_width=stroke, stroke_fill=scol)
    arr = np.ascontiguousarray(np.asarray(img))
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)

def wrap(s, font, maxw, stroke, dirn="rtl"):
    words, out, cur = s.split(" "), [], ""
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    for w_ in words:
        cand = (cur + " " + w_).strip()
        b = tmp.textbbox((0, 0), cand, font=font, direction=dirn, stroke_width=stroke)
        if b[2] - b[0] > maxw and cur:
            out.append(cur); cur = w_
        else:
            cur = cand
    if cur: out.append(cur)
    return out

def text(c, s, x, y, size=80, col=INK, weight="Black", stroke=0, scol=WHITE,
         a=255, scale=1.0, rot=0.0, maxw=0):
    """Draw Arabic/Latin text centred at (x, y)."""
    img = _txt_img(s, size, col, weight, stroke, scol, maxw)
    c.save()
    c.translate(x, y)
    if rot: c.rotate(rot)
    if scale != 1.0: c.scale(scale, scale)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(a / 255.0)
    c.drawImageRect(img, skia.Rect.MakeXYWH(-img.width() / 2, -img.height() / 2, img.width(), img.height()),
                    skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    return img.width(), img.height()

# ---------------------------------------------------------------- brand furniture
def background(c, lead):
    c.clear(rgb(PAPER))
    gp = paint(GRIDC, 255, stroke=2)
    for x in range(0, W + 1, 60):
        c.drawLine(x, 0, x, H, gp)
    for y in range(0, H + 1, 60):
        c.drawLine(0, y, W, y, gp)
    # coloured margin strip (notebook)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, 16), paint(lead))
    c.drawRect(skia.Rect.MakeXYWH(0, H - 16, W, 16), paint(lead))

def header(c, theme, lead, a=255):
    """Small line pill top-right + day theme top-left."""
    rrect(c, 640, 70, 380, 84, 42, lead, a, ow=6)
    text(c, "طازة من المعمل", 830, 112, 44, WHITE, "Black", a=a)
    rrect(c, 60, 78, 300, 68, 34, WHITE, a, ow=6)
    text(c, theme, 210, 112, 36, INK, "ExtraBold", a=a)

def caption(c, s, t, d, y=1560, size=74, col=INK, box=WHITE, pop=0.35):
    """Caption sticker for a line: pops in with a bounce, never fades in at t<=0 for line 0."""
    if not s: return
    k = 1.0 if t <= 0 else back(lin(t, 0, pop))
    img = _txt_img(s, size, col, "Black", 0, WHITE, 940)
    bw, bh = img.width() + 70, img.height() + 30
    c.save()
    c.translate(W / 2, y)
    c.scale(k, k)
    c.rotate(-1.2)
    rrect(c, -bw / 2 + 10, -bh / 2 + 12, bw, bh, 34, INK, 255, outline=False)
    rrect(c, -bw / 2, -bh / 2, bw, bh, 34, box, 255, ow=7)
    c.drawImage(img, -img.width() / 2, -img.height() / 2 + 6)
    c.restore()

def stamp(c, s, x, y, t, t0, col=TOMATO, size=78, rot=-9, tcol=WHITE):
    """Stamp slams down at t0: big -> normal, slight shake."""
    if t < t0: return
    u = t - t0
    k = lerp(2.3, 1.0, eout(lin(u, 0, 0.22)))
    a = int(255 * clamp(u / 0.08))
    sh = math.sin(u * 60) * 6 * (1 - lin(u, 0.2, 0.45)) if u > 0.2 else 0
    img = _txt_img(s, size, tcol, "Black", 0, WHITE, 0)
    bw, bh = img.width() + 70, img.height() + 34
    c.save()
    c.translate(x + sh, y)
    c.rotate(rot)
    c.scale(k, k)
    rrect(c, -bw / 2, -bh / 2, bw, bh, 22, col, a, ow=8)
    rrect(c, -bw / 2 + 12, -bh / 2 + 12, bw - 24, bh - 24, 14, col, a, outline=True, ow=4)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a / 255.0)
    c.drawImage(img, -img.width() / 2, -img.height() / 2 + 6, skia.SamplingOptions(), p)
    c.restore()

def sticker(c, t, t0, x, y, draw, dur=0.4):
    """Pop an object in with a back-ease scale at t0; draw(c) draws around (0,0)."""
    if t < t0: return
    k = back(lin(t, t0, t0 + dur))
    c.save(); c.translate(x, y); c.scale(k, k); draw(c); c.restore()

def read_time(s, wps=2.6, lead=1.3):
    """Seconds a viewer needs to read a caption on a silent short."""
    if not s: return 0.0
    return lead + len(s.split()) / wps

# ---------------------------------------------------------------- frame + render
class Episode:
    def __init__(self, lines, scenes, meta):
        self.lines, self.scenes, self.meta = lines, scenes, meta
        self.durs = [d for _, d in lines]
        self.voice = None
        self._layout()

    def _layout(self, gap=0.25):
        self.starts, t = [], 0.0
        for d in self.durs:
            self.starts.append(t)
            t += d + gap
        self.total = t + 0.4

    def use_voice(self, vdir):
        """Retime lines to real narration: vdir has CODE_00.wav .. CODE_NN.wav."""
        import wave
        code = self.meta["code"]
        durs = []
        for i in range(len(self.lines)):
            with wave.open(os.path.join(vdir, f"{code}_{i:02d}.wav")) as wf:
                durs.append(wf.getnframes() / wf.getframerate())
        self.durs = [max(d, 2.2) for d in durs]
        self.voice = vdir
        self._layout()

    def which(self, T):
        i = 0
        for k, s in enumerate(self.starts):
            if T >= s: i = k
        return i

    def frame(self, T):
        surf = skia.Surface(W, H)
        c = surf.getCanvas()
        lead = self.meta["lead"]
        background(c, lead)
        i = self.which(T)
        t = T - self.starts[i]
        d = self.durs[i]
        self.scenes[i](c, t, d)
        header(c, self.meta["theme"], lead)
        cap = self.lines[i][0]
        if cap:
            caption(c, cap, t if i else 0.0, d, y=self.meta.get("cap_y", {}).get(i, 1600))
        # quick colour flash on line change (not on line 0)
        if i and t < 0.12:
            c.drawRect(skia.Rect.MakeWH(W, H), paint(WHITE, int(150 * (1 - t / 0.12))))
        return surf.makeImageSnapshot()

    def png(self, T, out):
        self.frame(T).save(out, skia.kPNG)

    def sheet(self, out, n=12):
        ts = [self.starts[min(len(self.starts) - 1, k * len(self.starts) // n)] + 0.0 for k in range(n)]
        ts = [self.starts[i] + min(self.durs[i] * 0.7, self.durs[i] - 0.2) for i in range(len(self.lines))]
        ts = [0.0] + ts
        cols, sc = 4, 0.25
        rows = math.ceil(len(ts) / cols)
        S = Image.new("RGB", (int(W * sc) * cols, int(H * sc) * rows), "white")
        for k, T in enumerate(ts):
            arr = self.frame(T).toarray()[:, :, :3][:, :, ::-1]  # BGRA->RGB
            im = Image.fromarray(np.ascontiguousarray(arr)).resize((int(W * sc), int(H * sc)))
            S.paste(im, ((k % cols) * int(W * sc), (k // cols) * int(H * sc)))
        S.save(out)

    def render(self, out, crf=20):
        n = int(self.total * FPS)
        vid = out + ".v.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                              "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                              "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p", vid],
                             stdin=subprocess.PIPE)
        for f in range(n):
            p.stdin.write(self.frame(f / FPS).toarray().tobytes())
        p.stdin.close(); p.wait()
        self._mux(vid, out)
        os.remove(vid)

    def _mux(self, vid, out):
        m = self.meta
        music = m["music"]
        T = self.total
        # music bed: fade in/out, a lift during the result lines (meta 'lift' = line indexes)
        vol = "0.55"
        if self.voice is None:
            af = (f"[1:a]atrim=start={m.get('music_start',0)}:duration={T},asetpts=PTS-STARTPTS,"
                  f"volume={vol},afade=t=in:d=0.4,afade=t=out:st={T-1.5}:d=1.5,"
                  f"loudnorm=I=-16:TP=-1.5:LRA=11[a]")
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", music,
                   "-filter_complex", af, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                   "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", out]
        else:
            code = m["code"]
            ins, parts = [], []
            for i, s in enumerate(self.starts):
                ins += ["-i", os.path.join(self.voice, f"{code}_{i:02d}.wav")]
                parts.append(f"[{i+2}:a]adelay={int(s*1000)}|{int(s*1000)}[v{i}]")
            k = len(self.starts)
            mix = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(k)) + \
                  f"amix=inputs={k}:normalize=0,asplit[vo1][vo2];" \
                  f"[1:a]atrim=start={m.get('music_start',0)}:duration={T},asetpts=PTS-STARTPTS," \
                  f"volume=0.35,afade=t=in:d=0.4,afade=t=out:st={T-1.5}:d=1.5[mu];" \
                  f"[mu][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[duck];" \
                  f"[duck][vo2]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]"
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", music] + ins + \
                  ["-filter_complex", mix, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                   "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{T}", out]
        subprocess.run(cmd, check=True)

def cli(ep):
    a = sys.argv[1:]
    if not a or a[0] == "sheet":
        ep.sheet(a[1] if len(a) > 1 else "sheet.png")
    elif a[0] == "frame":
        ep.png(float(a[1]), a[2])
    elif a[0] == "render":
        if len(a) > 2: ep.use_voice(a[2])
        ep.render(a[1])
        print(f"{a[1]}: {ep.total:.2f}s")
    elif a[0] == "times":
        print(json.dumps({"starts": ep.starts, "durs": ep.durs, "total": ep.total}))
