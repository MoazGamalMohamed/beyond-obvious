# -*- coding: utf-8 -*-
"""FS-B102 — ليه بتدوخ وإنت بتقرا في العربية؟ 🚗 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B102", kind="ليه", title="ليه بتدوخ وإنت بتقرا في العربية؟ 🚗", hook="ليه بتدوخ وإنت بتقرا في العربية؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بقرا في العربية… بعد دقيقتين بدوخ!"),
    ("P", "عينِك شايفة الكتاب ثابت… بس ودنِك من جوه حاسة إنِك بتتحركي."),
    ("P", "المخ بيستلم رسالتين عكس بعض… فبيتلخبط."),
    ("E", "وده يخليني أدوخ؟"),
    ("P", "أيوه… والحل إنِك تبصي برّه الشباك على الطريق، فالرسالتين يتفقوا."),
    ("E", "يعني الكتاب يستنى لما نوصل!"),
))
HEADER = "ليه بتدوخ وإنت بتقرا في العربية؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بتدوخ وإنت بتقرا في العربية؟ 🚗\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بتدوخ وإنت بتقرا في العربية؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بقرا في العربية", "بقرا"), props=[P("1f697", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="bob"), P("1f4d6", w="الكتاب", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9e0", w="المخ", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وده يخليني أدوخ", "وده"), props=[P("1f697", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f697", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فالرسالتين يتفقوا", "فالرسالتين", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("يستنى لما نوصل", "يعني"), confetti="يعني", props=[P("1f4d6", w="الكتاب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
