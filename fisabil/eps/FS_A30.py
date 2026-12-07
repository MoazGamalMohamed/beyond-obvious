# -*- coding: utf-8 -*-
"""FS-A30 — لو كل البشر وقفوا جنب بعض؟ (Set A; Jan 5). Facts: ~8.1-8.2 billion people; packed 4 per square metre
(a dense standing crowd) they need ~2,050 km^2, less than Cairo Governorate's ~3,085 km^2 — the rest of the planet
would be empty."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A30", kind="لو", title="لو كل البشر وقفوا جنب بعض… محتاجين مساحة قد إيه؟ 👥",
          hook="كل البشر في مكان واحد؟", music=_m, credit=_c, lines=lines(
    ("E", "لو جمعنا كل البشر في مكان واحد… محتاجين قارة!"),
    ("P", "لأ… لو الناس وقفوا جنب بعض زي الأتوبيس الزحمة…"),
    ("P", "كل البشر هياخدوا مساحة أصغر من محافظة واحدة في مصر!"),
    ("E", "تمانية مليار في محافظة واحدة؟! مستحيل!"),
    ("P", "والكوكب كله حواليهم فاضي تمامًا!"),
    ("E", "يعني زحمة… زي كل يوم بالظبط!"),
))
HEADER = "كل البشر في مكان واحد؟"
TAIL = 1.4
CAPTION = "لو جمعنا كل البشر واقفين جنب بعض… محتاجين مساحة قد إيه؟ 👥\n#فى_سبيل_العلم #لو #أرقام #القاهرة"
PIN = "لو الدنيا كلها فضيت يوم واحد… تروح فين الأول؟ 🌍👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("كل البشر!", "البشر"),
         props=[P("1f465", w=0, x=820, y=520, size=260, anim="bob"), P("1f30d", w="قارة", x=250, y=560, size=210, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9cd", w="الناس", x=380, y=760, size=200, anim="pop"),
         P("1f9cd", w="الناس", x=520, y=760, size=200, anim="pop"), P("1f9cd", w="وقفوا", x=660, y=760, size=200, anim="pop"),
         P("1f9cd", w="وقفوا", x=800, y=760, size=200, anim="pop"), P("1f68c", w="الأتوبيس", x=590, y=560, size=220, anim="drop")],
         labels=[("٤ في المتر", "الزحمة", 590, 380)]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f3d9_fe0f", w="محافظة", x=540, y=720, size=380, anim="grow")],
         labels=[("أصغر من القاهرة!", "مصر", 540, 380)], kick="أصغر"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("٨ مليار!", "تمانية"),
         props=[P("1f92f", w="مستحيل", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="والكوكب", x=540, y=720, size=420, anim="spin")],
         labels=[("فاضي!", "فاضي", 540, 380)]),
    dict(shot="react", who="E", mood="deadpan", bg="burst3", sticker=("زي كل يوم!", "يوم"),
         props=[P("1f697", w="زحمة", x=820, y=560, size=220, anim="shake"), P("1f6a6", w="بالظبط", x=250, y=560, size=180, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
