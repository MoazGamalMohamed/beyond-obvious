# -*- coding: utf-8 -*-
"""FS-T062 — إريك لومارك: snowboarder lost 7 days in the Sierra (2004); navigated by a star, lost both legs to
frostbite, returned to snowboarding. Verified. Library snow + crevasse + hospital + stand_look. `python st_t062.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

EL = {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1330, "s": 0.5, "rim": "COLD"}
SPEC = {
    "pre": "FS-T062", "title": "Eric LeMarque — 2004", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "شاب تاه ٧ أيام في جبال متجمدة، وتبع نجوم السما عشان يلاقي طريقه",
        "٢٠٠٤ — إريك، متزلّج محترف، نزل منحدر لوحده في جبال عالية",
        "ضباب كتيف نزل فجأة، وضيّع عليه كل الطريق",
        "فضل تايه في التلج، من غير أكل ولا هدوم كافية",
        "الحرارة تحت الصفر بكتير، وجسمه بدأ يتجمد",
        "عاش على لحاء الشجر، وحاول يسخّن نفسه بأي حاجة",
        "بالليل، استعان بنجمة في السما عشان يمشي في اتجاه ثابت",
        "بعد ٧ أيام، طيارة إنقاذ لمحته ونزلت تطلّعه",
        "خسر رجليه من الصقيع، بس كسب حياته ورجع يتزلج تاني",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "actor": EL},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "snow", "audio": "build", "cam": (CX, 1100), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "D": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1120), "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1240, "s": 0.54, "fear": 0.5, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1100), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1340, "s": 0.5, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "build", "cam": (CX, 1060), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.3, "rim": "AMBER"}},
        "G": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "COLD"}},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1060), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.4, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: قبطان رموه في قارب صغير، فعبر آلاف الكيلومترات بالنجوم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
