# -*- coding: utf-8 -*-
"""FS-A38 — لو لبست جناحات على قمر تيتان؟ (Set A; Jan 13). Facts: Saturn's moon Titan has a nitrogen atmosphere ~1.5x
Earth's surface pressure and ~4x the density, with gravity 0.14 g (weaker than our Moon's 0.17 g), so human-powered
flapping flight would be possible; surface ~-179 C."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A38", kind="لو", title="لو لبست جناحات على قمر تيتان… تطير؟ 🪽", hook="لو لبست جناحات؟",
          music=_m, credit=_c, lines=lines(
    ("E", "نِفْسي أطير بجناحات… زي العصفورة!"),
    ("P", "على الأرض صعب… بس فيه قمر اسمه تيتان، الطيران فيه سهل!"),
    ("P", "الهوا هناك تقيل أوي… والجاذبية أضعف من القمر بتاعنا."),
    ("E", "يعني أربط جناحات في إيدي وأرفرف؟"),
    ("P", "أيوه… بس البرد هناك تحت الصفر بمِيَّة وتمانين درجة!"),
    ("E", "خلاص… هلبس جاكيت وأطير على طول!"),
))
HEADER = "لو لبست جناحات؟"
TAIL = 1.4
CAPTION = "فيه مكان في المجموعة الشمسية تقدر تطير فيه بجناحات وإيدك بس… فين؟ 🪽\n#فى_سبيل_العلم #لو #فضاء #زحل"
PIN = "لو قدرت تطير بإيدك… أول حتة تروحها فين؟ 🕊️👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="up", sticker=("نِفْسي أطير!", "أطير"),
         props=[P("1f426", w=0, x=820, y=520, size=240, anim="fly")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f7e0", w="تيتان", x=540, y=720, size=360, anim="spin"),
         P("1fa90", w="قمر", x=820, y=420, size=200, anim="bob")], labels=[("تيتان", "تيتان", 540, 360)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f4a8", w="تقيل", x=360, y=720, size=260, anim="pulse"),
         P("1f315", w="القمر", x=780, y=720, size=220, anim="bob")], labels=[("هوا تقيل", "الهوا", 360, 1000)]),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst2", sticker=("أرفرف؟!", "وأرفرف"),
         props=[P("1fabd", w="جناحات", x=820, y=560, size=230, anim="swing")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f976", w="البرد", x=540, y=720, size=330, anim="shake")],
         number=("−١٧٩°", "بمِيَّة", 540, 380, 140)),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("هطير!", "وأطير"),
         props=[P("1f9e5", w="جاكيت", x=820, y=560, size=230, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
