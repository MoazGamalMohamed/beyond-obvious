# -*- coding: utf-8 -*-
"""v3 character-driven TENSION story stills for «فيزياء الخطر» (lightning / Faraday cage), via Pollinations.ai
(free, no key, no quota, in-container). Reference = @physicsofdanger: a stakes scenario with a CHARACTER inside the
car and the lightning striking them — not an empty car with captions. Beats follow a tension arc:
calm → scared → STRIKE → brace → relief/safe → the cage.  VO added later through the locked voice gate.

    python fisabil/cine/poll_story.py            # any missing still
    python fisabil/cine/poll_story.py --force
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import poll_gen as PG

OUT = os.path.join(HERE, "stills_story")

MAN = "a cute friendly 3D cartoon man character, Pixar animation style, simple rounded face, short hair"

# sid, prompt, seed
BEATS = [
    ("calm",   "interior shot from the passenger seat, " + MAN + " driving a car at night in heavy rain, both hands "
               "on the steering wheel, slightly worried, soft blue lightning flashing far away through the wet "
               "windshield, warm dashboard glow, cinematic, octane render", 42),
    ("scared", "close-up of " + MAN + " face inside a car at night, wide scared nervous eyes, a bright blue-white "
               "lightning flash lighting his face, rain running down the window behind him, cinematic, dramatic", 42),
    ("strike", "exterior wide cinematic shot, a cute cartoon car on a dark wet road at night, a huge brilliant "
               "blue-white lightning bolt striking down onto the car roof, bright flash, electric sparks, dramatic "
               "stormy sky, octane render, Pixar style", 42),
    ("relief", MAN + " with short dark hair driving, inside his car slowly opening his eyes, relieved and safe, "
               "calm faint smile, warm cabin light, soft rain on the windows, cinematic, Pixar style, octane render", 42),
    ("safe",   MAN + " with short dark hair sitting calm and safe inside his car during a storm, gentle reassuring "
               "smile, warm interior light, both hands on the wheel, rain on the windows, cinematic, Pixar style", 42),
    ("cage",   "exterior night shot of a cute cartoon car on a wet road, glowing blue electric energy and sparks "
               "racing all around the OUTSIDE of its metal body, the driver safe and visible inside through the "
               "window, dark stormy background, cinematic, Pixar style, octane render", 42),
]


def main(force=False):
    import time
    os.makedirs(OUT, exist_ok=True)
    first = True
    for sid, prompt, seed in BEATS:
        dst = os.path.join(OUT, sid + ".jpg")
        if os.path.exists(dst) and not force:
            print("[story] keep", sid); continue
        if not first:
            time.sleep(8)                       # space requests so Pollinations doesn't 402-rate-limit
        first = False
        print("[story] gen", sid)
        im = PG._cover(PG._dewatermark(PG._fetch(prompt, seed)), PG.W, PG.H)
        im.save(dst, quality=94)
        print("[story] %-7s -> %s %s" % (sid, dst, im.size))


if __name__ == "__main__":
    main("--force" in sys.argv)
