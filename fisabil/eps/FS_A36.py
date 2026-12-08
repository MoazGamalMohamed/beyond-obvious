# -*- coding: utf-8 -*-
"""FS-A36 — أكبر حيوان عاش في التاريخ (Set A; Jan 11). Facts: the blue whale (up to ~30 m, up to ~150-190 t) is the
heaviest animal known, heavier than the largest dinosaurs; its heart weighs ~180 kg (a motorbike) and during deep
dives beats as slowly as 2 times a minute (Goldbogen et al. 2019, PNAS)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A36", kind="لو", title="أكبر حيوان عاش في التاريخ… لسه عايش؟ 🐋", hook="أكبر حيوان في التاريخ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أكبر حاجة عاشت على الأرض… أكيد ديناصور!"),
    ("P", "لأ… ده الحوت… ولسه موجود في البحر!"),
    ("P", "أطول من أتوبيسين ورا بعض… وأتقل من أي ديناصور اتعرف."),
    ("E", "طب وقلبه؟ أكيد زي البيت!"),
    ("P", "قلبه وزن موتوسيكل… وساعات بيدق اتنين بس في الدقيقة!"),
    ("E", "مرتين بس؟! قلبي بيدق أسرع من كده وأنا نايمة!"),
))
HEADER = "أكبر حيوان في التاريخ؟"
TAIL = 1.4
CAPTION = "أكبر حيوان عاش على الأرض من أول التاريخ… لسه عايش معانا؟ 🐋\n#فى_سبيل_العلم #حيوانات #البحر #ديناصورات"
PIN = "قلبك بيدق كام مرة في الدقيقة؟ عدّ وقولنا ❤️👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("ديناصور!", "ديناصور"),
         props=[P("1f996", w=0, x=820, y=520, size=260, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f40b", w="الحوت", x=540, y=720, size=440, anim="swing")],
         labels=[("الحوت الأزرق", "الحوت", 540, 360)], kick="الحوت"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f68c", w="أتوبيسين", x=320, y=720, size=230, anim="pop"),
         P("1f68c", w="أتوبيسين", x=560, y=720, size=230, anim="pop"), P("1f996", w="ديناصور", x=820, y=760, size=170, anim="bob")],
         number=("٣٠ متر", "أطول", 540, 380, 130)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("زي البيت؟!", "البيت"),
         props=[P("2764_fe0f", w="وقلبه", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2764_fe0f", w="قلبه", x=360, y=720, size=280, anim="pulse"),
         P("1f3cd_fe0f", w="موتوسيكل", x=780, y=720, size=260, anim="pop")], number=("٢ دقة/دقيقة", "اتنين", 540, 380, 110)),
    dict(shot="react", who="E", mood="deadpan", bg="burst3", sticker=("مرتين بس؟!", "مرتين"),
         props=[P("1f634", w="نايمة", x=820, y=560, size=210, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
