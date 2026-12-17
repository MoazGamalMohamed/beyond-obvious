# -*- coding: utf-8 -*-
"""FS-T099 — آرلاند ويليامز: Air Florida 90 fell into the frozen Potomac (1982); he passed the rescue line to
other survivors again and again and drowned before his own turn. Verified. Library water_plane + stand_look.
`python st_t099.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T099", "title": "Arland Williams — 1982", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "G",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة وقعت في نهر متجمد، وراجل سلّم حبل النجاة لغيره مرة ورا مرة... لحد ما غرق هو",
        "١٩٨٢ — طيارة ركاب وقعت في نهر متجمد في عاصفة تلج",
        "عدد قليل من الركاب طلعوا عايمين بين التلج والمية المتلجة",
        "هليكوبتر إنقاذ جت، ونزّلت حبل نجاة للي عايشين",
        "راجل مسك الحبل، بس بدل ما يطلع، ادّاه للراكب اللي جنبه",
        "طلّعوا الراكب، ورجع الحبل تاني للراجل",
        "مرة تانية، ادّاه لحد غيره، وفضل جوه المية المتلجة",
        "لما الحبل رجع آخر مرة، كان الراجل اختفى تحت المية",
        "راجل ضحّى بحياته عشان ناس مايعرفهمش يعيشوا... وفضل بطل محدش يعرف اسمه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "water_plane", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "plane_x": 0.5,
              "shake": 14, "shake_at": 0.35, "flash": [0.2], "actor": None},
        "B": {"scene": "water_plane", "audio": "calm", "cam": (CX, 1080), "sky": "STORM", "plane_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "C": {"scene": "water_plane", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "plane_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.46, "reach": 0.7, "rim": "COLD"}},
        "D": {"scene": "water_plane", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "plane_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.46, "reach": 0.6, "rim": "AMBER"}},
        "E": {"scene": "water_plane", "audio": "quiet", "cam": (CX, 1080), "sky": "STORM", "plane_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}},
        "F": {"scene": "water_plane", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "plane_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.46, "reach": 0.6, "rim": "AMBER"}},
        "G": {"scene": "water_plane", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "plane_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1340, "s": 0.44, "fear": 0.5, "rim": "COLD"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.4, "y": 1360, "s": 0.5, "rim": "AMBER"},
                         {"pose": "stand", "x": 0.6, "y": 1360, "s": 0.5, "rim": "AMBER"}], "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل عاش بفتحة في معدته، فعلّم العالم إزاي بنهضم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
