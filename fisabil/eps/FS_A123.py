# -*- coding: utf-8 -*-
"""FS-A123 — فيه كوكب بتنزل عليه الدنيا ألماس… مين؟ 💎 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A123", kind="معلومة", title="فيه كوكب بتنزل عليه الدنيا ألماس… مين؟ 💎", hook="فيه كوكب بتنزل عليه الدنيا ألماس… مين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ألماس بينزل من السما؟ ده كلام أفلام!"),
    ("P", "على كوكب نبتون الضغط والحرارة رهيبين تحت."),
    ("P", "الكربون اللي في الجو بيتعصر لحد ما يبقى حبّات ألماس."),
    ("E", "يعني بتمطر هناك ألماس بجدّ؟"),
    ("P", "حبّات صغيّرة بتنزل لتحت… مطرة ألماس حقيقية."),
    ("E", "يبقى أغنى مطرة في الكون على نبتون!"),
))
HEADER = "فيه كوكب بتنزل عليه الدنيا ألماس… مين؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "فيه كوكب بتنزل عليه الدنيا ألماس… مين؟ 💎\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: فيه كوكب بتنزل عليه الدنيا ألماس… مين؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("ألماس بينزل من", "ألماس"), props=[P("1f48e", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="كوكب", x=380, y=720, size=230, anim="bob"), P("1f535", w="نبتون", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f48e", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هناك ألماس بجدّ", "يعني"), props=[P("1f48e", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f48e", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مطرة ألماس حقيقية", "مطرة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الكون على نبتون", "يبقى"), confetti="يبقى", props=[P("1f535", w="نبتون", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
