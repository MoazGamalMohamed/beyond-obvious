# -*- coding: utf-8 -*-
"""FS-A101 — الشمس أتقل من كل اللي حواليها… بسبعمية مرة! ☀️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A101", kind="معلومة", title="الشمس أتقل من كل اللي حواليها… بسبعمية مرة! ☀️", hook="الشمس أتقل من كل اللي حواليها… بسبعمية مرة",
          music=_m, credit=_c, lines=lines(
    ("E", "الكواكب كبيرة… المشتري لوحده ضخم!"),
    ("P", "كل الكواكب على بعض… ولا حاجة جنب الشمس."),
    ("P", "الشمس لوحدها أتقل من كل اللي بيلف حواليها… أكتر من سبعمية مرة!"),
    ("E", "يعني إحنا فتافيت حوالين الشمس؟"),
    ("P", "بالظبط… والمشتري هو أكبر فتفوتة!"),
    ("E", "يا خسارة… طول عمري فاكرة إننا مهمين!"),
))
HEADER = "الشمس أتقل من كل اللي حواليها… بسبعمية مرة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الشمس أتقل من كل اللي حواليها… بسبعمية مرة! ☀️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "الشمس أتقل من كل اللي حواليها… بسبعمية مرة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الكواكب كبيرة", "الكواكب"), props=[P("2600_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="الكواكب", x=380, y=720, size=230, anim="bob"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="bob")], labels=[("ولا حاجة جنب الشمس", "ولا", 540, 1180)]),
    dict(shot="scene", who="P", bg="space", kick="سبعمية", number=("سبعمية مرة", "سبعمية", 540, 380, 120), props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("فتافيت حوالين الشمس", "يعني"), props=[P("2600_fe0f", w="الشمس", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f7e0", w="والمشتري", x=540, y=720, size=250, anim="bob")], labels=[("والمشتري هو أكبر فتفوتة", "والمشتري", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("فاكرة إننا مهمين", "يا"), confetti="يا", props=[P("2600_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
