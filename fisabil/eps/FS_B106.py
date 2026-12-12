# -*- coding: utf-8 -*-
"""FS-B106 — ليه اللبن بيفور ويدلق… والمَيَّة لأ؟ 🥛 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B106", kind="ليه", title="ليه اللبن بيفور ويدلق… والمَيَّة لأ؟ 🥛", hook="ليه اللبن بيفور ويدلق… والمَيَّة لأ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بقف جنب اللبن… ألف ضهري ثانية، يفور ويغرق البوتاجاز!"),
    ("P", "اللبن فيه بروتين ودهون… بيعملوا طبقة رفيعة على الوش وهو بيسخن."),
    ("P", "البخار بيتحبس تحت الطبقة دي… ويرفعها فجأة لفوق."),
    ("E", "والمَيَّة؟"),
    ("P", "المَيَّة مافيهاش طبقة… البخار بيطلع منها على طول."),
    ("E", "يبقى اللبن ده بيستناني ألف ضهري!"),
))
HEADER = "ليه اللبن بيفور ويدلق… والمَيَّة لأ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه اللبن بيفور ويدلق… والمَيَّة لأ؟ 🥛\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه اللبن بيفور ويدلق… والمَيَّة لأ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بقف جنب اللبن", "بقف"), props=[P("1f95b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f95b", w="اللبن", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="البخار", x=540, y=720, size=250, anim="bob")], labels=[("ويرفعها فجأة لفوق", "ويرفعها", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("والمَيَّة", "والمَيَّة"), props=[P("1f4a7", w="والمية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f4a7", w="المية", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="البخار", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيستناني ألف ضهري", "يبقى"), confetti="يبقى", props=[P("1f95b", w="اللبن", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
