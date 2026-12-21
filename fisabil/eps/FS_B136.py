# -*- coding: utf-8 -*-
"""FS-B136 — ليه الشليمو بيبان متكسّر في المَيَّة؟ 🥤 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B136", kind="ليه", title="ليه الشليمو بيبان متكسّر في المَيَّة؟ 🥤", hook="ليه الشليمو بيبان متكسّر في المَيَّة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "حطّيت الشليمو في الكوباية… بان مكسور! ليه؟"),
    ("P", "النور بيمشي في الهوا بسرعة… وفي المَيَّة أبطأ."),
    ("P", "فأول ما يدخل المَيَّة بيلوي شويّة… فتشوفيه مكسور."),
    ("E", "يعني الشليمو سليم… والنور هو اللي لواه؟"),
    ("P", "بالظبط… عينك بتصدّق النور… والنور اتخدع."),
    ("E", "يبقى الكوباية… بتعمل سحر بسيط!"),
))
HEADER = "ليه الشليمو بيبان متكسّر في المَيَّة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الشليمو بيبان متكسّر في المَيَّة؟ 🥤\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الشليمو بيبان متكسّر في المَيَّة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("حطّيت الشليمو في", "حطّيت"), props=[P("1f964", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")], labels=[("فتشوفيه مكسور", "فتشوفيه", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هو اللي لواه", "يعني"), props=[P("1f4a1", w="والنور", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="النور", x=720, y=740, size=210, anim="bob")], labels=[("والنور اتخدع", "والنور", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بتعمل سحر بسيط", "يبقى"), confetti="يبقى", props=[P("1f964", w="الكوباية", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
