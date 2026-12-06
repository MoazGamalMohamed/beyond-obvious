# -*- coding: utf-8 -*-
"""FS-B24 — ريحة المطر جاية منين؟ (Set B). Facts: the earthy 'petrichor' smell is mostly geosmin, made by soil
bacteria (Streptomyces); raindrops hitting dry ground fling it into the air as aerosols (MIT, 2015). Humans detect
geosmin at a few parts per trillion: one drop in a large swimming pool, far below what sharks need for blood
(~1 part per million)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B24", kind="ليه", title="ريحة المطر جاية منين؟ مش من المطر 🌧️",
          hook="ريحة المطر جاية منين؟", music=_m, credit=_c, lines=lines(
    ("E", "ريحة المطر دي تجنن!"),
    ("P", "دي مادة بتطلعها بكتيريا في التراب… والمطر بيطيّرها في الهوا."),
    ("E", "بكتيريا؟! وأنا بشمها بمزاج كده؟"),
    ("P", "ومناخيرك حساسة ليها أوي… تشمها حتى لو نقطة واحدة منها في حمام سباحة كبير."),
    ("P", "يعني مناخيرك في الريحة دي… أشطر من سمك القرش في ريحة الدم."),
    ("E", "يعني أنا أحسن من القرش في حاجة… أخيرًا!"),
))
HEADER = "ريحة المطر جاية منين؟"
TAIL = 1.4
CAPTION = "ريحة المطر اللي بتحبها… جاية من بكتيريا في التراب 🌧️\n#فى_سبيل_العلم #هل_تعلم #علوم #الطبيعة"
PIN = "بتحب ريحة المطر؟ 🌧️👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", sticker=("ريحة المطر!", "المطر"),
         props=[P("1f327_fe0f", w="المطر", x=820, y=520, size=240, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9a0", w="بكتيريا", x=380, y=700, size=240, anim="pulse"),
         P("1f327_fe0f", w="والمطر", x=780, y=520, size=240, anim="bob")]),
    dict(shot="react", who="E", mood="disgust", bg="burst2", sticker=("بكتيريا؟!", "بكتيريا"),
         props=[P("1f9a0", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f443", w="ومناخيرك", x=380, y=660, size=240, anim="pulse"),
         P("1f3ca", w="سباحة", x=780, y=680, size=240, anim="bob")], labels=[("نقطة في حمام سباحة", "نقطة", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f443", w="مناخيرك", x=380, y=660, size=240, anim="pop"),
         P("1f988", w="القرش", x=780, y=680, size=260, anim="bob")], kick="أشطر"),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("أحسن من القرش!", "القرش"),
         props=[P("1f988", w="القرش", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
