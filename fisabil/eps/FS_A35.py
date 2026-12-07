# -*- coding: utf-8 -*-
"""FS-A35 — حبات الرمل ولا النجوم؟ (Set A; Jan 10). Facts: estimates of all sand grains on Earth's beaches and deserts
are ~10^18-10^19 (Univ. of Hawaii ~7.5x10^18); stars in the observable universe ~10^22-10^24, so thousands or
more stars for every grain."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A35", kind="لو", title="حبات الرمل ولا النجوم… مين أكتر؟ ✨", hook="الرمل ولا النجوم؟",
          music=_m, credit=_c, lines=lines(
    ("E", "حبات الرمل في الدنيا أكتر من أي حاجة!"),
    ("P", "رمل كل الشطوط والصحاري… عدد ضخم أوي."),
    ("P", "بس النجوم اللي في الكون… أكتر منه بكتير!"),
    ("E", "أكتر من الرمل؟! أنا مش مصدقة!"),
    ("P", "لكل حباية رمل على الأرض… فيه نجوم بالآلاف!"),
    ("E", "طب أنا عندي رملة في الجزمة… يعني معايا كام نجمة؟"),
))
HEADER = "الرمل ولا النجوم؟"
TAIL = 1.4
CAPTION = "كل رمل الشطوط والصحاري… ولا النجوم اللي في الكون؟ مين أكتر؟ ✨\n#فى_سبيل_العلم #لو #فضاء #أرقام"
PIN = "قبل ما تتفرج: رأيك الرمل أكتر ولا النجوم؟ 🏖️✨👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="hips", sticker=("الرمل أكتر!", "الرمل"),
         props=[P("1f3d6_fe0f", w=0, x=820, y=520, size=260, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3d6_fe0f", w="الشطوط", x=380, y=740, size=280, anim="pop"),
         P("1f3dc_fe0f", w="والصحاري", x=780, y=740, size=280, anim="pop")], labels=[("ضخم أوي!", "ضخم", 540, 380)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30c", w="النجوم", x=540, y=720, size=420, anim="grow")],
         labels=[("أكتر بكتير!", "بكتير", 540, 360)], kick="بكتير"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("مش مصدقة!", "مصدقة"),
         props=[P("2728", w="الرمل", x=820, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("2b50", w="نجوم", x=360, y=660, size=200, anim="pulse"),
         P("2b50", w="بالآلاف", x=720, y=620, size=180, anim="pulse"), P("1f31f", w="بالآلاف", x=560, y=860, size=200, anim="pop")],
         number=("× ١٠٠٠", "بالآلاف", 540, 380, 140)),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("كام نجمة؟", "نجمة"),
         props=[P("1f45f", w="الجزمة", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
