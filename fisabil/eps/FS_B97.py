# -*- coding: utf-8 -*-
"""FS-B97 — ليه قوس قزح مدوّر؟ 🌈 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B97", kind="ليه", title="ليه قوس قزح مدوّر؟ 🌈", hook="ليه قوس قزح مدوّر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قوس قزح دايمًا على شكل قوس… ليه؟"),
    ("P", "كل نقطة مطر بتكسر نور الشمس وترجّعه بزاوية ثابتة."),
    ("P", "وكل النقط اللي بتبعتلِك اللون… بتكون على دايرة حوالين ضل راسِك."),
    ("E", "أمال ليه بشوف نصها بس؟"),
    ("P", "الأرض بتغطّي الباقي… ومن الطيارة ممكن تشوفيه دايرة كاملة!"),
    ("E", "يعني قوس قزح دايرة… والأرض واقفة قدامه!"),
))
HEADER = "ليه قوس قزح مدوّر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه قوس قزح مدوّر؟ 🌈\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه قوس قزح مدوّر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("قوس قزح دايمًا", "قوس"), props=[P("1f308", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f327_fe0f", w="مطر", x=380, y=720, size=230, anim="bob"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f3a8", w="اللون", x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بشوف نصها بس", "أمال"), props=[P("1f308", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("2708_fe0f", w="الطيارة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("والأرض واقفة قدامه", "يعني"), confetti="يعني", props=[P("1f308", w="قوس", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
