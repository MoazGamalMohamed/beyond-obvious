# -*- coding: utf-8 -*-
"""FS-B105 — ليه التفاحة بتسمّر لما تتقطع؟ 🍎 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B105", kind="ليه", title="ليه التفاحة بتسمّر لما تتقطع؟ 🍎", hook="ليه التفاحة بتسمّر لما تتقطع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قطعت تفاحة… بعد شوية لونها بقى بني!"),
    ("P", "التفاحة فيها مواد بتتفاعل مع الأكسجين أول ما تتقطع."),
    ("P", "التفاعل ده بيعمل لون بني… زي الصدا بس في الأكل."),
    ("E", "وأمنعه إزاي؟"),
    ("P", "نقطتين ليمون… الحامض بيوقف التفاعل ده."),
    ("E", "يعني الليمون بطل المطبخ كله!"),
))
HEADER = "ليه التفاحة بتسمّر لما تتقطع؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه التفاحة بتسمّر لما تتقطع؟ 🍎\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #مطبخ #كيميا"
PIN = "خمّن الأول: ليه التفاحة بتسمّر لما تتقطع؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("قطعت تفاحة", "قطعت"), props=[P("1f34e", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f34e", w="التفاحة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f3a8", w="لون", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وأمنعه إزاي", "وأمنعه"), props=[P("1f34e", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f34b", w="ليمون", x=540, y=720, size=250, anim="bob")], labels=[("الحامض بيوقف التفاعل ده", "الحامض", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بطل المطبخ كله", "يعني"), confetti="يعني", props=[P("1f34b", w="الليمون", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
