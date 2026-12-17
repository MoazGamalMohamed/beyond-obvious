# -*- coding: utf-8 -*-
"""FS-T106 — بيتر فرويكن: trapped by a blizzard (~1923), he sheltered in a snow hole that froze shut, then dug
his way out by hand. Verified. Library snow + cave + stand_look. `python st_t106.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T106", "title": "Peter Freuchen — 1923", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مستكشف اتحبس في عاصفة تلج، فدفن نفسه حي في كهف تلج... وحفر طريقه للخروج بإيده",
        "١٩٢٣ تقريبا — بيتر، مستكشف للقطب، اتفاجئ بعاصفة تلج عنيفة",
        "ماكانش قدامه مكان يستخبى فيه، والبرد بيموّت في دقايق",
        "حفر حفرة في التلج، ودخل فيها عشان يتدفّى من العاصفة",
        "وهو نايم، التلج اتجمد حواليه وقفل عليه الحفرة خالص",
        "صحي لقى نفسه مدفون حي، في كهف تلج مابيتفتحش",
        "حاول يحفر بإيده، بس التلج بقى ناشف زي الحجر",
        "بصبر رهيب، فضل يحفر لساعات، لحد ما فتح طريق وطلع",
        "مستكشف دفن نفسه عشان يعيش... وحفر طريقه للحياة من تاني",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "shake": 12, "shake_at": 0.35,
              "actor": {"pose": "curl", "x": 0.5, "y": 1340, "s": 0.5, "fear": 0.5, "rim": "COLD"}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "walk", "x": 0.46, "y": 1340, "s": 0.48, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "shake": 20, "shake_at": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1340, "s": 0.5, "head": 0.4, "fear": 0.6, "rim": "COLD"}},
        "D": {"scene": "cave", "audio": "build", "cam": (CX, 1100), "lamp": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.15,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5, "fear": 0.4, "rim": "COLD"}},
        "F": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.1,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5, "fear": 0.6, "rim": "RED"}},
        "G": {"scene": "cave", "audio": "build", "cam": (CX, 1100), "lamp": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1300, "s": 0.5, "reach": 0.7, "rim": "AMBER"}},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1060), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل كسر جبل بإيده ٢٢ سنة عشان يفتح طريق لناسه"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
