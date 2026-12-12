# -*- coding: utf-8 -*-
"""FS-B79 — ليه الكلب بيطلّع لسانه؟ 🐕 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B79", kind="ليه", title="ليه الكلب بيطلّع لسانه؟ 🐕", hook="ليه الكلب بيطلّع لسانه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الكلب بيطلّع لسانه وهو بيجري… بيتريق علينا؟"),
    ("P", "لأ… الكلب مابيعرقش من جلده زينا."),
    ("P", "فبيطلّع لسانه وينهج… والريق اللي بيتبخر بيبرّده."),
    ("E", "يعني لسانه ده مروحة؟"),
    ("P", "بالظبط… وبيعرق شوية من رجليه كمان."),
    ("E", "بيعرق من رجليه؟ الحمد لله إني مش كلب!"),
))
HEADER = "ليه الكلب بيطلّع لسانه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الكلب بيطلّع لسانه؟ 🐕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الكلب بيطلّع لسانه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الكلب بيطلّع لسانه", "الكلب"), props=[P("1f415", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f415", w="الكلب", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a6", w="والريق", x=380, y=720, size=250, anim="pulse")], labels=[("والريق اللي بيتبخر بيبرّده", "والريق", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("لسانه ده مروحة", "يعني"), props=[P("1f415", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f415", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("إني مش كلب", "بيعرق"), confetti="بيعرق", props=[P("1f415", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
