# -*- coding: utf-8 -*-
"""FS-T083 — نجاة سويوز T-10-1: a rocket caught fire on the pad (1983); the launch-escape system threw the crew
capsule clear seconds before the rocket exploded. Both cosmonauts survived. Verified. Inline `launch` scene +
library stand_look. `python st_t083.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, GOLD, col, lerp
from story_scenes import _actor


@E.scene("launch")
def launch(c, t, u, p):
    """A night launch pad: a tall rocket silhouette with a service gantry and engine fire at its base; on abort a
    crew capsule rides a bright flame up from the pad, the rocket blasts below, and parachutes open on descent.
    `fire` [0,1] = base-engine fire, `rise` [0,1] lifts the escaping capsule, `blast` [0,1] = pad explosion,
    `chute` [0,1] opens the descent parachutes under the risen capsule."""
    S.sky(c, [(0.0, (18, 15, 26)), (0.6, (10, 9, 16)), (1.0, (4, 4, 8))])
    fire = p.get("fire", 0.0); rise = p.get("rise", 0.0); blast = p.get("blast", 0.0); chute = p.get("chute", 0.0)
    gy = 1500; rx = CX
    S.soft_rect(c, 0, gy, W, H, (12, 11, 16), 0.98)                                      # ground
    S.soft_rect(c, rx - 250, 520, rx - 220, gy, (26, 26, 34), 0.9)                       # service gantry
    if blast < 0.9:                                                                      # rocket on the pad
        def rocket(cc):
            body = skia.Path(); body.moveTo(rx - 64, 560); body.lineTo(rx - 64, gy - 8); body.lineTo(rx + 64, gy - 8)
            body.lineTo(rx + 64, 560); body.lineTo(rx + 34, 470); body.lineTo(rx - 34, 470); body.close()
            cc.drawPath(body, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        S.silo(c, rocket, rim=(150, 170, 205), rim_a=0.35 * (1 - blast), tint=(18, 17, 23))
    if fire > 0.02:                                                                      # base engine fire
        S.glow(c, rx, gy - 18, 160 + 90 * fire, (255, 150, 60), 0.5 * fire)
        for i in range(int(22 * fire)):
            S.blob(c, rx + (hash(i * 5) % 120 - 60), gy - 8 + (hash(i * 3) % 60), 10, 16, (255, 190, 90), 0.7 * fire, add=True)
    if blast > 0.02:                                                                     # pad explosion
        S.glow(c, rx, gy - 60, 360 * blast, (255, 120, 40), 0.6 * blast)
        for i in range(int(34 * blast)):
            ex = rx + (hash(i * 7) % 520 - 260) * blast; ey = gy - 40 - (hash(i * 11) % 320) * blast
            S.blob(c, ex, ey, 9, 13, (255, 170, 80), 0.7 * blast, add=True)
    if rise > 0.02:                                                                      # escaping crew capsule
        cy = lerp(gy - 140, 300, rise)
        if chute < 0.5:                                                                  # escape-motor flame below
            S.glow(c, rx, cy + 70, 90, (255, 170, 70), 0.6)
            for i in range(10):
                S.blob(c, rx + (hash(i) % 40 - 20), cy + 60 + (hash(i * 2) % 70), 8, 14, (255, 205, 115), 0.7, add=True)
        def cap(cc):
            cp = skia.Path(); cp.moveTo(rx - 42, cy + 40); cp.lineTo(rx - 42, cy - 4); cp.quadTo(rx, cy - 66, rx + 42, cy - 4)
            cp.lineTo(rx + 42, cy + 40); cp.close(); cc.drawPath(cp, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        S.silo(c, cap, rim=(205, 215, 235), rim_a=0.5, tint=(20, 19, 25))
        if chute > 0.02:                                                                 # three descent domes
            cc_col = (212, 217, 232)
            for dxp in (-72, 0, 72):
                dome = skia.Path(); dome.addArc(skia.Rect.MakeLTRB(rx + dxp - 58, cy - 176, rx + dxp + 58, cy - 56), 180, 180)
                c.drawPath(dome, skia.Paint(AntiAlias=True, Color=col(cc_col, 0.85 * chute)))
                c.drawLine(rx + dxp, cy - 60, rx, cy - 4, skia.Paint(AntiAlias=True, StrokeWidth=3, Color=col(cc_col, 0.5 * chute)))
    _actor(c, t, u, p.get("actor"))


SPEC = {
    "pre": "FS-T083", "title": "Soyuz pad abort — 1983", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "B",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "صاروخ ولّع وهو على منصة الإطلاق... ورواد الفضا هربوا في آخر لحظة قبل الانفجار",
        "١٩٨٣ — اتنين رواد فضا كانوا جوّه كبسولة فوق صاروخ عملاق جاهز للإطلاق",
        "قبل ما يطلع بلحظات، نار ولّعت في قاعدة الصاروخ",
        "الصاروخ المليان وقود بقى قنبلة ضخمة تحتهم على طول",
        "في الأرض، اللي في غرفة التحكم داسوا على زرار الهروب في آخر لحظة",
        "نظام طوارئ فصل الكبسولة، ورماها لفوق بعيد عن النار",
        "بعد لحظات، الصاروخ انفجر وهو لسه على المنصة",
        "الكبسولة نزلت بالمظلات، والاتنين طلعوا منها سالمين",
        "نظام هروب اشتغل في لحظات، فأنقذ اتنين رواد فضا من انفجار أكيد",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "launch", "audio": "hook", "cam": (CX, 1040), "fire": 0.9, "shake": 14, "shake_at": 0.35,
              "flash": [0.2], "actor": None},
        "B": {"scene": "launch", "audio": "calm", "cam": (CX, 1060), "fire": 0.12, "actor": None},
        "C": {"scene": "launch", "audio": "strike", "cam": (CX, 1040), "fire": 1.0, "shake": 18, "shake_at": 0.3,
              "flash": [0.1], "actor": None},
        "D": {"scene": "launch", "audio": "build", "cam": (CX, 1040), "fire": 1.0, "blast": 0.2, "shake": 16,
              "shake_at": 0.0, "actor": None},
        "E": {"scene": "launch", "audio": "strike", "cam": (CX, 980), "fire": 0.8, "rise": 0.45, "shake": 12,
              "shake_at": 0.2, "actor": None},
        "F": {"scene": "launch", "audio": "strike", "cam": (CX, 1020), "rise": 0.9, "blast": 1.0, "shake": 22,
              "shake_at": 0.2, "flash": [0.1], "actor": None},
        "G": {"scene": "launch", "audio": "rise", "cam": (CX, 760), "rise": 1.0, "chute": 1.0, "actor": None},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.42, "y": 1360, "s": 0.54, "rim": "AMBER"},
                         {"pose": "stand", "x": 0.58, "y": 1360, "s": 0.54, "rim": "AMBER"}], "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.42, "y": 1360, "s": 0.56, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.58, "y": 1360, "s": 0.56, "rim": "GOLD"}], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: دبلوماسي أنقذ عشرات الآلاف من الموت بورق حماية"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
