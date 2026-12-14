# -*- coding: utf-8 -*-
"""FS-A112 — الفضاء ريحته زي اللحمة المشوية! 🚀 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A112", kind="معلومة", title="الفضاء ريحته زي اللحمة المشوية! 🚀", hook="الفضاء ريحته زي اللحمة المشوية",
          music=_m, credit=_c, lines=lines(
    ("E", "الفضاء مفيهوش هوا… إزاي له ريحة؟"),
    ("P", "رواد الفضاء لما بيرجعوا من برّه المحطة… بيشمّوا ريحة غريبة على البدلة."),
    ("P", "بيقولوا إنها زي اللحمة المشوية… أو المعدن السخن."),
    ("E", "ريحة كباب في الفضاء؟!"),
    ("P", "العلماء شايفين إنها من ذرات أكسجين بتلزق في البدلة… وتتفاعل لما تدخل."),
    ("E", "يبقى رواد الفضاء دايمًا جعانين!"),
))
HEADER = "الفضاء ريحته زي اللحمة المشوية"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الفضاء ريحته زي اللحمة المشوية! 🚀\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "الفضاء ريحته زي اللحمة المشوية… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الفضاء مفيهوش هوا", "الفضاء"), props=[P("1f680", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f680", w="الفضاء", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f525", w="السخن", x=540, y=720, size=250, anim="bob")], labels=[("أو المعدن السخن", "أو", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("كباب في الفضاء", "ريحة"), props=[P("1f680", w="الفضاء", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f52c", w="العلماء", x=540, y=720, size=250, anim="bob")], labels=[("وتتفاعل لما تدخل", "وتتفاعل", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الفضاء دايمًا جعانين", "يبقى"), confetti="يبقى", props=[P("1f680", w="الفضاء", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
