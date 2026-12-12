# -*- coding: utf-8 -*-
"""FS-A82 — البحر الأحمر بيوسع كل سنة! 🌊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A82", kind="معلومة", title="البحر الأحمر بيوسع كل سنة! 🌊", hook="البحر الأحمر بيوسع كل سنة",
          music=_m, credit=_c, lines=lines(
    ("E", "البحر الأحمر بيتحرك؟ ده ثابت من زمان!"),
    ("P", "أفريقيا والجزيرة العربية بيبعدوا عن بعض… والبحر الأحمر في النص."),
    ("P", "بيوسع حوالي سنتي ونص كل سنة… ببطء شديد."),
    ("E", "سنتي في السنة؟ ده ولا حاجة!"),
    ("P", "بس بعد ملايين السنين… ممكن يبقى محيط جديد!"),
    ("E", "يعني الغردقة هتبقى على المحيط؟ أنا موافقة!"),
))
HEADER = "البحر الأحمر بيوسع كل سنة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "البحر الأحمر بيوسع كل سنة! 🌊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "البحر الأحمر بيوسع كل سنة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("البحر الأحمر بيتحرك", "البحر"), props=[P("1f30a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="النص", number=("النص", "النص", 830, 470, 96), props=[P("1f697", w="العربية", x=380, y=720, size=230, anim="bob"), P("1f30a", w="والبحر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4c5", w="سنة", x=540, y=720, size=250, anim="bob")], labels=[("ببطء شديد", "ببطء", 540, 380)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("ده ولا حاجة", "سنتي"), props=[P("1f4c5", w="السنة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30a", w=0, x=540, y=720, size=250, anim="bob")], labels=[("ممكن يبقى محيط جديد", "ممكن", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("المحيط أنا موافقة", "يعني"), confetti="يعني", props=[P("1f30a", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
