# -*- coding: utf-8 -*-
"""FS-A58 — عروقك لو اتفردت… توصل لفين؟ 🩸 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A58", kind="معلومة", title="عروقك لو اتفردت… توصل لفين؟ 🩸", hook="عروقك لو اتفردت… توصل لفين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "يعني إيه عروق جسمي طويلة؟ قد إيه يعني؟"),
    ("P", "لو فردتي كل العروق اللي في جسمِك ورا بعض… تعدّي مِيت ألف كيلو!"),
    ("E", "مِيت ألف كيلو؟! ده يلف حوالين الأرض؟"),
    ("P", "يلف حوالين الأرض مرتين ونص!"),
    ("P", "ومعظمها شعيرات أرفع من الشعرة… كرات الدم بتعدّي فيها واحدة ورا واحدة."),
    ("E", "كل ده جوايا؟ ومابيتلخبطش؟!"),
))
HEADER = "عروقك لو اتفردت… توصل لفين؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "عروقك لو اتفردت… توصل لفين؟ 🩸\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: عروقك لو اتفردت… توصل لفين؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("يعني إيه عروق", "يعني"), props=[P("1fa78", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ميت", number=("مِيت ألف كيلو", "ميت", 540, 380, 120), props=[P("1fa78", w="العروق", x=540, y=720, size=250, anim="stretch")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("يلف حوالين الأرض", "مِيت"), props=[P("1f30d", w="الأرض", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa78", w="شعيرات", x=380, y=720, size=230, anim="bob"), P("1f9b1", w="الشعرة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ده جوايا ومابيتلخبطش", "كل"), confetti="كل", props=[P("1fa78", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
