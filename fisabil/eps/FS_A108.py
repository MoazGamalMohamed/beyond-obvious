# -*- coding: utf-8 -*-
"""FS-A108 — أسرع هوا في المجموعة الشمسية… على نبتون! 💨 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A108", kind="معلومة", title="أسرع هوا في المجموعة الشمسية… على نبتون! 💨", hook="أسرع هوا في المجموعة الشمسية… على نبتون",
          music=_m, credit=_c, lines=lines(
    ("E", "أقوى هوا شفته كان عاصفة تراب في الخماسين!"),
    ("P", "على كوكب نبتون الهوا بيوصل لحوالي ألفين كيلو في الساعة!"),
    ("P", "أسرع من الطيارة بأكتر من مرتين."),
    ("E", "وده كوكب بعيد وساقع… جايب الطاقة دي منين؟"),
    ("P", "لسه لغز… العلماء شايفين إن حرارة من جوه الكوكب هي اللي بتحرّكه."),
    ("E", "يعني الخماسين عندنا نسمة لطيفة!"),
))
HEADER = "أسرع هوا في المجموعة الشمسية… على نبتون"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أسرع هوا في المجموعة الشمسية… على نبتون! 💨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "أسرع هوا في المجموعة الشمسية… على نبتون… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أقوى هوا شفته", "أقوى"), props=[P("1f4a8", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="كوكب", x=380, y=720, size=230, anim="bob"), P("1f535", w="نبتون", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("2708_fe0f", w="الطيارة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الطاقة دي منين", "وده"), props=[P("1fa90", w="كوكب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f52c", w="العلماء", x=380, y=720, size=230, anim="bob"), P("1fa90", w="الكوكب", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("عندنا نسمة لطيفة", "يعني"), confetti="يعني", props=[P("1f4a8", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
