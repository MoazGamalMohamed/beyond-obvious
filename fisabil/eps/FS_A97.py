# -*- coding: utf-8 -*-
"""FS-A97 — الفهد من الوقفة لمِيت كيلو في تلات ثواني! 🐆 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A97", kind="معلومة", title="الفهد من الوقفة لمِيت كيلو في تلات ثواني! 🐆", hook="الفهد من الوقفة لمِيت كيلو!",
          music=_m, credit=_c, lines=lines(
    ("E", "الفهد سريع… بس أسرع من العربية؟"),
    ("P", "الفهد يوصل من الوقفة لمِيت كيلو في الساعة في حوالي تلات ثواني."),
    ("P", "يعني أسرع من معظم العربيات اللي في الشارع!"),
    ("E", "وبيفضل يجري كده كتير؟"),
    ("P", "لأ… نص دقيقة بالكتير وبيتعب، جسمه بيسخن جامد."),
    ("E", "يعني سرعة كبيرة… ونَفَس قصير زيي في الجيم!"),
))
HEADER = "الفهد من الوقفة لمِيت كيلو!"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الفهد من الوقفة لمِيت كيلو في تلات ثواني! 🐆\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "الفهد من الوقفة لمِيت كيلو… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الفهد سريع", "الفهد"), props=[P("1f406", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="لميت", number=("مِيت كيلو", "لميت", 540, 380, 120), props=[P("1f406", w="الفهد", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f697", w="العربيات", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يجري كده كتير", "وبيفضل"), props=[P("1f406", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f1_fe0f", w="دقيقة", x=380, y=720, size=250, anim="pulse")], labels=[("جسمه بيسخن جامد", "جسمه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("زيي في الجيم", "يعني"), confetti="يعني", props=[P("1f4a8", w="ونفس", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
