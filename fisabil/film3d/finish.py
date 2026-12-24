"""python3 finish.py SCENE.py TIMELINE.json FRAMES_DIR SOUND.wav OUT.mp4 [--at t1,t2 (stills only, next to OUT)]
Captions (current word in yellow), depth gauge, height marker and source tags on the rendered frames, then one encode."""
import glob
import importlib.util
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "howpuzzle", "fonts", "Lalezar-Regular.ttf")
FPS, W, H = 24, 1920, 1080
SPELL = {"المصفاه": "المصفاة", "سمكه": "سمكة", "الصياده": "الصيادة", "السفينه": "السفينة", "النجاره": "النجارة", "الميته": "الميتة", "كثيره": "كثيرة", "مضيئه": "مضيئة", "دجاجه": "دجاجة", "خياره": "خيارة", "النافذه": "النافذة", "لعبه": "لعبة", "سميكه": "سميكة", "سليمه": "سليمة", "الغواصه": "الغواصة", "البدايه": "البداية", "زجاجه": "زجاجة", "القضيه": "القضية", "نقطه": "نقطة", "ذره": "ذرة", "المره": "المرة", "الصغيره": "الصغيرة", "درجه": "درجة", "المدينه": "المدينة", "الحراره": "الحرارة", "خياطه": "خياطة", "حفله": "حفلة", "زراعه": "زراعة", "الرائحه": "الرائحة", "معده": "معدة", "فارغه": "فارغة", "بارده": "باردة", "بريئه": "بريئة", "قطره": "قطرة", "طاقه": "طاقة", "اليابسه": "اليابسة", "مفتوحه": "مفتوحة", "النقطه": "النقطة", "التاليه": "التالية", "الخوذه": "الخوذة", "الأدله": "الأدلة", "مدينه": "مدينة", "المزرعه": "المزرعة", "لحيه": "لحية", "ملآنه": "ملآنة", "اللطيفه": "اللطيفة"}       # the voice text has the pausal form; the screen has the spelling
# words whose last ه is a real "his / him" although a fatha stands before it (they keep the ه)
HIS = set("""أقماره أنقذه باعه تنفعه غرفته وظفه سيارته زرعه يشتمونه أولاده منقاره طريقه مكانه كلامه محركه حقيبته عنوانه أبيعه أجمله فريسته نحوه يريدونه يصنعونه مظلته قوته وسخنه يسمعونه أكلمه عروسه وراءه بعضه حبسه حوله سيره قبله قلبه نصوره أمامه زوجته عنده أحزنه طقسه عدوه ينتظرونه صوته ألطفه أصافحه ألوانه أنفاسه بطاريته بعده بيته تركه تطرده تغضبه تحته حدوده ذقته رسمه سيكره شعره غيره فوقه قهوته كسره لنعرفه له
لونه مثله نصلحه نفسه قشرته أعاده أغلقه جوربه خلفه معه وأخذه وجدته وحده وضعه يتركه بطاقته أمامه كله اسمه بطنه خصومه لأحاربه ليأكله معدته""".split())
F = {}


def spell(tok, show, before=""):
    """the voice text has the pausal form (دَرَجَهْ), the screen has the spelling (درجة)"""
    p = re.sub("[^\u0621-\u063a\u0641-\u064a]", "", tok)
    if show in SPELL and not re.search("[\u064f\u0650]\u0647", tok):
        return SPELL[show]
    if not p.endswith("ه") or show.rstrip("؟!") != p:
        return show
    fem = re.search("\u064e\u0651?\u0647\u0652?$", re.sub("[؟!.،…:]+$", "", tok)) or p.lstrip("و") in ("الحياه", "المرآه", "مقلاه", "المقلاه", "سلحفاه", "نجاه", "النجاه", "مصفاه", "حياه")
    if p == "شعره" and before.startswith("مِن"):
        return show.replace("شعره", "شعرة")
    return show.replace(p, p[:-1] + "ة") if fem and p not in HIS else show




def font(s):
    return F.setdefault(s, ImageFont.truetype(FONT, s, layout_engine=ImageFont.Layout.RAQM))


def text(im, xy, s, size, fill, stroke=0, anchor="mm", alpha=255):
    d = ImageDraw.Draw(im)
    d.text(xy, s, font=font(size), fill=(*fill, alpha), anchor=anchor, stroke_width=stroke, stroke_fill=(6, 12, 20, alpha),
           direction="rtl" if any("\u0600" <= c <= "\u06ff" for c in s) else "ltr")


def phrases(lines):
    out = []
    for ln in lines:
        cur = []
        toks = [t for t in ln["tts"].split()]
        for k, w in enumerate(ln["words"]):
            w["who"] = ln.get("who")
            w["show"] = spell(toks[k], w["show"], toks[k - 1] if k else "") if k < len(toks) else SPELL.get(w["show"], w["show"])
            if k < len(toks) and toks[k][-1] in "؟!" and w["show"][-1] not in "؟!":
                w["show"] += toks[k][-1]                    # a question on screen carries its question mark
            cur.append(w)
            if (k < len(toks) and toks[k][-1] in "،.!؟…") or k == len(ln["words"]) - 1:
                n = math.ceil(len(cur) / 5)                 # long phrase: equal parts, never one word left alone
                q = [len(cur) * i // n for i in range(n + 1)]
                out += [cur[i:j] for i, j in zip(q, q[1:])]
                cur = []
    for a, b in zip(out, out[1:]):
        a[-1]["end"] = min(b[0]["t0"] - .04, a[-1]["t1"] + .45)
    out[-1][-1]["end"] = out[-1][-1]["t1"] + .3
    return out


def caption(ws, k, tint=(255, 255, 255)):
    im = Image.new("RGBA", (W, 170), (0, 0, 0, 0))
    f, gap = font(84), 26
    wd = [f.getlength(w["show"], direction="rtl") for w in ws]
    x = (W + sum(wd) + gap * (len(ws) - 1)) / 2
    for i, w in enumerate(ws):
        text(im, (x - wd[i] / 2, 85), w["show"], 84, (255, 214, 40) if i == k else tint, 7)
        x -= wd[i] + gap
    return im


def main():
    a = sys.argv[1:]
    sp = importlib.util.spec_from_file_location("sc", a[0])
    sc = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(sc)
    L = json.load(open(a[1], encoding="utf-8"))["lines"]
    P = phrases(L)
    fr = sorted(glob.glob(a[2] + "/c_*.png"))
    only = {int(float(x) * FPS) for x in a[6].split(",")} if "--at" in a else None
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot((xx - W / 2) / W, (yy - H / 2) / H)
    v = (np.clip((r - .42) / .4, 0, 1) ** 1.5 * 80).astype(np.uint8)
    vig = Image.merge("RGBA", (Image.new("L", (W, H)),) * 3 + (Image.fromarray(v),))
    enc = None if only else subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", a[3],
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
         "-movflags", "+faststart", a[4]], stdin=subprocess.PIPE)
    cache = (None, None)
    for p in fr:
        f = int(os.path.basename(p)[2:7])
        if only and f not in only:
            continue
        t = f / FPS
        im = Image.open(p).convert("RGBA")
        if im.size != (W, H):
            im = im.resize((W, H), Image.LANCZOS)
        im.alpha_composite(vig)
        d = json.load(open(f"{a[2]}/k_{f:05d}.json"))
        if d.get("fade"):
            im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), d["fade"])
        if d.get("gap"):
            g, x = d["gap"], W * d["sur"][0] + 330
            y0, y1 = H * d["sur"][1], H * d["top"][1]
            o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            q, al = ImageDraw.Draw(o), int(255 * g)
            q.line([(W * d["top"][0] + 20, y1), (x + 40, y1)], fill=(255, 255, 255, int(150 * g)), width=4)
            for y, s in ((y0, 1), (y1, -1)):
                q.polygon([(x, y), (x - 17, y + 30 * s), (x + 17, y + 30 * s)], fill=(255, 214, 40, al))
            q.line([(x, y0 + 26), (x, y1 - 26)], fill=(255, 214, 40, al), width=9)
            text(o, (x + 40, (y0 + y1) / 2), "أكثر من 2000 متر", 78, (255, 214, 40), 7, "lm", al)
            im.alpha_composite(o)
        if "depth" in d:
            o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            q = ImageDraw.Draw(o)
            q.rounded_rectangle((W - 470, 90, W - 90, 230), 30, fill=(4, 16, 28, 165), outline=(255, 255, 255, 200), width=4)
            n = int(round(d["depth"] / 10) * 10)
            text(o, (W - 280, 160), f"{n} " + ("أمتار" if n == 10 else "متر"), 84, (255, 214, 40) if n >= 1000 else (255, 255, 255))
            im.alpha_composite(o)
        if d.get("title"):
            o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            text(o, (W / 2, H / 2), sc.TITLE, 230, (255, 214, 40), 0, "mm", int(255 * d["title"]))
            im.alpha_composite(o)
        for i, j, s in sc.SOURCES:
            if L[i]["t0"] + .3 <= t <= L[j]["t1"]:
                text(im, (60, H - 46), s, 34, (215, 230, 240), 3, "lm")
                text(im, (60 + font(34).getlength(s) + 14, H - 46), "المصدر:", 34, (215, 230, 240), 3, "lm")
        for ws in P:
            if ws[0]["t0"] - .04 <= t < ws[-1]["end"]:
                k = max(i for i, w in enumerate(ws) if w["t0"] - .05 <= t)
                if cache[0] != (id(ws), k):
                    cache = ((id(ws), k), caption(ws, k, (120, 240, 232) if ws[0].get("who") == "B" else (255, 255, 255)))
                im.alpha_composite(cache[1], (0, H - 250))
        im = im.convert("RGB")
        if only:
            im.save(f"{os.path.splitext(a[4])[0]}_{f:05d}.jpg", quality=90)
        else:
            enc.stdin.write(im.tobytes())
    if enc:
        enc.stdin.close()
        sys.exit(enc.wait())


main()
