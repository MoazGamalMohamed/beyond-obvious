# -*- coding: utf-8 -*-
"""FS-A90 — قلب الطائر الطنان بيدق أكتر من ألف مرة في الدقيقة 🐦 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A90", kind="معلومة", title="قلب الطائر الطنان بيدق أكتر من ألف مرة في الدقيقة 🐦", hook="قلب الطائر الطنان بيدق أكتر من ألف مرة في الدقيقة",
          music=_m, credit=_c, lines=lines(
    ("E", "قلبي بيدق بسرعة لما أتخض… أسرع من كده إيه؟"),
    ("P", "فيه طير صغير اسمه الطائر الطنّان… قلبه بيدق أكتر من ألف مرة في الدقيقة!"),
    ("E", "ألف؟! وإحنا حوالي سبعين بس!"),
    ("P", "وجناحه بيرفرف حوالي خمسين مرة في الثانية… عشان كده بيعمل الزن ده."),
    ("P", "وعشان كده لازم ياكل طول اليوم… وإلا طاقته تخلص."),
    ("E", "يعني هو أكيل زيي… بس عنده عذر!"),
))
HEADER = "قلب الطائر الطنان بيدق أكتر من ألف مرة في الدقيقة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "قلب الطائر الطنان بيدق أكتر من ألف مرة في الدقيقة 🐦\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "قلب الطائر الطنان بيدق أكتر من ألف مرة في الدقيقة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("قلبي بيدق بسرعة", "قلبي"), props=[P("1f426", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ألف", number=("ألف مرة", "ألف", 540, 380, 120), props=[P("1f426", w="طير", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst2", sticker=("سبعين بس", "ألف"), props=[P("1f426", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("23f1_fe0f", w="الثانية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4c6", w="اليوم", x=540, y=720, size=250, anim="bob")], labels=[("وإلا طاقته تخلص", "وإلا", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بس عنده عذر", "يعني"), confetti="يعني", props=[P("1f426", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
