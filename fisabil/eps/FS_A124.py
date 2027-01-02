# -*- coding: utf-8 -*-
"""FS-A124 — ليه لو زعّقت في الفضا محدش هيسمعك؟ 🤫 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A124", kind="ليه", title="ليه لو زعّقت في الفضا محدش هيسمعك؟ 🤫", hook="ليه لو زعّقت في الفضا محدش هيسمعك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "في الأفلام الانفجارات في الفضا بصوت عالي… صح؟"),
    ("P", "ده غلط… الصوت محتاج هوا عشان يمشي فيه."),
    ("P", "والفضا فاضي من الهوا… فمفيش حاجة تنقل الصوت."),
    ("E", "يعني لو زعّقت هناك… محدش هيسمعني؟"),
    ("P", "ولا حاجة… الفضا ساكت تمامًا مهما حصل."),
    ("E", "يبقى أعلى صرخة هناك… هتبقى هَمسة!"),
))
HEADER = "ليه لو زعّقت في الفضا محدش هيسمعك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه لو زعّقت في الفضا محدش هيسمعك؟ 🤫\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه لو زعّقت في الفضا محدش هيسمعك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("في الأفلام الانفجارات", "في"), props=[P("1f92b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="هوا", x=380, y=720, size=230, anim="bob"), P("1f50a", w="الصوت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f680", w="والفضا", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="الهوا", x=720, y=740, size=210, anim="bob")], labels=[("فمفيش حاجة تنقل الصوت", "فمفيش", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("محدش هيسمعني", "يعني"), props=[P("1f92b", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f680", w="الفضا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هتبقى هَمسة", "يبقى"), confetti="يبقى", props=[P("1f92b", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
