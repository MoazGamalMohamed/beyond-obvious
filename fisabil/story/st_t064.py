# -*- coding: utf-8 -*-
"""FS-T064 — أناتولي بوجورسكي: in 1978 a proton beam passed through his head; he survived for decades. Verified.
Custom accelerator interior (bright beam) + hospital + stand_look. `python st_t064.py sheet OUT.png`."""
import story_engine as E
import story_scenes
from story_engine import S, W, H, CX, INK2


@E.scene("accelerator")
def accelerator(c, t, u, p):
    """A dark lab with a huge machine wall and a thin horizontal particle beam. `beam` in [0,1] fires the ray."""
    E.stage(c, "VOID", ground_y=1440, ground_col=INK2, t=t)
    for x in (W * 0.16, W * 0.84):                                     # machine housings
        S.soft_rect(c, x - 150, 560, x + 150, 1440, (12, 14, 20), 0.96)
        S.soft_rect(c, x - 100, 640, x - 30, 700, (90, 150, 190), 0.3)   # indicator lights
        S.soft_rect(c, x - 100, 760, x - 30, 820, (190, 120, 70), 0.3)
    S.glow(c, CX, 980, 260, (40, 60, 90), 0.3)                        # machine inner glow
    beam = p.get("beam", 0.0)
    if beam > 0.02:                                                   # the thin bright ray straight across
        by = p.get("by", 980)
        S.soft_rect(c, 0, by - 5, W, by + 5, (150, 210, 255), 0.5 * beam)
        S.soft_rect(c, 0, by - 22, W, by + 22, (120, 180, 255), 0.25 * beam, blur=16)
        S.glow(c, p.get("hit", 0.5) * W, by, 90 * beam, (210, 235, 255), 0.8 * beam)   # the strike point
    story_scenes._actor(c, t, u, p.get("actor"))


MAN = {"pose": "stand", "x": 0.5, "y": 1400, "s": 0.56, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T064", "title": "Anatoli Bugorski — 1978", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل دخل راسه في شعاع مسرّع ذرّات بسرعة الضوء تقريبا... وعاش بعدها سنين",
        "١٩٧٨ — أناتولي كان عالم بيصلّح جهاز مسرّع ذرّات ضخم",
        "الأمان باظ، وهو داخل براسه يبص على قطعة جوّه",
        "في اللحظة دي، الشعاع اللي مابيتشافش عدّى في راسه من جنب لجنب",
        "شاف نور أقوى من آلاف الشموس، بس ماحسّش بأي وجع",
        "نص وشّه ورم جامد، والدكاترة اتوقعوا إنه هيموت بسرعة",
        "بس أناتولي ماماتش، نص وشّه بس اتشلّ، وفضل عايش",
        "كمّل شغله في العلم سنين طويلة بعد الحادثة دي",
        "راجل عدّى في راسه إشعاع يقتل في لحظة... وعاش يحكي",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "accelerator", "audio": "hook", "cam": (CX, 980), "beam": 1.0, "hit": 0.5, "by": 960,
              "actor": {"pose": "stand", "x": 0.5, "y": 1400, "s": 0.54, "rim": "COLD"}},
        "B": {"scene": "accelerator", "audio": "calm", "cam": (CX, 1000), "actor": MAN},
        "C": {"scene": "accelerator", "audio": "build", "cam": (CX, 980),
              "actor": {"pose": "reach", "x": 0.5, "y": 1400, "s": 0.56, "reach": 0.3, "rim": "AMBER"}},
        "D": {"scene": "accelerator", "audio": "strike", "cam": (CX, 960), "beam": 1.0, "hit": 0.5, "by": 960,
              "shake": 14, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "stand", "x": 0.5, "y": 1400, "s": 0.56, "fear": 0.5, "rim": "COLD"}},
        "E": {"scene": "accelerator", "audio": "strike", "cam": (CX, 980), "beam": 0.5, "hit": 0.5, "flash": [0.05],
              "actor": {"pose": "stand", "x": 0.5, "y": 1400, "s": 0.56, "fear": 0.6, "rim": "RED"}},
        "F": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "fear": 0.3, "rim": "RED"}},
        "G": {"scene": "hospital", "audio": "build", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "AMBER"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "flash",
              "tease": "بكرة: بنت أنقذت ناس كتير على شط بدرس اتعلّمته في المدرسة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
