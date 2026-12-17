# -*- coding: utf-8 -*-
"""FS-T085 — مايكل باكارد: a lobster diver was briefly scooped into a humpback whale's mouth and spat back out
(2021); unhurt. Verified. Inline `whale` scene + library underwater + sea_raft + stand_look. `python st_t085.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, col
from story_scenes import _actor


@E.scene("whale")
def whale(c, t, u, p):
    """Inside a whale's mouth, underwater: deep teal water darkening to black, a vast dark cavity framed by the
    curved upper and lower jaw with faint baleen ridges, and a dim blue-green light at the far opening. `mouth`
    in [0,1] opens that far gap (0 = sealed dark, 1 = a bright escape gap). The diver is the beat `actor`."""
    S.sky(c, [(0.0, (8, 28, 34)), (0.5, (5, 16, 20)), (1.0, (2, 6, 8))])
    mo = p.get("mouth", 0.3)
    for i in range(30):                                                                 # drifting particulate
        px = (i * 73 + t * 18) % W; py = (i * 131 + t * 9) % H
        S.blob(c, px, py, 2, 3, (120, 180, 180), 0.12, add=True)
    S.glow(c, CX, 820, 120 + 280 * mo, (70, 155, 165), 0.22 + 0.42 * mo)                  # far light at the throat
    jaw = skia.Paint(AntiAlias=True, Color=col((6, 14, 16), 0.97))
    up = skia.Path(); up.moveTo(-40, -40); up.lineTo(W + 40, -40); up.lineTo(W + 40, 300)
    up.quadTo(CX, 520 - 180 * mo, -40, 300); up.close(); c.drawPath(up, jaw)             # upper jaw
    lo = skia.Path(); lo.moveTo(-40, H + 40); lo.lineTo(W + 40, H + 40); lo.lineTo(W + 40, 1480)
    lo.quadTo(CX, 1280 + 160 * mo, -40, 1480); lo.close(); c.drawPath(lo, jaw)           # lower jaw
    bp = skia.Paint(AntiAlias=True, StrokeWidth=5, Color=col((28, 52, 54), 0.55))        # baleen ridges
    for bx in range(120, W - 100, 72):
        c.drawLine(bx, 300, bx, 300 + 150 * (1 - 0.4 * mo) - 24 * math.sin(bx * 0.01), bp)
    _actor(c, t, u, p.get("actor"))


SPEC = {
    "pre": "FS-T085", "title": "Michael Packard — 2021", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "غطّاس لقى نفسه فجأة جوه بقّ حوت ضخم تحت المية... والحوت رماه برّه",
        "٢٠٢١ — مايكل، غطّاس بيصطاد استاكوزا، نزل تحت المية زي كل يوم",
        "وهو تحت، حسّ بضربة هايلة، وبقى حواليه ضلمة كحل",
        "في لحظة، فهم المصيبة: حوت ضخم بلعه بالغلط في بقّه",
        "ماكانش يقدر يتحرك، وحسّ بعضلات الحوت بتضغط حواليه",
        "فضل يقاوم ويخبط بكل قوته جوه الضلمة",
        "الحوت حسّ بحاجة غريبة في بقّه، فطلّع راسه ورماه برّه",
        "طلع على وش المية مصدوم، وزميله طلّعه على المركب على طول",
        "غطّاس دخل بقّ حوت وطلع منه عايش... حاجة بتحصل مرة في العمر",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "whale", "audio": "hook", "cam": (CX, 1000), "mouth": 0.15, "shake": 12, "shake_at": 0.35,
              "actor": {"pose": "curl", "x": 0.5, "y": 1150, "s": 0.5, "fear": 0.6, "rim": "COLD"}},
        "B": {"scene": "underwater", "audio": "calm", "cam": (CX, 1080), "torches": [(0.42, 0.6), (0.6, 0.5)],
              "actor": {"pose": "reach", "x": 0.5, "y": 1250, "s": 0.5, "reach": 0.4, "rim": "CYANW"}},
        "C": {"scene": "underwater", "audio": "strike", "cam": (CX, 1080), "shake": 18, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 1250, "s": 0.5, "rot": 0.4, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "whale", "audio": "build", "cam": (CX, 1000), "mouth": 0.1,
              "actor": {"pose": "curl", "x": 0.5, "y": 1150, "s": 0.5, "fear": 0.6, "rim": "RED"}},
        "E": {"scene": "whale", "audio": "quiet", "cam": (CX, 1000), "mouth": 0.2,
              "actor": {"pose": "reach", "x": 0.5, "y": 1150, "s": 0.5, "reach": 0.6, "fear": 0.4, "rim": "AMBER"}},
        "F": {"scene": "whale", "audio": "build", "cam": (CX, 980), "mouth": 0.95,
              "actor": {"pose": "reach", "x": 0.5, "y": 1130, "s": 0.5, "reach": 0.8, "rim": "AMBER"}},
        "G": {"scene": "underwater", "audio": "rise", "cam": (CX, 1020), "torches": [(0.42, 0.6), (0.6, 0.5)],
              "actor": {"pose": "reach", "x": 0.5, "y": 1200, "s": 0.5, "reach": 0.8, "rim": "GOLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بنت جالها مرض كان بيموّت كل اللي بيجيله... وبقت أول واحدة تعيش بعده"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
