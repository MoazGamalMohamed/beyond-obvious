# -*- coding: utf-8 -*-
"""FS-T033 — ديزموند دوس: an unarmed army medic who lowered ~75 wounded men down a cliff under fire at Okinawa
(1945), a conscientious objector awarded the Medal of Honor. Verified. Library rubble + stand_look + count(75,75).
`python st_t033.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, GOLD

SPEC = {
    "pre": "FS-T033", "title": "Desmond Doss — Okinawa, 1945", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جندي دخل أعنف معركة من غير سلاح... وأنقذ ٧٥ جريح لوحده",
        "١٩٤٥ — ديزموند، جندي أمريكي، رفض يحمل سلاح عشان مبادئه",
        "زمايله اتريقوا عليه، بس هو أصرّ يخدم كمسعف بس",
        "في معركة فوق جبل عالي في أوكيناوا، الوحدة اتضربت بعنف",
        "الكل اتراجع، بس ديزموند فضل فوق مع الجرحى تحت نار العدو",
        "فضل يشدّ كل جريح لحد حافة الجبل، وينزّله بحبل",
        "كل مرة يصلّي: يارب خليني أنقذ واحد كمان",
        "طول الليل، نزّل حوالي ٧٥ جريح لوحده، من غير ما يطلق رصاصة",
        "اللي اتريقوا عليه، حياتهم اتنقذت على إيد راجل رفض يقتل",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "rubble", "audio": "hook", "cam": (CX, 1100), "beam": 0.5,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.56, "rim": "AMBER"}},
        "B": {"scene": "rubble", "audio": "calm", "cam": (CX, 1120), "beam": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "C": {"scene": "crowd", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "n": 10, "seed": 5,
              "actor": {"pose": "stand", "x": 0.72, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "D": {"scene": "rubble", "audio": "strike", "cam": (CX, 1080), "beam": 0.5, "shake": 20, "shake_at": 0.45, "flash": [0.1],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "fear": 0.5, "rim": "RED"}},
        "E": {"scene": "rubble", "audio": "build", "cam": (CX, 1080), "beam": 0.5, "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.56, "rim": "AMBER"}},
        "F": {"scene": "rubble", "audio": "build", "cam": (CX, 1100), "beam": 0.45,
              "actor": {"pose": "reach", "x": 0.5, "y": 1360, "s": 0.56, "reach": 0.6, "rim": "AMBER"}},
        "G": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "beam": 0.4,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.56, "rim": "GOLD"}},
        "H": {"scene": "rubble", "audio": "rise", "cam": (CX, 1100), "beam": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1360, "s": 0.56, "reach": 0.5, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 75, "survived": 75, "name": "٧٥ جريح", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل خازوق حديد اخترق دماغه... وفضل صاحي بيتكلم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
