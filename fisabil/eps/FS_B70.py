# -*- coding: utf-8 -*-
"""FS-B70 — ليه مناخيرك بتسيل في البرد؟ 🤧 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B70", kind="ليه", title="ليه مناخيرك بتسيل في البرد؟ 🤧", hook="ليه مناخيرك بتسيل في البرد؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أول ما أخرج في البرد… مناخيري تسيل!"),
    ("P", "مناخيرِك بتسخّن الهوا وترطّبه قبل ما يوصل لصدرِك."),
    ("P", "في البرد بتشتغل زيادة… وبتطلّع مَيَّة أكتر."),
    ("E", "يعني مش دور برد؟"),
    ("P", "لأ… وكمان النَّفَس السخن بيبرد جوه المناخير ويتحول نقط."),
    ("E", "يعني مناخيري بتعمل تكييف… وبتنقّط زيه!"),
))
HEADER = "ليه مناخيرك بتسيل في البرد؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه مناخيرك بتسيل في البرد؟ 🤧\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه مناخيرك بتسيل في البرد؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أول ما أخرج", "أول"), props=[P("1f927", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="مية", number=("مَيَّة", "مية", 540, 380, 120), props=[P("1f4a7", w="مية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش دور برد", "يعني"), props=[P("1f927", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f525", w="السخن", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="النفس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وبتنقّط زيه", "يعني"), confetti="يعني", props=[P("1f927", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
