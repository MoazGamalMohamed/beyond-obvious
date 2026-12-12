# -*- coding: utf-8 -*-
"""FS-B61 — ليه العيش البلدي بيتنفخ في الفرن؟ 🫓 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B61", kind="ليه", title="ليه العيش البلدي بيتنفخ في الفرن؟ 🫓", hook="ليه العيش البلدي بيتنفخ في الفرن؟",
          music=_m, credit=_c, lines=lines(
    ("E", "العيش البلدي بيدخل الفرن مفرود… يطلع منفوخ كده إزاي؟"),
    ("P", "الفرن سخن جدًا… فالمَيَّة اللي جوه العجينة بتتحول بخار في ثواني."),
    ("P", "البخار ده بيزق الوش والضهر بعيد عن بعض… فتتعمل الجيبة."),
    ("E", "يعني الجيبة دي بخار؟"),
    ("P", "بالظبط… ولما يبرد يفضل مكانه فاضي… مستني الطعمية."),
    ("E", "العيش ده متصمم للطعمية من الأول!"),
))
HEADER = "ليه العيش البلدي بيتنفخ في الفرن؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه العيش البلدي بيتنفخ في الفرن؟ 🫓\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه العيش البلدي بيتنفخ في الفرن؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("العيش البلدي بيدخل", "العيش"), props=[P("1fad3", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="فالمية", number=("فالمَيَّة", "فالمية", 830, 470, 96), props=[P("1f525", w="سخن", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="فالمية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("2600_fe0f", w="والضهر", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="البخار", x=720, y=740, size=210, anim="bob")], labels=[("فتتعمل الجيبة", "فتتعمل", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الجيبة دي بخار", "يعني"), props=[P("1f4a8", w="بخار", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fad3", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مستني الطعمية", "مستني", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("للطعمية من الأول", "العيش"), confetti="العيش", props=[P("1f35e", w="العيش", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
