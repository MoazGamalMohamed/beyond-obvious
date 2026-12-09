# -*- coding: utf-8 -*-
"""Generate the cinematic stills for the look-test with FLUX.1-schnell (Apache-2.0, commercial-safe, no watermark),
free, via the public Hugging Face Space. Saves stills/<sid>.jpg cover-fit to the short frame. Re-run to refresh.

    python fisabil/cine/gen_flux.py            # all photo beats missing a still
    python fisabil/cine/gen_flux.py --force    # regenerate every photo beat
"""
import os, sys, time, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cine_sample as CS

STILLS = os.path.join(HERE, "stills")
GW, GH = 768, 1344                      # 9:16 generation size (schnell is fast at 4 steps)


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def main(force=False):
    from gradio_client import Client
    os.makedirs(STILLS, exist_ok=True)
    c = Client(CS.FLUX_SPACE, verbose=False)
    for b in CS.BEATS:
        if b["kind"] != "photo":
            continue
        out = os.path.join(STILLS, b["sid"] + ".jpg")
        if os.path.exists(out) and not force:
            print("[flux] keep", b["sid"]); continue
        ok = False
        for attempt in range(4):
            try:
                r = c.predict(prompt=b["flux"], seed=b.get("seed", 0), randomize_seed=False,
                              width=GW, height=GH, num_inference_steps=4, api_name="/infer")
                img = r[0]
                src = img["path"] if isinstance(img, dict) else img
                if isinstance(img, dict) and not (src and os.path.exists(str(src))) and img.get("url"):
                    import requests
                    tmp = os.path.join("/tmp", b["sid"] + "_dl")
                    open(tmp, "wb").write(requests.get(img["url"], timeout=90).content); src = tmp
                im = Image.open(src).convert("RGB")
                cover(im, CS.W, CS.H).save(out, quality=94)
                print("[flux] %-14s -> %s %s" % (b["sid"], out, Image.open(out).size)); ok = True; break
            except Exception as e:
                wait = 12 * (attempt + 1)
                print("[flux] %s attempt %d failed: %s -> wait %ds" % (b["sid"], attempt + 1, repr(e)[:120], wait))
                time.sleep(wait)
        if not ok:
            print("[flux] !! GAVE UP on", b["sid"])


if __name__ == "__main__":
    main("--force" in sys.argv)
