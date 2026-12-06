# -*- coding: utf-8 -*-
"""FS-A19 — لو البرق ضربك؟ (Set A, true story). Facts: roughly 90% of people struck by lightning survive (US
CDC/NWS). Strikes can leave fern-like 'Lichtenberg figures' on the skin. US park ranger Roy Sullivan was struck
7 times between 1942 and 1977 and survived all of them (Guinness World Record)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A19", kind="لو", title="واحد اتضرب بالبرق سبع مرات… وعاش ⚡",
          hook="لو البرق ضربك؟", music=_m, credit=_c, lines=lines(
    ("E", "البرق لو ضربني… خلاص كده؟"),
    ("P", "مش شرط… تقريبًا تسعة من كل عشرة بيعيشوا."),
    ("E", "بجد؟! طب وبيبقى فيه أثر؟"),
    ("P", "ساعات بيسيب رسمة على الجلد… شبه فروع الشجر."),
    ("P", "وفيه حارس غابات أمريكاني اتضرب بالبرق سبع مرات… وعاش."),
    ("E", "سبع مرات؟! ده الراجل ده محبوب السما!"),
))
HEADER = "لو البرق ضربك؟"
TAIL = 1.4
CAPTION = "حارس غابات اتضرب بالبرق سبع مرات وعاش… إزاي؟ ⚡\n#فى_سبيل_العلم #قصة_حقيقية #علوم #البرق"
PIN = "بتخاف من البرق والرعد؟ ⛈️👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("البرق!", "البرق"),
         props=[P("1f329_fe0f", w=0, x=820, y=500, size=240, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("26a1", w="بيعيشوا", x=760, y=600, size=240, anim="pulse")],
         number=("٩ من ١٠", "تسعة", 480, 600, 130)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أثر؟", "أثر"),
         props=[P("1f50d", w="أثر", x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f343", w="رسمة", x=420, y=660, size=260, anim="bob"),
         P("1f33f", w="الشجر", x=760, y=660, size=260, anim="bob")], labels=[("رسمة على الجلد", "رسمة", 540, 360)]),
    dict(shot="scene", bg="night", who="P", props=[P("1f332", w="غابات", x=320, y=700, size=260, anim="pop"),
         P("26a1", w="اتضرب", x=700, y=520, size=220, anim="shake"), P("1f9d1", w="وعاش", x=720, y=780, size=200, anim="bob")],
         number=("×٧", "سبع", 820, 330, 130)),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst3", sticker=("محبوب السما!", "محبوب"),
         props=[P("2764_fe0f", w="محبوب", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
