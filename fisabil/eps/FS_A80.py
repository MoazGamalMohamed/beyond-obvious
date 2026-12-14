# -*- coding: utf-8 -*-
"""FS-A80 — نص النَّفَس اللي بتاخده… جاي من البحر! 🌊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A80", kind="معلومة", title="نص النَّفَس اللي بتاخده… جاي من البحر! 🌊", hook="نص النَّفَس اللي بتاخده… جاي من البحر",
          music=_m, credit=_c, lines=lines(
    ("E", "الأكسجين جاي من الشجر… صح؟"),
    ("P", "الشجر بيعمل جزء… بس حوالي نص أكسجين الدنيا جاي من البحر!"),
    ("P", "من كائنات صغيرة جدًا عايمة على وش المَيَّة… اسمها العوالق."),
    ("E", "يعني كائنات مش شايفاها بتنفسني؟"),
    ("P", "بالظبط… كل نَفَسين بتاخديهم… واحد فيهم جاي منهم."),
    ("E", "أنا كده لازم أشكر البحر كل ما أروح المصيف!"),
))
HEADER = "نص النَّفَس اللي بتاخده… جاي من البحر"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "نص النَّفَس اللي بتاخده… جاي من البحر! 🌊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "نص النَّفَس اللي بتاخده… جاي من البحر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الأكسجين جاي من", "الأكسجين"), props=[P("1f30a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f333", w="الشجر", x=380, y=720, size=230, anim="bob"), P("1f30a", w="البحر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="المية", number=("المَيَّة", "المية", 540, 380, 120), props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش شايفاها بتنفسني", "يعني"), props=[P("1f30a", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30a", w=0, x=540, y=720, size=250, anim="bob")], labels=[("واحد فيهم جاي منهم", "واحد", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ما أروح المصيف", "أنا"), confetti="أنا", props=[P("1f30a", w="البحر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
