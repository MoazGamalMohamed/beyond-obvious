# -*- coding: utf-8 -*-
"""FS-B114 — ليه بيطلع بخار من بقك في البرد؟ 🌬️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B114", kind="ليه", title="ليه بيطلع بخار من بقك في البرد؟ 🌬️", hook="ليه بيطلع بخار من بقك في البرد؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الصبح في البرد… بطلّع دخان من بقي زي التنين!"),
    ("P", "النَّفَس اللي جاي من جوه جسمِك سخن ومليان بخار مَيَّة."),
    ("P", "لما يخرج للهوا الساقع… البخار بيبرد بسرعة ويتحول نقط صغيرة."),
    ("E", "يعني ده سحاب صغير؟"),
    ("P", "بالظبط… سحابة صغيرة بتعمليها بنفسِك."),
    ("E", "يعني أنا مصنع سحاب متنقّل!"),
))
HEADER = "ليه بيطلع بخار من بقك في البرد؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بيطلع بخار من بقك في البرد؟ 🌬️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بيطلع بخار من بقك في البرد؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الصبح في البرد", "الصبح"), props=[P("1f32c_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="النفس", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="للهوا", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ده سحاب صغير", "يعني"), props=[P("2601_fe0f", w="سحاب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2601_fe0f", w="سحابة", x=380, y=720, size=250, anim="pulse")], labels=[("سحابة صغيرة بتعمليها بنفسِك", "سحابة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مصنع سحاب متنقّل", "يعني"), confetti="يعني", props=[P("2601_fe0f", w="سحاب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
