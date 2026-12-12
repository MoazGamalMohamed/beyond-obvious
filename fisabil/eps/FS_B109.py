# -*- coding: utf-8 -*-
"""FS-B109 — ليه الكبريت بيولّع لما تحكّه؟ 🔥 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B109", kind="ليه", title="ليه الكبريت بيولّع لما تحكّه؟ 🔥", hook="ليه الكبريت بيولّع لما تحكّه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "عود صغير… أحكّه يولّع! فيه نار جوّاه؟"),
    ("P", "راس العود فيها مواد بتولّع بسهولة… وجنب العلبة فيه فسفور أحمر."),
    ("P", "لما تحكّي… الاحتكاك بيسخّن حتة صغيرة، فتولّع الشرارة."),
    ("E", "يعني الحرارة من إيدي؟"),
    ("P", "من الحكة نفسها… زي لما تحكّي إيديكِ في بعض في البرد، بس أقوى بكتير."),
    ("E", "يعني الكبريت بيحب الدفا زيي!"),
))
HEADER = "ليه الكبريت بيولّع لما تحكّه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الكبريت بيولّع لما تحكّه؟ 🔥\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الكبريت بيولّع لما تحكّه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("عود صغير", "عود"), props=[P("1f525", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f525", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f525", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("فتولّع الشرارة", "فتولّع", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الحرارة من إيدي", "يعني"), props=[P("1f321_fe0f", w="الحرارة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f525", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("بس أقوى بكتير", "بس", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيحب الدفا زيي", "يعني"), confetti="يعني", props=[P("1f525", w="الكبريت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
