# -*- coding: utf-8 -*-
"""FS-A75 — القنديل اللي مابيموتش! 🪼 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A75", kind="معلومة", title="القنديل اللي مابيموتش! 🪼", hook="القنديل اللي مابيموتش",
          music=_m, credit=_c, lines=lines(
    ("E", "في حاجة بتعيش على طول؟"),
    ("P", "فيه نوع قنديل بحر صغير… لما يكبر أو يتعب، بيرجع صغير تاني!"),
    ("E", "يرجع صغير؟ إزاي يعني؟"),
    ("P", "بيقلب نفسه لمرحلة الطفولة ويبدأ حياته من الأول."),
    ("P", "عشان كده العلماء بيسمّوه القنديل الخالد… بس برضه ممكن يتاكل."),
    ("E", "يعني الخلود موجود… بس احترس من السمك!"),
))
HEADER = "القنديل اللي مابيموتش"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "القنديل اللي مابيموتش! 🪼\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "القنديل اللي مابيموتش… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("في حاجة بتعيش", "في"), props=[P("1fabc", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1fabc", w="قنديل", x=380, y=720, size=230, anim="grow"), P("1f30a", w="بحر", x=720, y=740, size=210, anim="grow")], labels=[("بيرجع صغير تاني", "بيرجع", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("صغير إزاي يعني", "يرجع"), props=[P("1fabc", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fabc", w=0, x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f52c", w="العلماء", x=380, y=720, size=230, anim="bob"), P("1fabc", w="القنديل", x=720, y=740, size=210, anim="bob")], labels=[("بس برضه ممكن يتاكل", "بس", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("احترس من السمك", "يعني"), confetti="يعني", props=[P("1f41f", w="السمك", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
