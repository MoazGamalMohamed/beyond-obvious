# -*- coding: utf-8 -*-
"""FS-B126 — ليه بطنك بتقرقر وإنت جعان؟ 🔊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B126", kind="ليه", title="ليه بطنك بتقرقر وإنت جعان؟ 🔊", hook="ليه بطنك بتقرقر وإنت جعان؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بطني بتعمل أصوات محرجة وأنا جعانة! ليه؟"),
    ("P", "بطنك ومصارينك فاضيين… فيهم هوا ومَيَّة بس."),
    ("P", "بيعصروا نَفْسهم استعدادًا للأكل… فتطلع القرقرة."),
    ("E", "يعني دي بروفة قبل الأكل؟"),
    ("P", "بالظبط… عضلات بتشتغل… والفراغ بيكبّر الصوت."),
    ("E", "يبقى بطني… بتنادي على الأكل بصوت عالي!"),
))
HEADER = "ليه بطنك بتقرقر وإنت جعان؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بطنك بتقرقر وإنت جعان؟ 🔊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بطنك بتقرقر وإنت جعان؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بطني بتعمل أصوات", "بطني"), props=[P("1f50a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ومية", number=("ومَيَّة", "ومية", 830, 470, 96), props=[P("1f4a8", w="هوا", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="ومية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f50a", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فتطلع القرقرة", "فتطلع", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بروفة قبل الأكل", "يعني"), props=[P("1f50a", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f50a", w="الصوت", x=540, y=720, size=250, anim="grow")], labels=[("والفراغ بيكبّر الصوت", "والفراغ", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الأكل بصوت عالي", "يبقى"), confetti="يبقى", props=[P("1f50a", w="بصوت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
