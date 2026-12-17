# -*- coding: utf-8 -*-
"""FS-T032 — شافارش كاراباتيان: a world-champion swimmer who dived repeatedly into a freezing reservoir to pull
~20 people from a sunken trolleybus (1976, Yerevan). Verified. Custom sunken-bus underwater + count(20,20).
`python st_t032.py sheet OUT.png`."""
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, GOLD, INK2, col, seg


@E.scene("sunken_bus")
def sunken_bus(c, t, u, p):
    """A submerged bus on the dark lake bed with a broken window; the lit diver works at it."""
    story_scenes.underwater(c, t, u, {"torches": p.get("torches", [[0.5, 0.5]])})
    bx = p.get("bus_x", 0.5) * W; by = p.get("bus_y", 1120)
    def bus(cc):
        cc.drawRoundRect(skia.Rect.MakeLTRB(bx - 300, by, bx + 300, by + 260), 24, 24, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        for wx in range(-250, 260, 110):                              # window band
            cc.drawRect(skia.Rect.MakeLTRB(bx + wx, by + 40, bx + wx + 80, by + 130), skia.Paint(Color=col((40, 40, 50))))
    S.silo(c, bus, rim=(120, 170, 210), rim_a=0.4, tint=(10, 20, 30))
    if p.get("broken"):                                               # the kicked-out window glows
        S.glow(c, bx + 170, by + 85, 60, (150, 210, 235), 0.5)
    S.soft_rect(c, 0, int(by) + 250, W, H, (3, 10, 16), 0.9)          # lake bed
    story_scenes._actor(c, t, u, p.get("actor"))


SPEC = {
    "pre": "FS-T032", "title": "Shavarsh Karapetyan — 1976", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بطل سباحة غطس ٤٠ مرة جوه مية متجمدة، وطلّع ٢٠ شخص من أتوبيس غرقان",
        "١٩٧٦ — شافارش، بطل العالم في السباحة، كان بيجري جنب بحيرة في أرمينيا",
        "فجأة، أتوبيس فيه ركاب خرج عن الطريق ووقع في البحيرة",
        "الأتوبيس غرق بسرعة، على عمق ١٠ متر، والناس محبوسين جوّه",
        "شافارش رمى نفسه جوه المية المتجمدة، وكسر شباك الأتوبيس برجله",
        "فضل يغطس ويطلع، كل مرة يطلّع شخص على ضهره",
        "غطس حوالي ٤٠ مرة في الضلمة والبرد، لحد ما جسمه خلص",
        "طلّع ٢٠ شخص عاشوا بسببه، بس مرض شهور من البرد والتلوث",
        "بطل أولمبي استخدم بطولته عشان ينقذ ٢٠ روح في يوم واحد",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sunken_bus", "audio": "hook", "cam": (CX, 1000), "broken": True, "torches": [[0.5, 0.6]],
              "actor": {"pose": "reach", "x": 0.68, "y": 1180, "s": 0.5, "reach": 0.6, "rim": "AMBER"}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.56}},
        "C": {"scene": "underwater", "audio": "strike", "cam": (CX, 980), "torches": [[0.5, 0.5]], "shake": 14, "shake_at": 0.4,
              "actor": {"pose": "fall", "x": 0.5, "y": 820, "s": 0.5, "rim": "COLD", "rot": 20}},
        "D": {"scene": "sunken_bus", "audio": "quiet", "cam": (CX, 1040), "torches": [[0.5, 0.45]],
              "actor": {"pose": "reach", "x": 0.3, "y": 1180, "s": 0.5, "reach": 0.5, "rim": "COLD"}},
        "E": {"scene": "sunken_bus", "audio": "strike", "cam": (CX, 1040), "broken": True, "torches": [[0.5, 0.55]],
              "shake": 8, "shake_at": 0.3, "actor": {"pose": "reach", "x": 0.68, "y": 1180, "s": 0.5, "reach": 0.7, "rim": "AMBER"}},
        "F": {"scene": "underwater", "audio": "build", "cam": (CX, 980), "torches": [[0.4, 0.5], [0.6, 0.5]],
              "actor": {"pose": "stand", "x": 0.5, "y": 860, "s": 0.5, "arms_up": 0.4, "rim": "AMBER"}},
        "G": {"scene": "underwater", "audio": "quiet", "cam": (CX, 1000), "torches": [[0.5, 0.4]],
              "actor": {"pose": "curl", "x": 0.5, "y": 880, "s": 0.5, "rim": "COLD"}},
        "H": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "COLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 20, "survived": 20, "name": "٢٠ اتنقذوا", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "bubble",
              "tease": "بكرة: جندي أنقذ ٧٥ جريح من غير ما يشيل سلاح"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
