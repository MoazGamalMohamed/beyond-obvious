# -*- coding: utf-8 -*-
"""FS-B34 — الأغنية اللي لازقة في دماغك (Set B; Jan 9). Facts: earworms (involuntary musical imagery) loop short
fragments; Beaman et al. 2015 (Univ. of Reading, QJEP) found chewing gum reduced earworms, because inner singing
uses the same speech-motor system the chewing keeps busy."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B34", kind="ليه", title="الأغنية اللي لازقة في دماغك… إزاي تطلّعها؟ 🎵", hook="أغنية لازقة في دماغك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الأغنية دي لازقة في دماغي من الصبح!"),
    ("P", "دي اسمها دودة الودن… المخ بيعيد الأغنية من غير ما نقصد."),
    ("E", "طب أطلعها من دماغي إزاي؟"),
    ("P", "امضغي لبانة… ده اتجرب في جامعة ونجح!"),
    ("P", "المخ بيستخدم عضلات البق وهو بيغني… واللبانة بتلخبط الأغنية!"),
    ("E", "خلاص… هات اللبانة بسرعة، والأغنية دي ممنوعة!"),
))
HEADER = "أغنية لازقة في دماغك؟"
TAIL = 1.4
CAPTION = "فيه أغنية لازقة في دماغك من الصبح؟ العلم عنده حل غريب 🎵\n#فى_سبيل_العلم #ليه #المخ #أغاني"
PIN = "إيه الأغنية اللي لازقة في دماغك دلوقتي؟ 🎵👇"
BEATS = [
    dict(shot="hook", who="E", mood="dizzy", arms="up", sticker=("لازقة!", "لازقة"),
         props=[P("1f3b5", w=0, x=820, y=500, size=230, anim="bob"), P("1f3b5", w="دماغي", x=250, y=560, size=190, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41b", w="دودة", x=380, y=720, size=260, anim="swing"),
         P("1f9e0", w="المخ", x=780, y=720, size=260, anim="pulse")], labels=[("دودة الودن", "الودن", 540, 380)]),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("أطلعها إزاي؟", "أطلعها"),
         props=[P("1f3b5", w="دماغي", x=820, y=560, size=210, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f444", w="امضغي", x=380, y=720, size=250, anim="pulse"),
         P("1f393", w="جامعة", x=780, y=720, size=250, anim="pop")], labels=[("لبانة!", "لبانة", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f444", w="عضلات", x=380, y=720, size=240, anim="pulse"),
         P("1f3b5", w="بيغني", x=780, y=700, size=240, anim="bob")], labels=[("بتلخبط الأغنية", "بتلخبط", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("ممنوعة!", "ممنوعة"),
         props=[P("1f6ab", w="ممنوعة", x=820, y=560, size=210, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
