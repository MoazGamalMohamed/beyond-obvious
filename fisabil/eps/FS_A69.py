# -*- coding: utf-8 -*-
"""FS-A69 — شعر راسك يشيل فيلين! 💇 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A69", kind="معلومة", title="شعر راسك يشيل فيلين! 💇", hook="شَعْر راسك يشيل فيلين",
          music=_m, credit=_c, lines=lines(
    ("E", "الشعر ده ضعيف… بيتقطع على طول!"),
    ("P", "الشعرة الواحدة تشيل حوالي مِيت جرام قبل ما تتقطع."),
    ("P", "وفي راسِك حوالي مِيت ألف شعرة."),
    ("E", "مِيت ألف في مِيت جرام… يعني كام؟"),
    ("P", "يعني حوالي عشرة طن… قد فيلين كبار!"),
    ("E", "أنا كده مش هشتكي من شعري تاني!"),
))
HEADER = "شَعْر راسك يشيل فيلين"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "شعر راسك يشيل فيلين! 💇\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "شَعْر راسك يشيل فيلين… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بيتقطع على طول", "الشعر"), props=[P("1f487", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ميت", number=("مِيت", "ميت", 540, 380, 120), props=[P("1f487", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f487", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يعني كام", "مِيت"), props=[P("1f487", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f487", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("تاني", "أنا"), confetti="أنا", props=[P("1f487", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
