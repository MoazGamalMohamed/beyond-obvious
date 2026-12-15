# -*- coding: utf-8 -*-
"""FS-T037 — فاسيلي أركيبوف: the Soviet submarine officer who, during the 1962 Cuban Missile Crisis, refused to
authorise a nuclear torpedo, averting a possible war. Verified. Custom submarine (underwater) + interior cabin.
`python st_t037.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, AMBER, INK2, col, seg


@E.scene("submarine")
def submarine(c, t, u, p):
    """A submarine hull deep underwater; depth charges flash above, sonar pings drift. `charge` adds blasts."""
    story_scenes.underwater(c, t, u, {"torches": p.get("torches", [[0.3, 0.3], [0.7, 0.35]])})
    sx = p.get("sub_x", 0.5) * W; sy = p.get("sub_y", 1180) + 10 * math.sin(t * 0.5)
    def hull(cc):
        cc.drawOval(skia.Rect.MakeLTRB(sx - 420, sy - 60, sx + 360, sy + 60), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.drawRect(skia.Rect.MakeLTRB(sx - 60, sy - 140, sx + 40, sy - 40), skia.Paint(Color=col(S.N.WHITE)))     # sail
        cc.drawRect(skia.Rect.MakeLTRB(sx + 330, sy - 70, sx + 420, sy + 50), skia.Paint(Color=col(S.N.WHITE)))    # tail fin
    S.silo(c, hull, rim=AMBER, rim_a=0.35, tint=(8, 16, 24))
    for cx_, cy_, tt in p.get("charge", []):                          # depth-charge blasts above
        a = max(0.0, 1 - abs((u % 1.6) - tt) / 0.25)
        if a > 0.01:
            S.glow(c, cx_ * W, cy_ * H, 120 * a, (230, 150, 90), 0.7 * a)
    story_scenes._actor(c, t, u, p.get("actor"))


CABIN = {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "RED"}
SPEC = {
    "pre": "FS-T037", "title": "Vasili Arkhipov — 1962", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ضابط على غواصة سوفيتية رفض يطلق صاروخ نووي... وبقراره ده منع حرب عالمية تالتة",
        "١٩٦٢ — في أخطر أزمة في التاريخ، غواصة سوفيتية كانت مختبية تحت المحيط",
        "السفن الأمريكية فوق كانت بترمي قنابل تحذير جنبها عشان تطلع",
        "جوّه الغواصة، الحرارة خانقة، والأكسجين بيقل، والطاقم فاكر إن الحرب بدأت",
        "القائد قرر يطلق طوربيد نووي على السفن الأمريكية",
        "بس القرار محتاج موافقة تلات ضباط... وفاسيلي كان واحد منهم",
        "الاتنين وافقوا، بس فاسيلي رفض، وقال: نطلع الأول ونتأكد",
        "وقفته لوحده منعت أول ضربة نووية في بحر مليان أساطيل",
        "العالم كله ماكانش عارف إنه نجا من حرب نووية بقرار راجل واحد",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "submarine", "audio": "hook", "cam": (CX, 1080), "sub_x": 0.5,
              "charge": [[0.3, 0.3, 0.4], [0.7, 0.25, 0.9]]},
        "B": {"scene": "submarine", "audio": "calm", "cam": (CX, 1080), "sub_x": 0.5},
        "C": {"scene": "submarine", "audio": "strike", "cam": (CX, 1060), "sub_x": 0.5, "shake": 18, "shake_at": 0.4,
              "charge": [[0.35, 0.3, 0.3], [0.6, 0.28, 0.7], [0.5, 0.32, 1.1]]},
        "D": {"scene": "interior", "audio": "quiet", "cam": (CX, 1120), "win": 0.78, "floor": 1440,
              "glows": [[0.3, 1120, 70, (230, 70, 64)], [0.7, 1120, 70, (230, 70, 64)]], "actor": dict(CABIN, fear=0.5)},
        "E": {"scene": "interior", "audio": "strike", "cam": (CX, 1100), "win": 0.78, "floor": 1440,
              "glows": [[0.5, 1120, 90, (235, 70, 64)]], "actor": dict(CABIN, fear=0.7)},
        "F": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.78, "floor": 1440,
              "glows": [[0.3, 1120, 70, (230, 70, 64)]], "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "G": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.78, "floor": 1440,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.56, "rim": "COLD"}},
        "H": {"scene": "submarine", "audio": "rise", "cam": (CX, 1080), "sub_x": 0.5, "torches": [[0.5, 0.5]]},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "bubble",
              "tease": "بكرة: جوز فضلوا ١١٧ يوم على طوف صغير في المحيط"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
