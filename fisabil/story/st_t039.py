# -*- coding: utf-8 -*-
"""FS-T039 — بيثاني هاميلتون: lost her left arm to a tiger shark while surfing (2003, age 13) and returned to
pro surfing one month later. Verified. Library sea_raft (fins) + hospital + stand_look. `python st_t039.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SURF = {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T039", "title": "Bethany Hamilton — 2003", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بنت عندها ١٣ سنة قرش خد ذراعها وهي بتركب الأمواج... ورجعت بطلة",
        "٢٠٠٣ — بيثاني، بنت بتعشق ركوب الأمواج، كانت في البحر بدري الصبح",
        "وهي عايمة مستنية موجة، قرش كبير ظهر فجأة من تحتها",
        "القرش خد ذراعها الشمال كلها في لحظة، والمية حواليها بقت حمرا",
        "صحابها شدّوها على الشط بسرعة، وربطوا ذراعها عشان توقف النزيف",
        "خسرت أكتر من نص دمها، بس وصلت المستشفى في آخر لحظة وعاشت",
        "الناس فكرت إنها خلاص هتسيب البحر للأبد",
        "بس بعد شهر بس، رجعت ركبت الموج تاني... بإيد واحدة",
        "بنت فقدت ذراعها، وبقت من أشهر راكبات الأمواج في العالم",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.0, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5,
              "glow": (255, 200, 150), "fins": [0.2], "actor": SURF},
        "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5,
              "glow": (255, 205, 150), "actor": SURF},
        "C": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1060), "sky": "DUSK", "raft_x": 0.5,
              "fins": [0.42, 0.55], "actor": dict(SURF, fear=0.5)},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "glow": (210, 60, 54), "fins": [0.48], "shake": 20, "shake_at": 0.35, "flash": [0.1],
              "actor": dict(SURF, pose="curl", fear=0.8)},
        "E": {"scene": "sea_raft", "audio": "fall", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "glow": (190, 90, 80), "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.52, "reach": 0.5, "rim": "AMBER"}},
        "F": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.68, "rim": "COLD"}},
        "G": {"scene": "stand_look", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "COLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1060), "sky": "DAWN", "raft_x": 0.5,
              "glow": (255, 210, 150), "actor": dict(SURF, arms_up=0.5, rim="GOLD")},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.4, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل ابتلعه فرس نهر جوه بقّه... وطلع حي"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
