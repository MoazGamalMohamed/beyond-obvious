# -*- coding: utf-8 -*-
"""FS-B81 — ليه الصرصار بيموت على ضهره؟ 🪳 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B81", kind="ليه", title="ليه الصرصار بيموت على ضهره؟ 🪳", hook="ليه الصرصار بيموت على ضهره؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ليه كل صرصار ميت بيبقى مقلوب على ضهره؟"),
    ("P", "جسمه تقيل من فوق ورجليه رفيعة… فسهل يتقلب."),
    ("P", "ولما يكون تعبان أو اتسمم… مايقدرش يتعدل تاني."),
    ("E", "يعني بيتقلب وهو لسه عايش؟"),
    ("P", "أيوه… وبيموت وهو مش قادر يقوم."),
    ("E", "مسكين… بس برضه مش هزعل عليه!"),
))
HEADER = "ليه الصرصار بيموت على ضهره؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الصرصار بيموت على ضهره؟ 🪳\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الصرصار بيموت على ضهره؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("ليه كل صرصار", "ليه"), props=[P("1fab3", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1fab3", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("فسهل يتقلب", "فسهل", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fab3", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("مايقدرش يتعدل تاني", "مايقدرش", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وهو لسه عايش", "يعني"), props=[P("1fab3", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fab3", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش هزعل عليه", "مسكين…"), confetti="مسكين…", props=[P("1fab3", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
