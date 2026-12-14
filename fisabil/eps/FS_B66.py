# -*- coding: utf-8 -*-
"""FS-B66 — ليه بنحط ملح في مَيَّة المكرونة؟ 🍝 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B66", kind="ليه", title="ليه بنحط ملح في مَيَّة المكرونة؟ 🍝", hook="ليه بنحط ملح في مَيَّة المكرونة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الملح بيخلي المَيَّة تغلي أسرع… صح؟"),
    ("P", "دي إشاعة! الملح ده بيرفع درجة الغليان حتة صغيرة جدًا… مش بيسرّعها."),
    ("P", "الملح بيتحط عشان الطعم… المكرونة بتشربه وهي بتستوي."),
    ("E", "أمال بتفور ليه لما أحطه؟"),
    ("P", "الحبوب بتدّي البخار مكان يتجمع فيه… ففقاعات كتير للحظة وبس."),
    ("E", "يعني الملح بيعمل شو على الفاضي!"),
))
HEADER = "ليه بنحط ملح في مَيَّة المكرونة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بنحط ملح في مَيَّة المكرونة؟ 🍝\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه بنحط ملح في مَيَّة المكرونة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الملح بيخلي المَيَّة", "الملح"), props=[P("1f35d", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9c2", w="الملح", x=540, y=720, size=250, anim="bob")], labels=[("مش بيسرّعها", "مش", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9c2", w="الملح", x=380, y=720, size=230, anim="bob"), P("1f35d", w="المكرونة", x=720, y=740, size=210, anim="bob")], labels=[("المكرونة بتشربه وهي بتستوي", "المكرونة", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ليه لما أحطه", "أمال"), props=[P("1f35d", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="البخار", x=540, y=720, size=250, anim="bob")], labels=[("ففقاعات كتير للحظة وبس", "ففقاعات", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("شو على الفاضي", "يعني"), confetti="يعني", props=[P("1f9c2", w="الملح", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
