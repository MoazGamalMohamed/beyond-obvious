# -*- coding: utf-8 -*-
"""FS-A16 — لو الشمس قد برتقانة؟ (Set A, scale model). Facts: Sun 1.39 million km -> an 8 cm orange (scale
1:17 billion). Earth (12,742 km) -> ~0.7 mm, a grain of sand, ~8.6 m away. Proxima Centauri (4.24 light-years)
-> ~2,300-2,900 km away for an 8-10 cm orange, roughly Cairo to southern/central Germany (Munich ~2,600 km,
Berlin ~2,900 km)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A16", kind="لو", title="لو الشمس قد برتقانة… أقرب نجم هيبقى فين؟ 🍊",
          hook="لو الشمس قد برتقانة؟", music=_m, credit=_c, lines=lines(
    ("E", "لو الشمس بقت قد برتقانة… الأرض هتبقى قد إيه؟"),
    ("P", "حباية رمل صغيرة… بعيدة عنها حوالي عشرة متر."),
    ("E", "حباية رمل؟! طب وأقرب نجم؟"),
    ("P", "برتقانة تانية… على بعد أكتر من ألفين كيلو."),
    ("P", "يعني لو الشمس في مصر… النجم اللي جنبها هيكون في ألمانيا!"),
    ("E", "يعني الفضاء ده… فاضي بالشكل ده؟!"),
))
HEADER = "لو الشمس قد برتقانة؟"
TAIL = 1.4
CAPTION = "لو صغّرنا الشمس لحد ما تبقى قد برتقانة… أقرب نجم هيبقى فين؟ 🍊\n#فى_سبيل_العلم #لو #الفضاء #علوم"
PIN = "كنت متخيل الفضاء فاضي للدرجة دي؟ 🌌👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", sticker=("قد برتقانة!", "برتقانة"),
         props=[P("1f34a", w="برتقانة", x=820, y=540, size=240, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f34a", w=0, x=300, y=640, size=240, anim="pulse"),
         P("1f30d", w="رمل", x=820, y=660, size=50, anim="pop")], arrow=("رمل", 815, 640, 860, 980),
         number=("~١٠ متر", "عشرة", 560, 360, 120)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("حباية رمل؟!", "حباية"),
         props=[P("2b50", w="نجم", x=820, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f34a", w="برتقانة", x=760, y=640, size=220, anim="pulse")],
         number=("+٢٠٠٠ كم", "ألفين", 540, 360, 120)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f5fa_fe0f", w="مصر", x=560, y=700, size=420, anim="pop"),
         P("1f34a", w="مصر", x=700, y=820, size=80, anim="pulse"), P("1f34a", w="ألمانيا", x=440, y=560, size=80, anim="pulse")],
         labels=[("مصر", "مصر", 760, 940), ("ألمانيا", "ألمانيا", 400, 440)]),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst3", sticker=("فاضي!", "فاضي"),
         props=[P("1f30c", w="الفضاء", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
