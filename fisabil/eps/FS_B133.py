# -*- coding: utf-8 -*-
"""FS-B133 — ليه صوتك في التسجيل بيبان غريب؟ 🎙️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B133", kind="ليه", title="ليه صوتك في التسجيل بيبان غريب؟ 🎙️", hook="ليه صوتك في التسجيل بيبان غريب؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بسمع صوتي مسجّل… وأقول ده مش أنا! ليه؟"),
    ("P", "وإنتِ بتتكلّمي الصوت بيوصل لودنك من جوّه كمان."),
    ("P", "العضم بيوصّل نغمات أتقل… فبتسمعي صوتك أعمق."),
    ("E", "يعني الناس بتسمعني غير ما أنا سامعة نَفْسي؟"),
    ("P", "بالظبط… التسجيل بيسمّعك صوتك الحقيقي اللي الناس بتسمعه."),
    ("E", "يبقى صوتي الحقيقي… مفاجأة ليّا أنا!"),
))
HEADER = "ليه صوتك في التسجيل بيبان غريب؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه صوتك في التسجيل بيبان غريب؟ 🎙️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه صوتك في التسجيل بيبان غريب؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بسمع صوتي مسجّل", "بسمع"), props=[P("1f399_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f50a", w="الصوت", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9b4", w="العضم", x=540, y=720, size=250, anim="bob")], labels=[("فبتسمعي صوتك أعمق", "فبتسمعي", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("أنا سامعة نَفْسي", "يعني"), props=[P("1f465", w="الناس", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مفاجأة ليّا أنا", "يبقى"), confetti="يبقى", props=[P("1f399_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
