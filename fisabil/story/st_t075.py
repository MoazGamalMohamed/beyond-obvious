# -*- coding: utf-8 -*-
"""FS-T075 — دانيل بالينجي: fell into a canyon with a broken pelvis (2006); her dog Taz stayed the night then ran
for help. Verified. Library canyon + a small dog (inline) + crevasse + stand_look. `python st_t075.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, GOLD, col, seg, eout, lerp


@E.scene("canyon_dog")
def canyon_dog(c, t, u, p):
    """The canyon with the fallen runner plus a small dog. `dog_x` places the dog; `run` in [0,1] makes it trot
    (legs swing); `dog_rim` tints it. The runner is the beat `actor`."""
    E.SCENES["canyon"](c, t, u, {k: v for k, v in p.items() if k in ("gap", "boulder", "bpos", "actor")})
    run = p.get("run", 0.0)
    dx = lerp(p.get("dog_from", 0.5), p.get("dog_x", 0.5), eout(seg(u, 0.2, 2.0))) * W if run else p.get("dog_x", 0.5) * W
    dy = p.get("dog_y", 1330); gait = 10 * math.sin(t * 9) * run
    def dog(cc):
        cc.drawOval(skia.Rect.MakeLTRB(dx - 46, dy - 34, dx + 40, dy + 6), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))   # body
        cc.drawOval(skia.Rect.MakeLTRB(dx + 30, dy - 54, dx + 72, dy - 14), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))  # head
        cc.drawPath(skia.Path().addPoly([skia.Point(dx + 44, dy - 54), skia.Point(dx + 40, dy - 74), skia.Point(dx + 58, dy - 58)], True) or skia.Path(),
                    skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))                                                          # ear
        tp = skia.Path(); tp.moveTo(dx - 46, dy - 20); tp.quadTo(dx - 80, dy - 50 + 16 * math.sin(t * 6), dx - 74, dy - 6)     # tail
        cc.drawPath(tp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, StrokeCap=skia.Paint.kRound_Cap, Color=col(S.N.WHITE)))
        lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, StrokeCap=skia.Paint.kRound_Cap, Color=col(S.N.WHITE))
        for i, lx in enumerate((dx - 34, dx - 14, dx + 14, dx + 30)):                                                          # four legs
            sw = gait if i % 2 else -gait
            lg = skia.Path(); lg.moveTo(lx, dy + 2); lg.lineTo(lx + sw, dy + 44); cc.drawPath(lg, lp)
    drim = p.get("dog_rim", GOLD)
    drim = story_scenes.RIMS.get(drim, GOLD) if isinstance(drim, str) else drim
    S.silo(c, dog, rim=drim, rim_a=0.5, tint=(10, 9, 8))


RUNNER = {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.52, "rim": "COLD"}
SPEC = {
    "pre": "FS-T075", "title": "Danelle Ballengee — 2006", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست وقعت في واد صخري مكسورة ماتقدرش تتحرك... وكلبها جري ساعات يجيبلها حد ينقذها",
        "٢٠٠٦ — دانيل، عدّاءة محترفة، طلعت تجري في جبال صخرية مع كلبها",
        "اتزحلقت على تلج مستخبي، ووقعت مترات كتير في واد عميق",
        "حوضها اتكسر، وبقت ماتقدرش تمشي ولا تزحف كتير",
        "الليل جه، والبرد نزل، ومحدش عارف مكانها",
        "كلبها فضل جنبها الليل كله يدفّيها بجسمه",
        "الصبح، الكلب جري كيلومترات لحد ما وصل ناس، وفضل ينبح",
        "الناس حسّوا إن فيه حاجة غلط، ومشيوا ورا الكلب للمكان",
        "الكلب ودّى الإنقاذ لصاحبته، وأنقذ حياتها في آخر لحظة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "canyon_dog", "audio": "hook", "cam": (CX, 1120), "dog_x": 0.62, "dog_y": 1300,
              "actor": RUNNER},
        "B": {"scene": "canyon_dog", "audio": "calm", "cam": (CX, 1000), "dog_x": 0.62, "dog_y": 1330,
              "actor": {"pose": "stand", "x": 0.4, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "canyon", "audio": "strike", "cam": (CX, 1080), "boulder": True, "shake": 18, "shake_at": 0.3,
              "flash": [0.1], "actor": {"pose": "fall", "x": 0.5, "y": 1180, "s": 0.5, "rot": 0.8, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1120), "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.52, "fear": 0.5, "rim": "RED"}},
        "E": {"scene": "canyon_dog", "audio": "quiet", "cam": (CX, 1140), "dog_x": 0.56, "dog_y": 1270,
              "actor": RUNNER},
        "F": {"scene": "canyon_dog", "audio": "quiet", "cam": (CX, 1120), "dog_x": 0.57, "dog_y": 1270, "dog_rim": "AMBER",
              "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.52, "rim": "AMBER"}},
        "G": {"scene": "canyon_dog", "audio": "build", "cam": (CX, 1080), "run": 1.0, "dog_from": 0.4, "dog_x": 0.7,
              "dog_y": 1330, "actor": None},
        "H": {"scene": "canyon_dog", "audio": "rise", "cam": (CX, 1080), "run": 1.0, "dog_from": 0.3, "dog_x": 0.72,
              "dog_y": 1330, "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.44, "y": 1360, "s": 0.56, "rim": "GOLD"}], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: جاسوس واحد خدع جيش كامل، وغيّر مصير حرب"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
