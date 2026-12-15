# -*- coding: utf-8 -*-
"""Physics of Danger daily short J11 (9:16 short of film J11): someone is choking in front of you.
Coughing or talking means air still passes: let him cough. No cough, no voice, no breath: the bite closes the airway,
but the lungs still hold plenty of air. Pushing the muscle under the lungs (the diaphragm) up fast squeezes that air,
which bursts out like a cork and pushes the bite out. Call the ambulance (123) or have someone call; stand behind him,
bend him forward, five blows between the shoulder blades; then the fist above the navel, below the ribs, pull in and
up fast, five times; alone: thrust your belly on the back of a chair (Red Cross / AHA adult choking first aid).
The pictures replay the film's own J11 shots (rig, poses, x-ray), reframed for 9:16, without the film's captions.
    python fisabil/cine/shorts/s11_choking.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon_j11 as J

SCRIPT = os.path.join(HERE, "films", "shorts", "S11_choking.md")
PRE = "FS-P011"; SECTION = {3, 6, 10}

# my shot -> (film shot, zoom override, centre override)
MAP = {0: (0, 1.05, (900, 700)), 1: (1, None, None), 2: (2, 1.3, (900, 690)), 3: (6, 1.2, (920, 690)), 4: (9, 1.25, (CX, 640)),
       6: (17, 0.95, (930, 720)), 7: (19, None, None), 8: (22, None, None), 9: (25, None, None)}


def replay(c, fi, u, d, t, zoom=None, centre=None):
    """Draw film J11 shot fi with its captions/labels off, reframed for 9:16."""
    saved = (J.cap, J.tx, J.cam)
    J.cap = lambda *a, **k: None
    J.tx = lambda *a, **k: None
    def cam9(cc, z, px=None, py=None, shake=0.0, t=0.0):
        cx, cy = centre if centre else (px, py)
        cam(cc, zoom if zoom else z, cx, cy, shake=shake, t=t)
    J.cam = cam9
    try: J.shot(c, fi, u, d, t)
    finally: J.cap, J.tx, J.cam = saved


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 5:                                   # push the muscle under the lungs up fast: the air bursts out like a cork
        h = 0.5 * d
        if u < h: replay(c, 14, u * 1.6, h * 1.6, t, 1.25, (CX, 640))
        else: replay(c, 15, (u - h) * 1.4 + 0.6, h * 1.4, t, 1.05, (CX + 60, 520))
    elif i in MAP:
        fi, z, ce = MAP[i]
        replay(c, fi, u, d, t, z, ce)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بتاكلوا… وفجأة سكت", 0.0, px=100)
    elif i == 1: C("إيده على رقبته… ووشه بيحمر", 0.0, color=RED, px=88)
    elif i == 2: C("ومش طالع منه ولا صوت", 0.0, color=RED, px=96)
    elif i == 3: C("بيكح؟ سيبه يكح", 0.0, color=GREEN, px=104)
    elif i == 4: C("مش بيكح؟ اللقمة قافلة الطريق", 0.0, color=RED, px=84)
    elif i == 5: C("زق لفوق بسرعة… زي فلينة إزازة", 0.0, color=YEL, px=82)
    elif i == 6: step(c, u, 1); C("اطلب الإسعاف… أو خلي حد يطلبه", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("خمس ضربات بين لوحين كتفه", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("فوق سرته… لجوه ولفوق، خمس مرات", 0.3, color=GREEN, px=76)
    elif i == 9: C("لوحدك؟ اسند بطنك على ضهر كرسي", 0.0, color=CYAN, px=80)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.4), "drop", 0.05), (when(5, 0.6), "boom", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s11", cfg=cfg)
