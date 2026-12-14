# -*- coding: utf-8 -*-
"""FS-B75 — ليه ضوافر إيدك بتطول أسرع من رجلك؟ 💅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B75", kind="ليه", title="ليه ضوافر إيدك بتطول أسرع من رجلك؟ 💅", hook="ليه ضوافر إيدك بتطول أسرع من رجلك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بقص ضوافر إيدي كل أسبوع… ورجلي بالعافية!"),
    ("P", "ضوافر إيدِك بتطول أسرع من ضوافر رجلِك بمرتين لتلاتة."),
    ("P", "إيدِك بتتحرك أكتر وبتخبط في الحاجات… وبيوصلها دم أكتر."),
    ("E", "يعني الكيبورد بيطوّل ضوافري؟"),
    ("P", "ممكن يكون جزء… وبتطول أسرع في الصيف كمان."),
    ("E", "يبقى كل ما أشتغل… أقص أكتر!"),
))
HEADER = "ليه ضوافر إيدك بتطول أسرع من رجلك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه ضوافر إيدك بتطول أسرع من رجلك؟ 💅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه ضوافر إيدك بتطول أسرع من رجلك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بقص ضوافر إيدي", "بقص"), props=[P("1f485", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="لتلاتة", number=("تلاتة", "لتلاتة", 830, 470, 96), props=[P("1f485", w="ضوافر", x=380, y=720, size=230, anim="stretch"), P("1f9b6", w="رجلك", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fa78", w="دم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الكيبورد بيطوّل ضوافري", "يعني"), props=[P("1f485", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f485", w=0, x=540, y=720, size=250, anim="stretch")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أقص أكتر", "يبقى"), confetti="يبقى", props=[P("1f485", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
