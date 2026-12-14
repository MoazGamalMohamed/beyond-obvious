# -*- coding: utf-8 -*-
"""FS-A73 — هتلف حوالين الأرض أربع مرات… على رجلك! 👣 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A73", kind="معلومة", title="هتلف حوالين الأرض أربع مرات… على رجلك! 👣", hook="هتلف حوالين الأرض أربع مرات… على رجلك",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا بمشي كتير… بس مش قد كده!"),
    ("P", "الإنسان العادي بيمشي في عمره حوالي مِيت وخمسين ألف كيلو."),
    ("P", "ده يلف حوالين الأرض قرابة أربع مرات!"),
    ("E", "كل ده من البيت للشغل؟"),
    ("P", "ومن الأوضة للتلاجة كمان… كل خطوة بتتحسب."),
    ("E", "يبقى رحلة التلاجة دي رياضة رسمي!"),
))
HEADER = "هتلف حوالين الأرض أربع مرات… على رجلك"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "هتلف حوالين الأرض أربع مرات… على رجلك! 👣\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "هتلف حوالين الأرض أربع مرات… على رجلك… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أنا بمشي كتير", "أنا"), props=[P("1f463", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ميت", number=("مِيت وخمسين ألف", "ميت", 540, 380, 120), props=[P("1f463", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("البيت للشغل", "كل"), props=[P("1f3e0", w="البيت", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f463", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("دي رياضة رسمي", "يبقى"), confetti="يبقى", props=[P("1f463", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
