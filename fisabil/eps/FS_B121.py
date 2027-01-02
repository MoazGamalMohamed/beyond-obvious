# -*- coding: utf-8 -*-
"""FS-B121 — ليه مش بتقدر تدغدغ نَفْسك؟ 😆 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B121", kind="ليه", title="ليه مش بتقدر تدغدغ نَفْسك؟ 😆", hook="ليه مش بتقدر تدغدغ نَفْسك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لما حد يدغدغني باضحك… لكن نَفْسي مابينفعش! ليه؟"),
    ("P", "مخّك بيتوقّع حركة إيدك قبل ما توصل."),
    ("P", "وطالما متوقّعها… بيلغي الإحساس بالدغدغة."),
    ("E", "يعني المفاجأة هي سرّ الدغدغة؟"),
    ("P", "بالظبط… ومفيش مفاجأة في إيدك إنتِ."),
    ("E", "يبقى مخّي بيحرسني… من نَفْسي!"),
))
HEADER = "ليه مش بتقدر تدغدغ نَفْسك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه مش بتقدر تدغدغ نَفْسك؟ 😆\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه مش بتقدر تدغدغ نَفْسك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لما حد يدغدغني", "لما"), props=[P("1f606", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f606", w=0, x=540, y=720, size=250, anim="drop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f606", w=0, x=540, y=720, size=250, anim="drop")], labels=[("بيلغي الإحساس بالدغدغة", "بيلغي", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هي سرّ الدغدغة", "يعني"), props=[P("1f606", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f606", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("نَفْسي", "يبقى"), confetti="يبقى", props=[P("1f606", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
