# -*- coding: utf-8 -*-
"""FS-A45 — في كوكب بيمطّر ألماظ (Set A; Jan 20). Facts: deep inside Neptune and Uranus, extreme pressure splits methane and
squeezes the carbon into diamond that sinks toward the core ("diamond rain"), reproduced with lasers in the lab
(Kraus et al. 2017, Nature Astronomy); the interior is thousands of degrees hot."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A45", kind="لو", title="في كوكب بيمطّر ألماظ… فين؟ 💎", hook="مطر ألماظ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ياريت السما تمطر ألماظ… كنت هجمع شوال!"),
    ("P", "فيه كوكب اسمه نبتون… بيمطر ألماظ بجد!"),
    ("P", "الضغط هناك رهيب… بيعصر الكربون ويحوله ألماظ!"),
    ("E", "طب يلا نروح نلم شوية!"),
    ("P", "مستحيل… الألماظ بينزل في قلب الكوكب، وسط حرارة آلاف الدرجات!"),
    ("E", "خلاص… الخاتم الفالصو أحسن وأرخص!"),
))
HEADER = "مطر ألماظ؟"
TAIL = 1.4
CAPTION = "في كوكب السما فيه بتمطّر ألماظ بجد… بس محدش يقدر يلمّه 💎\n#فى_سبيل_العلم #فضاء #نبتون #ألماظ"
PIN = "لو أمطرت ألماظ عندك… هتعمل إيه بيه؟ 💎👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("مطر ألماظ!", "ألماظ"),
         props=[P("1f48e", w=0, x=820, y=500, size=240, anim="drop"), P("1f4b0", w="شوال", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1fa90", w="نبتون", x=380, y=720, size=280, anim="spin"),
         P("1f48e", w="بيمطر", x=780, y=700, size=220, anim="drop")], labels=[("نبتون", "نبتون", 540, 380)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f48e", w="ألماظ", x=540, y=720, size=320, anim="grow")],
         labels=[("ضغط رهيب!", "رهيب", 540, 380)], kick="رهيب"),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("يلا نروح!", "نروح"),
         props=[P("1f680", w="نروح", x=820, y=560, size=220, anim="fly")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f525", w="حرارة", x=380, y=720, size=260, anim="pulse"),
         P("1f48e", w="قلب", x=780, y=720, size=220, anim="drop")], labels=[("مستحيل!", "مستحيل", 540, 380)]),
    dict(shot="react", who="E", mood="deadpan", bg="burst3", sticker=("الفالصو أحسن!", "الفالصو"),
         props=[P("1f48d", w="الخاتم", x=820, y=560, size=220, anim="spin")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
