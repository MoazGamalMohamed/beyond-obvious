# -*- coding: utf-8 -*-
"""FS-T027 — ستانيسلاف بيتروف: the Soviet duty officer who, on 26 Sep 1983, judged a missile-attack alert to be a
false alarm and did not report it up the chain, averting a possible nuclear exchange. Verified. Custom war-room
scene + stand_look. `python st_t027.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401  (registers the warroom scene via the shared library)
from story_engine import CX

SPEC = {
    "pre": "FS-T027", "title": "Stanislav Petrov — 1983", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ضابط واحد قعد قدام شاشة بتقول إن صواريخ نووية جاية... وقراره أنقذ العالم كله",
        "١٩٨٣ — في عزّ الحرب الباردة، ستانيسلاف كان مناوب في مركز إنذار سوفيتي",
        "نص الليل، الإنذار صرخ: أمريكا بعتت صواريخ نووية على بلده",
        "القانون بيقول: يبلّغ القيادة فورا، والرد هيكون حرب نووية شاملة",
        "بس حاجة في جوّه حسّت إن في حاجة غلط",
        "قال لنفسه: لو أمريكا هتضرب فعلا، مش هتبعت خمس صواريخ بس",
        "قرر إنه مايبلّغش، واعتبرها إنذار غلط، وهو مش متأكد",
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
              "tease": "بكرة: متسلّق بلّغوا أهله إنه مات فوق إيفرست... ولقاه فريق تاني الصبح قاعد وبيتكلم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
