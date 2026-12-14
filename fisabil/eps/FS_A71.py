# -*- coding: utf-8 -*-
"""FS-A71 — إنت دلوقتي بتجري تلاتين كيلو في الثانية 🌍 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A71", kind="معلومة", title="إنت دلوقتي بتجري تلاتين كيلو في الثانية 🌍", hook="إنت دلوقتي بتجري تلاتين كيلو في الثانية",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا قاعدة مكاني… مش بتحرك خالص!"),
    ("P", "إنتِ والأرض بتلفّوا حوالين الشمس بسرعة تلاتين كيلو في الثانية!"),
    ("P", "يعني من القاهرة لإسكندرية في أقل من تمن ثواني."),
    ("E", "أمال ليه مش حاسة بحاجة؟"),
    ("P", "عشان السرعة ثابتة… وكل حاجة حواليكِ بتجري معاكِ."),
    ("E", "يعني أنا رياضية وأنا قاعدة على الكنبة!"),
))
HEADER = "إنت دلوقتي بتجري تلاتين كيلو في الثانية"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "إنت دلوقتي بتجري تلاتين كيلو في الثانية 🌍\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "إنت دلوقتي بتجري تلاتين كيلو في الثانية… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أنا قاعدة مكاني", "أنا"), props=[P("1f30d", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="تلاتين", number=("تلاتين كيلو", "تلاتين", 830, 470, 96), props=[P("1f30d", w="والأرض", x=380, y=720, size=230, anim="spin"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="spin")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش حاسة بحاجة", "أمال"), props=[P("1f30d", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("قاعدة على الكنبة", "يعني"), confetti="يعني", props=[P("1f30d", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
