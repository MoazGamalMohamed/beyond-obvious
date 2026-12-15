# -*- coding: utf-8 -*-
"""FS-T027 — ستانيسلاف بيتروف: the Soviet duty officer who, on 26 Sep 1983, judged a missile-attack alert to be a
false alarm and did not report it up the chain, averting a possible nuclear exchange. Verified. Custom war-room
scene + stand_look. `python st_t027.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, GOLD, INK2, col, seg, smooth


@E.scene("warroom")
def warroom(c, t, u, p):
    """A dark early-warning control room: a wide wall screen with a sweep line, console desks, and (on alert)
    pulsing red warning panels. `alert` in [0,1] floods the room red; `blips` adds launch marks on the screen."""
    S.sky(c, [(0.0, (12, 14, 22)), (1.0, (4, 5, 10))])
    al = p.get("alert", 0.0); pulse = 0.5 + 0.5 * math.sin(t * 6)
    sx0, sx1, sy0, sy1 = W * 0.14, W * 0.86, 360, 820                  # wall screen
    S.soft_rect(c, sx0, sy0, sx1, sy1, (26, 40, 62), 0.9)
    S.soft_rect(c, sx0, sy0, sx1, sy1, (90, 130, 190), 0.16, blur=18)
    c.drawRect(skia.Rect.MakeLTRB(sx0, sy0, sx1, sy1), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style,
               StrokeWidth=4, Color=col((120, 160, 210), 0.5)))
    sweep = (u * 0.18) % 1.0                                           # radar sweep line
    c.drawLine(sx0 + sweep * (sx1 - sx0), sy0, sx0 + sweep * (sx1 - sx0), sy1,
               skia.Paint(AntiAlias=True, StrokeWidth=3, Color=col((140, 200, 160), 0.4)))
    for bx, by in p.get("blips", []):                                 # red launch marks
        S.glow(c, sx0 + bx * (sx1 - sx0), sy0 + by * (sy1 - sy0), 40, (240, 80, 70), 0.7 * (0.5 + 0.5 * pulse))
    for gx in (0.2, 0.5, 0.8) if al > 0.01 else []:                   # red alarm strips
        S.soft_rect(c, gx * W - 90, 880, gx * W + 90, 912, (230, 60, 56), (0.3 + 0.5 * pulse) * al, blur=10)
    S.soft_rect(c, 0, 0, W, H, (180, 30, 26), 0.12 * al * pulse)       # red room flood
    S.soft_rect(c, 0, 1200, W, 1320, (20, 26, 40), 0.95)              # console desk
    S.glow(c, CX, 1230, 120, (90, 150, 210), 0.3)                     # console light
    a = p.get("actor") or {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}
    story_scenes._actor(c, t, u, a)


SPEC = {
    "pre": "FS-T027", "title": "Stanislav Petrov — 1983", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ضابط واحد قعد قدام شاشة بتقول إن صواريخ نووية جاية... وقراره أنقذ العالم كله",
        "١٩٨٣ — في عزّ الحرب الباردة، ستانيسلاف كان مناوب في مركز إنذار سوفيتي",
        "نص الليل، الإنذار صرخ: أمريكا أطلقت صواريخ نووية على بلده",
        "القانون بيقول: يبلّغ القيادة فورا، والرد هيكون حرب نووية شاملة",
        "بس حاجة في جوّه حسّت إن في حاجة غلط",
        "قال لنفسه: لو أمريكا هتضرب فعلا، مش هتبعت خمس صواريخ بس",
        "قرر إنه مايبلّغش، واعتبرها إنذار كاذب، وهو مش متأكد",
        "عدّت دقايق رعب... وماحصلش أي ضرب. النظام كان غلطان فعلا",
        "قرار راجل واحد، في دقيقة واحدة، منع حرب كانت هتموّت مليارات",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "warroom", "audio": "hook", "cam": (CX, 900), "alert": 0.6, "blips": [[0.3, 0.4], [0.6, 0.55]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "RED", "fear": 0.3}},
        "B": {"scene": "warroom", "audio": "calm", "cam": (CX, 900),
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD"}},
        "C": {"scene": "warroom", "audio": "strike", "cam": (CX, 880), "alert": 1.0, "blips": [[0.3, 0.4], [0.55, 0.5], [0.72, 0.6]],
              "shake": 12, "shake_at": 0.4, "flash": [0.1], "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "RED", "fear": 0.8}},
        "D": {"scene": "warroom", "audio": "build", "cam": (CX, 900), "alert": 0.8, "blips": [[0.3, 0.4], [0.55, 0.5]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "RED"}},
        "E": {"scene": "warroom", "audio": "quiet", "cam": (CX, 920), "alert": 0.5,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD", "head": 0.4}},
        "F": {"scene": "warroom", "audio": "build", "cam": (CX, 900), "alert": 0.6,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD"}},
        "G": {"scene": "warroom", "audio": "strike", "cam": (CX, 900), "alert": 0.9, "blips": [[0.3, 0.4], [0.55, 0.5]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "RED", "fear": 0.6}},
        "H": {"scene": "warroom", "audio": "rise", "cam": (CX, 900), "alert": 0.1,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: متسلّق أعلنوا إنه مات فوق إيفرست... وصحي تاني الصبح"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
