# -*- coding: utf-8 -*-
"""FS-B74 — ليه الشعر بيشيب؟ 👴 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B74", kind="ليه", title="ليه الشعر بيشيب؟ 👴", hook="ليه!",
          music=_m, credit=_c, lines=lines(
    ("E", "جدّو شعره أبيض كله… هو الشعر بيتلوّن؟"),
    ("P", "لون الشعر جاي من خلايا صغيرة جوه جذر الشعرة."),
    ("P", "مع السن الخلايا دي بتتعب وتبطّل تحط لون."),
    ("E", "والشعر الأبيض ده لونه أبيض فعلًا؟"),
    ("P", "لأ… هو شفاف، بس النور بيخليه يبان أبيض."),
    ("E", "يعني جدّو شعره شفاف زي الإزاز!"),
))
HEADER = "ليه!"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الشعر بيشيب؟ 👴\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("جدّو", "جدّو"), props=[P("1f474", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f3a8", w="لون", x=380, y=720, size=230, anim="bob"), P("1f9b1", w="الشعر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9a0", w="الخلايا", x=380, y=720, size=230, anim="bob"), P("1f3a8", w="لون", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("لونه أبيض فعلًا", "والشعر"), props=[P("1f9b1", w="والشعر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a1", w="النور", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("شفاف زي الإزاز", "يعني"), confetti="يعني", props=[P("1f474", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
