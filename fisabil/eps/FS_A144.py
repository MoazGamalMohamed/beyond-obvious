# -*- coding: utf-8 -*-
"""FS-A144 — فيه سحابة في الفضا… مليانة كحول! ☁️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A144", kind="معلومة", title="فيه سحابة في الفضا… مليانة كحول! ☁️", hook="فيه سحابة في الفضا… مليانة كحول",
          music=_m, credit=_c, lines=lines(
    ("E", "سحابة كحول في الفضا؟! ده كلام؟"),
    ("P", "في مكان بعيد في مجرتنا فيه سحابة غاز ضخمة."),
    ("P", "العلما لقوا فيها كحول بكميات رهيبة أوي."),
    ("E", "يعني لو وصلنا هناك… نلاقي بحر كحول؟"),
    ("P", "كمية خيالية… بس متفرّقة في مساحة ضخمة أوي."),
    ("E", "يبقى أكبر مخزن في الكون… بعيد عنّا!"),
))
HEADER = "فيه سحابة في الفضا… مليانة كحول"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "فيه سحابة في الفضا… مليانة كحول! ☁️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "فيه سحابة في الفضا… مليانة كحول… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("سحابة كحول في", "سحابة"), props=[P("2601_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2601_fe0f", w="سحابة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("2601_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("نلاقي بحر كحول", "يعني"), props=[P("1f30a", w="بحر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2601_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بعيد عنّا", "يبقى"), confetti="يبقى", props=[P("2601_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
