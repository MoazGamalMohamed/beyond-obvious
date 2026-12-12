# -*- coding: utf-8 -*-
"""FS-B94 — ليه النجوم بترعش والكواكب لأ؟ ✨ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B94", kind="ليه", title="ليه النجوم بترعش والكواكب لأ؟ ✨", hook="ليه النجوم بترعش والكواكب لأ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "النجوم بترعش كده… هي بتنوّر وتطفي؟"),
    ("P", "لأ… نورها بيعدّي في طبقات هوا بتتحرك."),
    ("P", "النجمة بعيدة أوي فنورها نقطة رفيعة… والهوا بيهزّه بسهولة."),
    ("E", "والكواكب؟"),
    ("P", "أقرب، فنورها أعرض شوية… فالهزة بتضيع، وتبان ثابتة."),
    ("E", "يبقى اللي بيرعش… نجمة! كده بقيت فلكية!"),
))
HEADER = "ليه النجوم بترعش والكواكب لأ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه النجوم بترعش والكواكب لأ؟ ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه النجوم بترعش والكواكب لأ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("النجوم بترعش كده", "النجوم"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="هوا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="النجمة", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="والهوا", x=720, y=740, size=210, anim="bob")], labels=[("والهوا بيهزّه بسهولة", "والهوا", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("والكواكب", "والكواكب"), props=[P("1fa90", w="والكواكب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2728", w=0, x=540, y=720, size=250, anim="bob")], labels=[("وتبان ثابتة", "وتبان", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("كده بقيت فلكية", "يبقى"), confetti="يبقى", props=[P("2b50", w="نجمة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
