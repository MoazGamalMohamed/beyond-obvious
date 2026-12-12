# -*- coding: utf-8 -*-
"""FS-B85 — ليه صوتك في الحمام أحلى؟ 🚿 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B85", kind="ليه", title="ليه صوتك في الحمام أحلى؟ 🚿", hook="ليه صوتك في الحمام أحلى؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا في الحمام مطربة… برّه صوتي وحش! ليه؟"),
    ("P", "حيطان الحمام ناشفة وناعمة… فالصوت بيخبط فيها ويرجع."),
    ("P", "الصدى ده بيملّي صوتِك ويغطّي على الغلطات الصغيرة."),
    ("E", "يعني الحمام بيعملّي فلتر؟"),
    ("P", "بالظبط… وكمان بيعلّي نغمات معينة، فصوتِك يبان أتقل وأحلى."),
    ("E", "خلاص… هسجّل الألبوم في الحمام!"),
))
HEADER = "ليه صوتك في الحمام أحلى؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه صوتك في الحمام أحلى؟ 🚿\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه صوتك في الحمام أحلى؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أنا في الحمام", "أنا"), props=[P("1f6bf", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f50a", w="فالصوت", x=380, y=720, size=250, anim="pulse")], labels=[("فالصوت بيخبط فيها ويرجع", "فالصوت", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f6bf", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الحمام بيعملّي فلتر", "يعني"), props=[P("1f6bf", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f6bf", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("فصوتِك يبان أتقل وأحلى", "فصوتِك", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الألبوم في الحمام", "خلاص…"), confetti="خلاص…", props=[P("1f6bf", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
