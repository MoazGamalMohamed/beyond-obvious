# -*- coding: utf-8 -*-
"""v4 character-driven TENSION story stills for «فيزياء الخطر» — a SERIOUS, locked, reusable main character.

Reference = @physicsofdanger (serious, cinematic 3D, stakes scenario). The character is an adult everyman (not a
cute kid — the kid + jokey captions read as comedy) rendered semi-realistic/cinematic, kept consistent by an
identical description + a fixed seed so he can recur across the whole line. Beats follow the tension arc:
calm → scared → STRIKE → (brace reuses scared) → relief → safe → the cage. VO added later via the locked gate.

    python fisabil/cine/poll_story.py            # any missing still
    python fisabil/cine/poll_story.py --force
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import poll_gen as PG

OUT = os.path.join(HERE, "stills_story")

# The LOCKED character — identical wording everywhere so he stays the same man shot to shot (reusable mascot).
HERO = ("the same man, early 30s, short black hair, light stubble beard, wearing a dark grey zip jacket, "
        "semi-realistic 3D cinematic render, filmic lighting")
CSEED = 77

BEATS = [
    ("calm",   "cinematic interior car shot at night, " + HERO + ", driving with both hands on the wheel, tense "
               "serious worried expression, heavy rain on the windshield, distant lightning, moody blue, "
               "dramatic", CSEED),
    ("scared", "cinematic close-up, " + HERO + ", frightened tense expression looking up, a blue-white lightning "
               "flash lighting his face, rain running down the car window behind him, dramatic, dark", CSEED),
    ("relief", "cinematic close shot, " + HERO + ", inside the car exhaling with relief, unharmed, eyes calm, "
               "serious relieved expression, warm cabin light, soft rain on the windows", CSEED),
    ("safe",   "cinematic shot, " + HERO + ", inside his car composed and safe, calm serious expression, both "
               "hands resting on the wheel, rain on the windows at night, filmic", CSEED),
    ("strike", "exterior wide cinematic shot, a car on a dark wet road at night, a powerful blue-white lightning "
               "bolt striking down onto the car, bright flash, electric arcs, dramatic stormy sky, semi-realistic "
               "3D render, octane", 42),
    ("cage",   "exterior night shot of a car on a wet reflective road, glowing blue electric energy flowing all "
               "around the OUTSIDE of its metal body, dark stormy background, semi-realistic 3D cinematic render", 42),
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
            time.sleep(8)
        first = False
        print("[story] gen", sid)
        im = PG._cover(PG._dewatermark(PG._fetch(prompt, seed)), PG.W, PG.H)
        im.save(dst, quality=94)
        print("[story] %-7s -> %s %s" % (sid, dst, im.size))


if __name__ == "__main__":
    main("--force" in sys.argv)
