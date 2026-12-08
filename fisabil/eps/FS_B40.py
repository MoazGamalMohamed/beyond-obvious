# -*- coding: utf-8 -*-
"""FS-B40 — ليه أكل الطيارة طعمه بايخ؟ (Set B; Jan 15). Facts (Fraunhofer IBP for Lufthansa, 2010): in dry, low-pressure cabin
air perceived saltiness and sweetness drop by about 30%; umami is barely affected, so tomato juice tastes better in
flight; loud engine noise also dulls sweet taste (Yan & Dando 2015)."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B40", kind="ليه", title="ليه أكل الطيارة طعمه بايخ؟ ✈️", hook="أكل الطيارة ماسخ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أكل الطيارة ده ماسخ أوي… ده مالوش طعم!"),
    ("P", "مش الأكل… لسانِك هو اللي اتغير في الهوا!"),
    ("P", "الهوا هناك ناشف والضغط واطي… فطعم الملح والسكر بيضعف حوالي التلت!"),
    ("E", "طب والطماطم؟ ليه طعمها بيحلو في الطيارة؟"),
    ("P", "عشان طعم الطماطم مش بيتأثر بالهوا الناشف… فبيطلع أحلى!"),
    ("E", "خلاص… هاخد طماطم في الشنطة!"),
))
HEADER = "أكل الطيارة ماسخ؟"
TAIL = 1.4
CAPTION = "أكل الطيارة مش وحش… لسانك هو اللي بيتغير فوق السحاب ✈️\n#فى_سبيل_العلم #ليه #سفر #أكل"
PIN = "إيه أوحش أكل أكلته في طيارة؟ ✈️👇"
BEATS = [
    dict(shot="hook", who="E", mood="angry", arms="hips", sticker=("مالوش طعم!", "طعم"),
         props=[P("2708_fe0f", w=0, x=820, y=500, size=240, anim="fly"), P("1f371", w="أكل", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f445", w="لسانِك", x=540, y=720, size=300, anim="pulse")],
         labels=[("لسانك اتغير!", "اتغير", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9c2", w="الملح", x=360, y=720, size=230, anim="shake"),
         P("1f36c", w="والسكر", x=780, y=720, size=220, anim="shake")], number=("− ٣٠٪", "التلت", 540, 380, 150), kick="التلت"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("والطماطم؟", "والطماطم"),
         props=[P("1f345", w="والطماطم", x=820, y=560, size=220, anim="pop"), P("1f964", w="طعمها", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f345", w="الطماطم", x=540, y=720, size=300, anim="grow")],
         labels=[("أحلى في الجو!", "أحلى", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("طماطم في الشنطة!", "طماطم"),
         props=[P("1f45c", w="الشنطة", x=820, y=560, size=220, anim="bob"), P("1f345", w="طماطم", x=250, y=560, size=200, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
