# -*- coding: utf-8 -*-
"""FS-B99 — ليه الطابور اللي جنبك دايمًا أسرع؟ 🛒 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B99", kind="ليه", title="ليه الطابور اللي جنبك دايمًا أسرع؟ 🛒", hook="ليه الطابور اللي جنبك دايمًا أسرع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أختار أي طابور… التاني يمشي أسرع!"),
    ("P", "لو فيه تلات طوابير… فرصة إن طابورِك يبقى الأسرع واحدة من تلاتة بس."),
    ("P", "يعني مرتين من كل تلاتة… طابور تاني هيبقى أسرع منِك."),
    ("E", "يعني أنا مش منحوسة؟"),
    ("P", "لأ… وإنتِ كمان بتفتكري المرات اللي اتأخرتي فيها أكتر."),
    ("E", "يبقى الحسابات هي اللي منحوسة!"),
))
HEADER = "ليه الطابور اللي جنبك دايمًا أسرع؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الطابور اللي جنبك دايمًا أسرع؟ 🛒\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "خمّن الأول: ليه الطابور اللي جنبك دايمًا أسرع؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أختار أي طابور", "أختار"), props=[P("1f6d2", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تلات", number=("تلات", "تلات", 830, 470, 96), props=[P("1f6d2", w="طوابير", x=388, y=740, size=210, anim="bob"), P("1f6d2", w="طوابير", x=540, y=740, size=210, anim="bob"), P("1f6d2", w="طوابير", x=691, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f6d2", w="طابور", x=388, y=740, size=210, anim="bob"), P("1f6d2", w="طابور", x=540, y=740, size=210, anim="bob"), P("1f6d2", w="طابور", x=691, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("أنا مش منحوسة", "يعني"), props=[P("1f6d2", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f6d2", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هي اللي منحوسة", "يبقى"), confetti="يبقى", props=[P("1f6d2", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
