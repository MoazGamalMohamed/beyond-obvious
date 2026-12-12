# -*- coding: utf-8 -*-
"""FS-B88 — ليه الشاي فوق الجبل مش سخن قوي؟ 🏔️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B88", kind="ليه", title="ليه الشاي فوق الجبل مش سخن قوي؟ 🏔️", hook="ليه الشاي فوق الجبل مش سخن قوي؟",
          music=_m, credit=_c, lines=lines(
    ("E", "عملت شاي في سانت كاترين… غلي بس مش سخن زي البيت!"),
    ("P", "فوق الجبل ضغط الهوا أقل… فالمَيَّة بتغلي في درجة حرارة أقل."),
    ("P", "يعني بتغلي قبل ما توصل لمِيت درجة."),
    ("E", "يعني هي بتفور… بس مش سخنة قوي؟"),
    ("P", "بالظبط… وعشان كده الأكل بياخد وقت أطول عشان يستوي فوق."),
    ("E", "يبقى شاي الجبل… شاي بالكسل!"),
))
HEADER = "ليه الشاي فوق الجبل مش سخن قوي؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الشاي فوق الجبل مش سخن قوي؟ 🏔️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه الشاي فوق الجبل مش سخن قوي؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("عملت شاي في", "عملت"), props=[P("1f3d4_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="فالمية", number=("فالمَيَّة", "فالمية", 830, 470, 96), props=[P("26f0_fe0f", w="الجبل", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="الهوا", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f3d4_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش سخنة قوي", "يعني"), props=[P("1f3d4_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f3", w="وقت", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("شاي بالكسل", "يبقى"), confetti="يبقى", props=[P("1f375", w="شاي", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
