# -*- coding: utf-8 -*-
"""FS-T087 — ويسلي أوتري: the subway hero (2007) who pinned a man who fell on the tracks and lay over him as the
train passed. Both lived. Verified. Inline `subway` scene + library interior + stand_look. `python st_t087.py sheet OUT.png`."""
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, col
from story_scenes import _actor


@E.scene("subway")
def subway(c, t, u, p):
    """A dark subway platform and track trench at night: a dim tiled back wall, a lit platform lip, a low rail
    trench, and an approaching train's twin headlights growing out of the tunnel mouth. `train` in [0,1] brings
    the lights and beam wash closer. The beat `actor` (lying low to shield a fallen man) sits in the trench."""
    S.sky(c, [(0.0, (22, 22, 28)), (0.5, (13, 13, 17)), (1.0, (6, 6, 9))])
    train = p.get("train", 0.0)
    S.soft_rect(c, 0, 1000, W, H, (11, 11, 15), 0.97)                                    # rail trench (lower)
    S.soft_rect(c, 0, 984, W, 1002, (44, 44, 56), 0.9)                                   # platform lip
    c.drawLine(0, 1002, W, 1002, skia.Paint(AntiAlias=True, StrokeWidth=4, Color=col((74, 74, 96), 0.5)))
    for rx in (CX - 140, CX + 140):                                                      # two rails
        c.drawLine(rx, 1060, rx, H, skia.Paint(AntiAlias=True, StrokeWidth=8, Color=col((58, 60, 72), 0.7)))
    if train > 0.02:                                                                     # train headlights from the tunnel
        hx = -80 + train * (CX + 260)
        S.soft_rect(c, 0, 1080, hx + 120, 1320, (255, 236, 196), 0.14 * train, blur=36)  # beam wash
        S.glow(c, hx, 1120, 60 + 110 * train, (255, 242, 205), 0.5 + 0.4 * train)
        S.glow(c, hx, 1210, 60 + 110 * train, (255, 242, 205), 0.5 + 0.4 * train)
    _actor(c, t, u, p.get("actor"))


SPEC = {
    "pre": "FS-T087", "title": "Wesley Autrey — 2007", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل رمى نفسه تحت القطر الجاي عشان ينقذ غريب وقع على القضبان... وعاشوا الاتنين",
        "٢٠٠٧ — ويسلي كان واقف على رصيف مترو في نيويورك مع بنتيه",
        "شاب جنبه اتشنّج فجأة، ووقع من على الرصيف على قضبان القطر",
        "نور القطر بان في النفق، والصوت بيقرب بسرعة",
        "ويسلي رمى نفسه فوق الشاب، وكبس عليه في الأرض بين القضبان",
        "القطر عدّى فوقهم على بعد سنتيمترات من راسه",
        "فضل ماسك الشاب تحته، وبيقوله: اهدا، إحنا كويسين",
        "القطر وقف، وطلّعوهم الاتنين من غير ما يتأذوا تقريبا",
        "راجل عادي خاطر بحياته في لحظة عشان ينقذ واحد مايعرفوش خالص",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "subway", "audio": "hook", "cam": (CX, 1120), "train": 0.7, "shake": 12, "shake_at": 0.35,
              "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.44, "fear": 0.3, "rim": "GOLD"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "subway", "audio": "strike", "cam": (CX, 1120), "train": 0.1,
              "actor": {"pose": "fall", "x": 0.5, "y": 1250, "s": 0.44, "rot": 0.4, "fear": 0.6, "rim": "COLD"}},
        "D": {"scene": "subway", "audio": "build", "cam": (CX, 1120), "train": 0.5, "shake": 8, "shake_at": 0.0,
              "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.44, "fear": 0.4, "rim": "COLD"}},
        "E": {"scene": "subway", "audio": "strike", "cam": (CX, 1140), "train": 0.9, "shake": 18, "shake_at": 0.0,
              "flash": [0.1], "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.44, "rim": "GOLD"}},
        "F": {"scene": "subway", "audio": "quiet", "cam": (CX, 1140), "train": 1.0,
              "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.44, "rim": "GOLD"}},
        "G": {"scene": "subway", "audio": "rise", "cam": (CX, 1120), "train": 0.2,
              "actor": {"pose": "stand", "x": 0.5, "y": 1250, "s": 0.44, "rim": "GOLD"}},
        "H": {"scene": "interior", "audio": "rise", "cam": (CX, 1060), "win": 0.6,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.42, "y": 1360, "s": 0.56, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.58, "y": 1360, "s": 0.52, "rim": "AMBER"}], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ٥ بحّارة مركبهم غرق جنب جزيرة مهجورة، وعاشوا سنة ونص إيد واحدة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
