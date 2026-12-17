# -*- coding: utf-8 -*-
"""FS-T046 — تشيوني سوجيهارا: Japanese diplomat in Lithuania who hand-wrote thousands of transit visas in 1940,
defying orders, to save refugees. Verified. Library interior (desk)/crowd/ship_deck + bignum. `python st_t046.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

DESK = {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T046", "title": "Chiune Sugihara — 1940", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "دبلوماسي قعد يكتب تأشيرات بإيده ليل نهار... وأنقذ آلاف من الموت",
        "١٩٤٠ — تشيوني، دبلوماسي ياباني، كان في بلد صغيرة والخطر بيقرب",
        "آلاف اللاجئين وقفوا قدام مكتبه، بيترجّوه عشان تأشيرة تخرّجهم",
        "حكومته رفضت تديله إذن يطلّع التأشيرات",
        "بس تشيوني قرر يكسر الأوامر، ويكتبهم بنفسه",
        "قعد يكتب تأشيرات بإيده من الصبح لنص الليل، أسابيع",
        "حتى وهو في القطر وماشي، فضل يرمي ورق التأشيرات من الشباك",
        "بإمضته، أنقذ آلاف من عيلات كاملة من موت أكيد",
        "دبلوماسي كسر كلام بلده، عشان ينقذ آلاف ماكانش يعرفهم",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "interior", "audio": "hook", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 110, (255, 160, 70)]], "actor": DESK},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.76, 780, 120, (120, 150, 200)]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "AMBER"}},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 22, "seed": 6, "jig": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "strike", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.5, 1180, 80, (235, 70, 64)]], "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "RED"}},
        "E": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 100, (255, 160, 70)]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "AMBER"}},
        "F": {"scene": "interior", "audio": "rise", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 110, (255, 160, 70)]], "actor": DESK},
        "G": {"scene": "ship_deck", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "tilt": 3, "ship_x": 0.5},
        "H": {"scene": "crowd", "audio": "warm", "cam": (CX, 1080), "sky": "DAWN", "n": 22, "seed": 2,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "آلاف"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل دمه النادر أنقذ ملايين الأطفال على مدار ٦٠ سنة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
