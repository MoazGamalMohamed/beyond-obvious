# -*- coding: utf-8 -*-
"""FS-B57 — ليه البحر مالح والنيل لأ؟ 🌊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B57", kind="ليه", title="ليه البحر مالح والنيل لأ؟ 🌊", hook="ليه البحر مالح والنيل لأ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "النيل بيصب في البحر… ليه البحر مالح والنيل حلو؟"),
    ("P", "المَيَّة وهي ماشية في الأنهار… بتلم أملاح صغيرة من الصخور."),
    ("P", "الأملاح دي بتوصل البحر وتفضل فيه."),
    ("E", "والمَيَّة بتروح فين؟"),
    ("P", "الشمس بتبخّرها وتنزل مطر حلو… والملح يفضل ويزيد مع ملايين السنين."),
    ("E", "يعني النيل هو اللي بيملّح البحر؟ يا خاين!"),
))
HEADER = "ليه البحر مالح والنيل لأ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البحر مالح والنيل لأ؟ 🌊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه البحر مالح والنيل لأ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("النيل بيصب في", "النيل"), props=[P("1f30a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 540, 380, 120), props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30a", w="البحر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("والمَيَّة بتروح فين", "والمَيَّة"), props=[P("1f4a7", w="والمية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="bob"), P("1f327_fe0f", w="مطر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("البحر يا خاين", "يعني"), confetti="يعني", props=[P("1f30a", w="النيل", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
