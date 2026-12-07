# -*- coding: utf-8 -*-
"""FS-A17 — لو عشت على المريخ؟ (Set A). Facts: a Mars year = 687 Earth days (~1.9 years); surface gravity 38% of
Earth's (you jump ~2.6 times higher); a Mars day (sol) = 24 h 39 min, ~40 min longer than ours."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A17", kind="لو", title="لو عشت على المريخ… عيد ميلادك هييجي إمتى؟ 🎂",
          hook="لو عشت على المريخ؟", music=_m, credit=_c, lines=lines(
    ("E", "هسكن على المريخ… وأعمل عيد ميلادي هناك!"),
    ("P", "هتستنى كتير… سنة المريخ تقريبًا سنتين من سنينا."),
    ("E", "يعني عيد ميلادي كل سنتين؟!"),
    ("P", "آه… بس هتنط أعلى بمرتين ونص، عشان الجاذبية هناك أضعف."),
    ("P", "واليوم هناك أطول من يومنا بحوالي أربعين دقيقة."),
    ("E", "يعني نوم أكتر… وعيد ميلاد كل فين وفين؟ صفقة حلوة!"),
))
HEADER = "لو عشت على المريخ؟"
TAIL = 1.4
CAPTION = "لو عشت على المريخ… هتحتفل بعيد ميلادك كل قد إيه؟ 🎂\n#فى_سبيل_العلم #لو #المريخ #الفضاء"
PIN = "تروح المريخ ولا تفضل هنا؟ 🔴👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("على المريخ!", "المريخ"),
         props=[P("1f534", w="المريخ", x=820, y=520, size=220, anim="spin"), P("1f382", w="ميلادي", x=280, y=580, size=200, anim="pop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f534", w=0, x=540, y=680, size=320, anim="spin"),
         P("1f4c5", w="سنتين", x=820, y=440, size=180, anim="pop")], number=("٦٨٧ يوم", "سنة", 540, 330, 110)),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("كل سنتين؟!", "سنتين"),
         props=[P("1f382", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="desert", who="P", props=[P("1f938", w="هتنط", x=560, y=640, size=280, anim="swing")],
         number=("×٢٫٥", "بمرتين", 820, 360, 120)),
    dict(shot="scene", bg="space", who="P", props=[P("1f319", w="واليوم", x=420, y=660, size=240, anim="bob"),
         P("23f0", w="أربعين", x=780, y=660, size=220, anim="shake")], number=("+٤٠ دقيقة", "أربعين", 540, 360, 110)),
    dict(shot="react", who="E", mood="smug", arms="hips", bg="burst3", sticker=("صفقة حلوة!", "صفقة"),
         props=[P("1f634", w="نوم", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
