# -*- coding: utf-8 -*-
"""FS-A25 — لو حفرت لحد قلب الأرض؟ (Set A). Facts: Earth's inner core is ~5,200 °C, close to the Sun's surface
(~5,500 °C). The deepest hole ever drilled, the Kola Superdeep Borehole, reached 12.26 km: ~0.2% of the 6,371 km
to the centre."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A25", kind="لو", title="أعمق حفرة حفرها البشر… وصلت لحد فين؟ 🕳️",
          hook="لو حفرت لحد قلب الأرض؟", music=_m, credit=_c, lines=lines(
    ("E", "أنا نازلة بالجاروف لقلب الأرض!"),
    ("P", "قلب الأرض سخن… زي سطح الشمس تقريبًا."),
    ("E", "طب البشر وصلوا لفين؟"),
    ("P", "أعمق حفرة في التاريخ… اتناشر كيلو بس."),
    ("P", "يعني دي مش حتى واحد في المِيَّة من السكة!"),
    ("E", "يعني هحتاج جاروف أكبر شوية!"),
))
HEADER = "لو حفرت لحد قلب الأرض؟"
TAIL = 1.4
CAPTION = "البشر حفروا أعمق حفرة في التاريخ… وصلوا لفين من قلب الأرض؟ 🕳️\n#فى_سبيل_العلم #لو #الأرض #علوم"
PIN = "خمّن: أعمق حفرة عمقها كام كيلو؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("قلب الأرض!", "لقلب"),
         props=[P("26cf_fe0f", w=0, x=820, y=540, size=220, anim="shake"), P("1f30d", w="الأرض", x=280, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f525", w="سخن", x=380, y=660, size=260, anim="pulse"),
         P("2600_fe0f", w="الشمس", x=780, y=640, size=260, anim="spin")], number=("٥٢٠٠°", "سخن", 540, 360, 120)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("لفين؟", "لفين"),
         props=[P("1f573_fe0f", w=0, x=820, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f573_fe0f", w="حفرة", x=560, y=700, size=320, anim="pulse")],
         number=("١٢ كم", "اتناشر", 540, 360, 120)),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=560, y=720, size=460, anim="spin")],
         number=("٠٫٢٪", "واحد", 540, 340, 120), arrow=("السكة", 560, 520, 860, 300)),
    dict(shot="react", who="E", mood="smug", bg="burst3", sticker=("جاروف أكبر!", "جاروف"),
         props=[P("26cf_fe0f", w="جاروف", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
