# -*- coding: utf-8 -*-
"""FS-A76 — جمبري بيضرب زي الرصاصة! 🦐 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A76", kind="معلومة", title="جمبري بيضرب زي الرصاصة! 🦐", hook="جمبري بيضرب زي الرصاصة",
          music=_m, credit=_c, lines=lines(
    ("E", "جمبري؟ يضرب؟ إنت بتهزر!"),
    ("P", "فيه نوع جمبري ضربته سريعة لدرجة إنها ممكن تكسر الإزاز."),
    ("P", "الضربة بتعمل فقاعة في المَيَّة… لما تفرقع بتسخن للحظة قريب من سطح الشمس!"),
    ("E", "ده جمبري ولا ملاكم؟!"),
    ("P", "بيستخدمها عشان يكسر قشر الكابوريا والقواقع."),
    ("E", "خلاص… الجمبري ده مش داخل مطبخي!"),
))
HEADER = "جمبري بيضرب زي الرصاصة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "جمبري بيضرب زي الرصاصة! 🦐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "جمبري بيضرب زي الرصاصة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("جمبري؟", "جمبري؟"), props=[P("1f990", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f990", w="جمبري", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f990", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("جمبري ولا ملاكم", "ده"), props=[P("1f990", w="جمبري", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f990", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش داخل مطبخي", "خلاص…"), confetti="خلاص…", props=[P("1f990", w="الجمبري", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
