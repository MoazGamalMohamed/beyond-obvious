# -*- coding: utf-8 -*-
"""Generate the 3D-cartoon hero stills for «فيزياء الخطر» with Pollinations.ai — FREE, no key, no quota, permissive,
and reachable from the container (unlike the HF FLUX Space, which is content-filtered + ~1 gen/day/IP).

Every beat is a full-frame render of the SAME cute cartoon-car character (CHAR, fixed seed family) so the piece
reads as one world. The small bottom-right "pollinations.ai" badge sits in a dark corner we letterbox + scrim over;
we also paint a feathered dark patch over it, so the output carries no watermark. Default model = turbo (the free,
reliable tier). scene_cage.png (the committed cage hero) is the reveal and is not regenerated here.

    python fisabil/cine/poll_gen.py            # any missing still
    python fisabil/cine/poll_gen.py --force    # regenerate all
"""
import os, sys, time, io, urllib.parse, urllib.request
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "stills_cartoon")
W, H = 1080, 1920
BASE = "https://image.pollinations.ai/prompt/"
MODEL = os.environ.get("POLL_MODEL", "turbo")

CHAR = ("cute adorable 3D cartoon car character, Pixar Cars movie style, big round glowing cartoon eyes on the "
        "windshield, chrome grille smile, glossy magenta and silver rounded bubbly body")

BEATS = [
    ("strike",  CHAR + ", on a dark wet road at night, a huge bright glowing blue cartoon lightning bolt in the "
                "stormy sky above, dramatic cinematic, neon reflections, octane render", 42),
    ("calm",    "wide establishing shot of one small cute happy 3D cartoon car, Pixar Cars style, glossy magenta "
                "body, parked alone on an empty wet road at night, warm glowing headlights, heavy rain, distant "
                "blurred blue city lights, moody cinematic, octane render, full car small in frame", 54),
    ("tyre",    "macro photograph of a single glossy black rubber car tyre and shiny alloy wheel rim on wet "
                "reflective asphalt at night, rain droplets, dramatic blue neon rim light, cinematic, deep dark "
                "background, no car body", 7),
    ("charge",  CHAR + ", side view, glowing blue electric energy and sparks flowing all around the outside of its "
                "shiny metal body, the car calm, dark background, science cinematic, octane render", 42),
    ("safe",    CHAR + ", the whole car clearly visible and happy on a wet road in a rainy night, a thin glowing "
                "blue neon outline aura around the car, sparkles, cinematic hero shot, octane render", 31),
    ("driveoff",CHAR + ", rear view from behind, driving away down a wet shiny road into the rainy night, two bright "
                "glowing red tail lights, headlight beams ahead, storm clearing, cinematic wide shot", 19),
]


def _cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def _dewatermark(im):
    """Hide the bottom-right pollinations badge with a FULL-WIDTH band copied from just above (no side seam),
    darkened + feathered at the top so it blends into the dark lower edge."""
    w, h = im.size
    by0 = int(h * 0.925); bh = h - by0
    above = im.crop((0, by0 - bh, w, by0)).filter(ImageFilter.GaussianBlur(14))     # full-width block just above
    patch = Image.fromarray(np.clip(np.asarray(above, np.float32) * 0.8, 0, 255).astype(np.uint8))
    mm = np.full((bh, w), 255, np.uint8); mm[:bh // 2] = (np.linspace(0, 255, bh // 2)[:, None]).astype(np.uint8)
    im.paste(patch, (0, by0), Image.fromarray(mm))
    return im


def _fetch(prompt, seed, tries=5):
    url = BASE + urllib.parse.quote(prompt) + f"?width=768&height=1344&nologo=true&model={MODEL}&seed={seed}"
    last = ""
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "cine-generator"})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            im = Image.open(io.BytesIO(data)).convert("RGB")
            if im.width >= 256 and im.height >= 256:
                return im
            last = "tiny image %s" % (im.size,)
        except Exception as e:
            last = repr(e)[:120]
        wait = 6 * (k + 1)
        print("   retry %d (%s) wait %ds" % (k + 1, last, wait)); time.sleep(wait)
    raise RuntimeError("pollinations failed: " + last)


def main(force=False):
    os.makedirs(OUT, exist_ok=True)
    for sid, prompt, seed in BEATS:
        dst = os.path.join(OUT, sid + ".jpg")
        if os.path.exists(dst) and not force:
            print("[poll] keep", sid); continue
        print("[poll] gen", sid)
        im = _fetch(prompt, seed)
        im = _cover(_dewatermark(im), W, H)
        im.save(dst, quality=94)
        print("[poll] %-9s -> %s %s" % (sid, dst, im.size))


if __name__ == "__main__":
    main("--force" in sys.argv)
