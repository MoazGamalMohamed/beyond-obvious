# -*- coding: utf-8 -*-
"""FS-A111 — الأخطبوط عنده تلات قلوب! 🐙 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A111", kind="معلومة", title="الأخطبوط عنده تلات قلوب! 🐙", hook="الأخطبوط عنده تلات قلوب",
          music=_m, credit=_c, lines=lines(
    ("E", "تلات قلوب؟ ده لو حب، يحب تلاتة؟"),
    ("P", "قلبين بيضخّوا الدم للخياشيم… وقلب تالت لباقي الجسم."),
    ("P", "والغريبة إن القلب التالت بيقف وهو بيعوم!"),
    ("E", "يقف؟! أمال عايش إزاي؟"),
    ("P", "عشان كده الأخطبوط بيحب يزحف أكتر ما يعوم… العوم بيتعبه."),
    ("E", "يعني هو زيي بالظبط في المصيف!"),
))
HEADER = "الأخطبوط عنده تلات قلوب"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الأخطبوط عنده تلات قلوب! 🐙\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "الأخطبوط عنده تلات قلوب… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("تلات قلوب ده", "تلات"), props=[P("1f419", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2764_fe0f", w="قلبين", x=450, y=740, size=250, anim="bob"), P("2764_fe0f", w="قلبين", x=630, y=740, size=250, anim="bob")], labels=[("وقلب تالت لباقي الجسم", "وقلب", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("2764_fe0f", w="القلب", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("أمال عايش إزاي", "يقف"), props=[P("1f419", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f419", w="الأخطبوط", x=540, y=720, size=250, anim="bob")], labels=[("العوم بيتعبه", "العوم", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بالظبط في المصيف", "يعني"), confetti="يعني", props=[P("1f419", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
