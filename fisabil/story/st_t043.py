# -*- coding: utf-8 -*-
"""FS-T043 — ونسلاو موجيل: survived a firing squad plus a coup-de-grace shot in the 1915 Mexican Revolution and
lived for decades. Verified. Custom firing-squad silhouette scene (no gore) + walk_land crawl + interior + stand_look.
`python st_t043.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, INK, col, seg


@E.scene("firing_squad")
def firing_squad(c, t, u, p):
    """A wall at dawn, a row of soldier silhouettes with level rifles, muzzle flashes. `volley` in [0,1] fires;
    the condemned figure is the beat `actor` at the wall. Kept abstract — silhouettes only."""
    E.stage(c, p.get("sky", "DUSK"), ground_y=1440, ground_col=(10, 10, 14), t=t)
    S.soft_rect(c, 0, 760, W, 1440, (14, 14, 20), 0.96)               # the wall
    S.soft_rect(c, 0, 756, W, 764, (40, 36, 44), 0.5, blur=8)
    story_scenes._actor(c, t, u, p.get("actor"))                      # condemned (near the wall)
    sy = 1360
    for i in range(p.get("n", 4)):                                    # row of riflemen, facing left
        sx = W * 0.72 + i * 92
        def sol(cc, sx=sx):
            cc.drawOval(skia.Rect.MakeLTRB(sx - 24, sy - 300, sx + 24, sy - 236), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))  # head
            cc.drawRoundRect(skia.Rect.MakeLTRB(sx - 34, sy - 244, sx + 34, sy - 60), 16, 16, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))  # body
            cc.drawRect(skia.Rect.MakeLTRB(sx - 150, sy - 210, sx - 20, sy - 196), skia.Paint(Color=col(S.N.WHITE)))  # level rifle
        S.silo(c, sol, rim=(120, 128, 150), rim_a=0.35, tint=(8, 8, 12))
        if p.get("volley"):                                           # muzzle flash
            a = p["volley"] * max(0.0, 1 - abs((u % 1.2) - 0.2) / 0.2)
            if a > 0.01: S.glow(c, sx - 160, sy - 203, 46 * a, (255, 200, 120), 0.9 * a)
    if p.get("volley"):
        for b in range(5):                                            # tracer streaks toward the wall
            bx = W * 0.6 - b * 90; S.soft_rect(c, bx - 40, sy - 206, bx + 40, sy - 200, (255, 210, 140), 0.4 * p["volley"], blur=4)


COND = {"pose": "stand", "x": 0.22, "y": 1330, "s": 0.56, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T043", "title": "Wenseslao Moguel — 1915", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل وقف قدام فصيلة إعدام، وخد ٩ طلقات ورصاصة في راسه... وعاش",
        "في الثورة المكسيكية سنة ١٩١٥، قبضوا على ونسلاو وحكموا عليه بالإعدام",
        "وقّفوه قدام الحيط مع المحكوم عليهم، والجنود صوّبوا",
        "أطلقوا عليه ٩ طلقات، ووقع على الأرض زي الميت",
        "وعشان يتأكدوا، الضابط جه وضربه رصاصة أخيرة في راسه",
        "سابوه مرمي فاكرينه خلص... بس هو كان لسه فيه نفس",
        "بالليل، صحي بين الجثث، وزحف لحد ما لقى حد يساعده",
        "اتعالج في الخفا، وعاش سنين طويلة بعد الحادثة",
        "راجل خد رصاص فصيلة كاملة في جسمه وراسه... وعاش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "firing_squad", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "volley": 0.8,
              "actor": dict(COND, fear=0.4)},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1350, "s": 0.52, "rim": "COLD"}},
        "C": {"scene": "firing_squad", "audio": "build", "cam": (CX, 1060), "sky": "DUSK",
              "actor": dict(COND, fear=0.6)},
        "D": {"scene": "firing_squad", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "volley": 1.0,
              "shake": 18, "shake_at": 0.3, "flash": [0.1], "actor": dict(COND, pose="fall", rot=0.7)},
        "E": {"scene": "firing_squad", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "volley": 0.6,
              "shake": 12, "shake_at": 0.25, "actor": {"pose": "fall", "x": 0.22, "y": 1380, "s": 0.54, "rot": 0.9, "rim": "RED"}},
        "F": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "ground": 1400, "gcol": (8, 8, 12),
              "actor": {"pose": "curl", "x": 0.3, "y": 1388, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "walk_land", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "ground": 1400, "gcol": (8, 8, 12),
              "actor": {"pose": "curl", "x": 0.5, "y": 1388, "s": 0.5, "reach": 0.4, "rim": "AMBER"}},
        "H": {"scene": "interior", "audio": "warm", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 110, (255, 160, 70)]],
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.56, "rim": "AMBER"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل أنقذ ٦٦٩ طفل بهدوء، ومحدش عرف ٥٠ سنة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
