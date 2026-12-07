# -*- coding: utf-8 -*-
"""FS-A50 — قلبك هيدق كام مرة في عمرك؟ (Set A; Jan 25). Facts: at ~70 beats a minute the heart beats ~100,000 times a day, so
about 3 billion times in 80 years; it pumps ~7,000 litres a day, roughly 150-200 million litres in a lifetime (60-80
Olympic pools)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A50", kind="لو", title="قلبك هيدق كام مرة في عمرك؟ ❤️", hook="قلبك هيدق كام مرة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قلبي هيدق كام مرة في عمري كله؟"),
    ("P", "قلبِك بيدق أكتر من مِيَّة ألف مرة في اليوم!"),
    ("P", "ولو عشتي تمانين سنة… هيدق حوالي تلاتة مليار مرة!"),
    ("E", "تلاتة مليار؟! ومن غير ما يقف؟"),
    ("P", "وطول عمرِك… هيضخ دم يملا أكتر من خمسين حمام سباحة!"),
    ("E", "خلاص… هسيبه يرتاح شوية وأنام!"),
))
HEADER = "قلبك هيدق كام مرة؟"
TAIL = 1.4
CAPTION = "قلبك من ساعة ما اتولدت مابيرتاحش… تفتكر هيدق كام مرة في عمرك كله؟ ❤️\n#فى_سبيل_العلم #جسمك #قلب #أرقام"
PIN = "حط إيدك على قلبك وعدّ عشر لحظات… كام دقة؟ ❤️👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("كام مرة؟", "كام"),
         props=[P("2764_fe0f", w=0, x=820, y=500, size=240, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f493", w="قلبِك", x=540, y=720, size=300, anim="pulse")],
         number=("+١٠٠٠٠٠ / يوم", "مِيَّة", 540, 380, 110)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f475", w="تمانين", x=360, y=720, size=240, anim="bob"),
         P("2764_fe0f", w="مليار", x=780, y=720, size=240, anim="pulse")], number=("٣ مليار", "تلاتة", 540, 380, 150), kick="مليار"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("من غير ما يقف؟!", "يقف"),
         props=[P("1f493", w="مليار", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa78", w="دم", x=360, y=720, size=220, anim="drop"),
         P("1f3ca", w="حمام", x=780, y=720, size=260, anim="bob")], number=("+٥٠ حمام سباحة", "خمسين", 540, 380, 110)),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("يرتاح شوية!", "يرتاح"),
         props=[P("1f634", w="وأنام", x=820, y=560, size=220, anim="bob"), P("2764_fe0f", w="هسيبه", x=250, y=560, size=190, anim="pulse")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
