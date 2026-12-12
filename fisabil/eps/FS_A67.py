# -*- coding: utf-8 -*-
"""FS-A67 — نص الخلايا اللي فيك… مش إنت! 🦠 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A67", kind="معلومة", title="نص الخلايا اللي فيك… مش إنت! 🦠", hook="نص الخلايا اللي فيك… مش إنت",
          music=_m, credit=_c, lines=lines(
    ("E", "يعني إيه نصي مش أنا؟"),
    ("P", "جسمِك فيه حوالي تلاتين تريليون خلية بتاعتِك."),
    ("P", "وفيه بكتيريا عايشة جواكِ بنفس العدد تقريبًا… أغلبها في بطنِك."),
    ("E", "بكتيريا؟! أنا كده لازم أستحمى حالًا!"),
    ("P", "لأ! معظمها صاحبِك… بتساعدِك تهضمي وبتحميكِ من البكتيريا الوحشة."),
    ("E", "خلاص… هعتبرهم عيلتي التانية!"),
))
HEADER = "نص الخلايا اللي فيك… مش إنت"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "نص الخلايا اللي فيك… مش إنت! 🦠\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "نص الخلايا اللي فيك… مش إنت… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("يعني إيه نصي", "يعني"), props=[P("1f9a0", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تلاتين", number=("تلاتين", "تلاتين", 540, 380, 120), props=[P("1f9a0", w="خلية", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9a0", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("أغلبها في بطنِك", "أغلبها", 540, 380)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("لازم أستحمى حالًا", "بكتيريا؟!"), props=[P("1f9a0", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9a0", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هعتبرهم عيلتي التانية", "خلاص…"), confetti="خلاص…", props=[P("1f9a0", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
