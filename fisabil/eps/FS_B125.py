# -*- coding: utf-8 -*-
"""FS-B125 — ليه البحر مالح والنهر لأ؟ 🧂 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B125", kind="ليه", title="ليه البحر مالح والنهر لأ؟ 🧂", hook="ليه البحر مالح والنهر لأ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المَيَّة في الاتنين مَيَّة… لكن البحر مالح! ليه؟"),
    ("P", "المطر بيسيح أملاح بسيطة من الصخر وهو نازل."),
    ("P", "الأنهار بتوديها البحر… والبحر بيبخّر المَيَّة ويسيب الملح."),
    ("E", "يعني الملح بيتجمّع في البحر على طول؟"),
    ("P", "بالظبط… ملايين السنين والملح بيتكوّم هناك."),
    ("E", "يبقى البحر… مخزن ملح الدنيا كلها!"),
))
HEADER = "ليه البحر مالح والنهر لأ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البحر مالح والنهر لأ؟ 🧂\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه البحر مالح والنهر لأ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المَيَّة في الاتنين", "المَيَّة"), props=[P("1f9c2", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f327_fe0f", w="المطر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f30a", w="البحر", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("البحر على طول", "يعني"), props=[P("1f9c2", w="الملح", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9c2", w="والملح", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ملح الدنيا كلها", "يبقى"), confetti="يبقى", props=[P("1f30a", w="البحر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
