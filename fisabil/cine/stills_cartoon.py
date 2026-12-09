# -*- coding: utf-8 -*-
"""The 3D-cartoon hero-still SET for the «فيزياء الخطر» look-test (lightning / Faraday cage).

Every beat is a full-frame FLUX.1-schnell render (Apache-2.0, commercial-safe, NO watermark, free via the
public HF Space) of the SAME cute cartoon-car character, so the piece reads as one animated world instead of a
slide show. The renderer (mg.py) then gives each still depth-parallax + a dynamic camera + a motion-graphics
overlay (kinetic Arabic type, particle electricity, flash cuts). VO is added later, through the locked voice gate.

    python fisabil/cine/stills_cartoon.py            # generate any missing still
    python fisabil/cine/stills_cartoon.py --force    # regenerate the whole set

ZeroGPU is per-IP and free but rate-limited; run this on a fresh runner (GitHub Actions) if the container IP is
spent. scene_cage.jpg is the committed reveal hero (assets_mg/scene_cage.png) and is never regenerated here.
"""
import os, sys, time, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "stills_cartoon")
FLUX_SPACE = "black-forest-labs/FLUX.1-schnell"
GW, GH = 768, 1344

# One character, repeated verbatim, so the car is recognisably the same in every shot.
CHAR = ("a cute friendly 3D cartoon car character, Pixar Cars movie style, glossy chrome and magenta-pink "
        "metallic body, big round expressive glowing headlight eyes, chrome bumper grille smile, smooth clean "
        "render, high detail, octane render, cinematic studio lighting, dramatic rim light")

# sid, prompt, seed.  "cage" is supplied by the committed hero (assets_mg/scene_cage.png), not generated here.
BEATS = [
    ("strike",  CHAR + ", driving on a dark rain-soaked asphalt road at night in a violent thunderstorm, a huge "
                "brilliant white-blue lightning bolt striking down and hitting the car's roof, electric sparks "
                "exploding, dramatic cinematic wide shot, heavy storm clouds, volumetric light, moody dark blue", 7),
    ("calm",    CHAR + ", cozy and calm with a gentle happy smile, safe inside a warm glowing cabin, heavy rain "
                "streaking down the windows, blurred blue stormy night outside, close-up three-quarter portrait, "
                "reassuring hopeful mood, soft warm key light, dark background", 11),
    ("tyre",    "extreme close-up of a glossy black rubber tyre of a cute 3D cartoon car on wet shiny asphalt at "
                "night, rain droplets, dramatic blue neon rim light, cinematic Pixar style, deep dark background, "
                "shallow depth of field", 3),
    ("charge",  CHAR + ", side three-quarter view, glowing cyan electric charge dots and crackling sparks crawling "
                "all along the OUTER metal shell and body panels, the interior calm and dark and untouched, clean "
                "science-explainer look, deep dark background, dramatic lighting", 5),
    ("safe",    CHAR + ", happy and proud hero pose, a glowing translucent cyan protective force-field energy "
                "bubble shield wrapped around the whole car, safe in the middle of a lightning storm, sparkles, "
                "triumphant, dark dramatic cinematic background", 9),
    ("driveoff",CHAR + ", seen from behind driving away down a wet reflective road into the rainy night, bright "
                "glowing red tail lights, headlight beams cutting the dark, storm clearing with a hint of dawn, "
                "cinematic hopeful wide shot, deep perspective", 13),
]


def _save(src, out):
    from PIL import Image
    Image.open(src).convert("RGB").save(out, quality=94)


def main(force=False):
    from gradio_client import Client
    os.makedirs(OUT, exist_ok=True)
    c = Client(FLUX_SPACE, verbose=False)
    for sid, prompt, seed in BEATS:
        dst = os.path.join(OUT, sid + ".jpg")
        if os.path.exists(dst) and not force:
            print("[flux] keep", sid); continue
        ok = False
        for attempt in range(4):
            try:
                r = c.predict(prompt=prompt, seed=seed, randomize_seed=False,
                              width=GW, height=GH, num_inference_steps=4, api_name="/infer")
                img = r[0]
                src = img["path"] if isinstance(img, dict) else img
                if isinstance(img, dict) and not (src and os.path.exists(str(src))) and img.get("url"):
                    import requests
                    src = os.path.join("/tmp", sid + "_dl")
                    open(src, "wb").write(requests.get(img["url"], timeout=90).content)
                _save(src, dst)
                from PIL import Image
                print("[flux] %-9s -> %s %s" % (sid, dst, Image.open(dst).size)); ok = True; break
            except Exception as e:
                wait = 15 * (attempt + 1)
                print("[flux] %s attempt %d: %s -> wait %ds" % (sid, attempt + 1, repr(e)[:110], wait))
                time.sleep(wait)
        if not ok:
            print("[flux] !! GAVE UP on", sid)


if __name__ == "__main__":
    main("--force" in sys.argv)
