"""One review video for a whole batch of voiced episodes, so moaz can hear a week in one sitting and name any word by
episode and line:

    python -I fs_review_reel.py OUT.mp4 "BATCH TITLE" CODE=TAKESDIR[@air label][#2,7] [CODE=TAKESDIR[@label] ...]
    #2,7 = play only those lines (counted from 1), e.g. the lines fixed since the last review

TAKESDIR holds the final takes of one episode (L00.wav + L00.json ...; the json carries the line text). Every line is
played as voiced, with the same pause after it as the release package (0.45 s after . ? !, else 0.3 s); while it plays
the screen shows the episode code, «سطر N من M», the line text and the air date. A 1.5 s title card opens each episode.
The audio is loudness-matched to -16 LUFS once at the end (no other processing), so it is what will air.
"""
import os, sys, json, glob, subprocess, tempfile
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "assets", "fonts", "Tajawal-Bold.ttf")
W, H, SR = 1280, 720, 24000
BG, FG, DIM, ACC = (16, 20, 24), (245, 245, 240), (150, 160, 170), (255, 196, 64)


def font(px):
    return ImageFont.truetype(FONT, px, layout_engine=ImageFont.Layout.RAQM)


def rtl(d, xy, text, f, fill, anchor="ra"):
    d.text(xy, text, font=f, fill=fill, anchor=anchor, direction="rtl", language="ar")


def wrap(text, f, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t, direction="rtl", language="ar") <= width or not cur:
            cur = t
        else:
            out.append(cur); cur = w
    return out + ([cur] if cur else [])


def clean(t):
    """drop emoji and other symbols the Arabic font has no glyph for (they would print as boxes)"""
    return "".join(ch for ch in t if ord(ch) < 0x2000 or ch in "…«»—–" or 0xFB50 <= ord(ch) <= 0xFEFF).strip()


def card(path, code, head, body, foot, big=False):
    body = clean(body)
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((60, 50), code, font=font(46), fill=ACC, anchor="la")
    if head:
        rtl(d, (W - 60, 50), head, font(46), DIM)
    f = font(76 if big else 60)
    ls = wrap(body, f, W - 160)
    lh = (96 if big else 80); y = H // 2 - lh * len(ls) // 2
    for l in ls:
        rtl(d, (W // 2, y), l, f, FG, anchor="ma"); y += lh
    if foot:
        rtl(d, (W // 2, H - 80), foot, font(36), DIM, anchor="ma")
    im.save(path)


def main():
    out, title, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
    tmp = tempfile.mkdtemp(prefix="reel_")
    audio, segs = [], []          # segs: (png, seconds)
    n = 0
    p = os.path.join(tmp, "c%04d.png" % n); card(p, "", "", title, "", big=True); n += 1
    audio.append(np.zeros(int(2.0 * SR), np.float32)); segs.append((p, 2.0, title))
    for s in specs:
        code, rest = s.split("=", 1)
        rest, _, sel = rest.partition("#")
        d, _, air = rest.partition("@")
        js = sorted(glob.glob(os.path.join(d, "L??.json")))
        keep = {int(v) - 1 for v in sel.split(",") if v.strip()} if sel else set(range(len(js)))
        if not js:
            print(code, "no takes in", d); continue
        first = json.load(open(js[0]))["text"]
        try:                                          # the episode title from its script, else its first line
            import re
            src = open(os.path.join(HERE, "eps", code.replace("-", "_") + ".py"), encoding="utf-8").read()
            first = re.search(r'title="([^"]+)"', src).group(1)
        except Exception:
            pass
        foot = "عدد السطور: %d" % len(js) if not sel else "السطور المصلحة: " + "، ".join(str(k + 1) for k in sorted(keep))
        p = os.path.join(tmp, "c%04d.png" % n); card(p, code, air, first, foot, big=True); n += 1
        audio.append(np.zeros(int(1.5 * SR), np.float32)); segs.append((p, 1.5, "%s  %s" % (code, air)))
        for k, j in enumerate(js):
            if k not in keep:
                continue
            x = json.load(open(j)); a, sr = sf.read(j[:-5] + ".wav", dtype="float32")
            if a.ndim > 1: a = a.mean(1)
            if sr != SR:
                import soxr; a = soxr.resample(a, sr, SR).astype(np.float32)
            gap = 0.45 if x["text"].rstrip().endswith(("؟", ".", "!", "?")) else 0.3
            a = np.concatenate([a, np.zeros(int(gap * SR), np.float32)])
            p = os.path.join(tmp, "c%04d.png" % n)
            card(p, code, "سطر %d من %d" % (k + 1, len(js)), x["text"], air); n += 1
            audio.append(a); segs.append((p, len(a) / SR, "   %s سطر %d  %s" % (code, k + 1, x["text"])))
    y = np.concatenate(audio)
    wav = os.path.join(tmp, "a.wav"); sf.write(wav, y, SR)
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        for p, t, _ in segs:
            f.write("file '%s'\nduration %.4f\n" % (p, t))
        f.write("file '%s'\n" % segs[-1][0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-vf", "fps=10,format=yuv420p", "-c:v", "libx264", "-tune", "stillimage", "-crf", "30",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "96k", "-ac", "1",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    idx = out.rsplit(".", 1)[0] + "_index.txt"
    t = 0.0
    with open(idx, "w") as f:
        for p, s, lab in segs:
            f.write("%d:%02d  %s\n" % (int(t // 60), int(t % 60), lab)); t += s
    print("reel", out, "%.1f min" % (len(y) / SR / 60), "%d cards" % len(segs))


if __name__ == "__main__":
    main()
