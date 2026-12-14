# -*- coding: utf-8 -*-
"""FS-B62 — ليه الليمون بيفتّح لون الشاي؟ 🍋 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B62", kind="ليه", title="ليه الليمون بيفتّح لون الشاي؟ 🍋", hook="ليه الليمون بيفتّح لون الشاي؟",
          music=_m, credit=_c, lines=lines(
    ("E", "حطيت ليمون في الشاي… لونه فتح! هو اتغش؟"),
    ("P", "لأ… لون الشاي جاي من مواد بتغيّر لونها حسب الحموضة."),
    ("P", "الليمون حامض… فبيخلي المواد دي أفتح."),
    ("E", "يعني الشاي زي ورقة عباد الشمس؟"),
    ("P", "بالظبط… ولو حطيتي بيكربونات، هيغمق تاني!"),
    ("E", "خلاص… الشاي بتاعي بقى تجربة كيميا!"),
))
HEADER = "ليه الليمون بيفتّح لون الشاي؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الليمون بيفتّح لون الشاي؟ 🍋\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه الليمون بيفتّح لون الشاي؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("حطيت ليمون في", "حطيت"), props=[P("1f34b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f3a8", w="لون", x=380, y=720, size=230, anim="bob"), P("1f375", w="الشاي", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f34b", w="الليمون", x=540, y=720, size=250, anim="bob")], labels=[("فبيخلي المواد دي أفتح", "فبيخلي", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ورقة عباد الشمس", "يعني"), props=[P("1f375", w="الشاي", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f34b", w=0, x=540, y=720, size=250, anim="bob")], labels=[("هيغمق تاني", "هيغمق", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بقى تجربة كيميا", "خلاص"), confetti="خلاص", props=[P("1f375", w="الشاي", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
