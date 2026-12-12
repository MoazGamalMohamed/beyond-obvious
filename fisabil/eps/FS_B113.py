# -*- coding: utf-8 -*-
"""FS-B113 — ليه الكلب بيلف حوالين نفسه قبل ما ينام؟ 🐕 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B113", kind="ليه", title="ليه الكلب بيلف حوالين نفسه قبل ما ينام؟ 🐕", hook="ليه الكلب بيلف حوالين!",
          music=_m, credit=_c, lines=lines(
    ("E", "الكلب بيلف ويلف… وبعدين ينام! بيعمل إيه؟"),
    ("P", "العلماء شايفين إن أجداده كانوا بيناموا في الحشيش… فكانوا بيلفّوا عشان يفرشوا مكان مريح."),
    ("P", "وكمان بيتأكد إن مفيش حاجة تحته… وبيعرف الهوا جاي منين."),
    ("E", "وهو نايم على كنبة؟"),
    ("P", "العادة لسه فيه… جاية من آلاف السنين."),
    ("E", "يعني الكلب بيفرش الكنبة كل ليلة!"),
))
HEADER = "ليه الكلب بيلف حوالين!"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الكلب بيلف حوالين نفسه قبل ما ينام؟ 🐕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الكلب بيلف حوالين؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الكلب بيلف ويلف", "الكلب"), props=[P("1f415", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f52c", w="العلماء", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")], labels=[("وبيعرف الهوا جاي منين", "وبيعرف", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("نايم على كنبة", "وهو"), props=[P("1f415", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f415", w=0, x=540, y=720, size=250, anim="bob")], labels=[("جاية من آلاف السنين", "جاية", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الكنبة كل ليلة", "يعني"), confetti="يعني", props=[P("1f415", w="الكلب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
