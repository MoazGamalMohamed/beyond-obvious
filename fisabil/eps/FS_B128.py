# -*- coding: utf-8 -*-
"""FS-B128 — ليه الكانز بتفور لو رجّيتها؟ 🥤 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B128", kind="ليه", title="ليه الكانز بتفور لو رجّيتها؟ 🥤", hook="ليه الكانز بتفور لو رجّيتها؟",
          music=_m, credit=_c, lines=lines(
    ("E", "رجّيت الكانز وفتحتها… فارت في وشّي! ليه؟"),
    ("P", "المشروب جوّاه غاز مضغوط ومتخبّي في المَيَّة."),
    ("P", "لما ترجّيها بتعملي فقاقيع كتير مستنية تطلع."),
    ("E", "يعني الرجّة بتجهّز الانفجار؟"),
    ("P", "بالظبط… افتحيها بالراحة… وسيبيها تهدا الأول."),
    ("E", "يبقى الكانز… محتاجة تتدلّع قبل ما تفتح!"),
))
HEADER = "ليه الكانز بتفور لو رجّيتها؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الكانز بتفور لو رجّيتها؟ 🥤\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه الكانز بتفور لو رجّيتها؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("رجّيت الكانز وفتحتها", "رجّيت"), props=[P("1f964", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 540, 380, 120), props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f964", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الرجّة بتجهّز الانفجار", "يعني"), props=[P("1f964", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f964", w=0, x=540, y=720, size=250, anim="bob")], labels=[("وسيبيها تهدا الأول", "وسيبيها", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("قبل ما تفتح", "يبقى"), confetti="يبقى", props=[P("1f964", w="الكانز", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
