# -*- coding: utf-8 -*-
"""FS-B05 — التاوب بيعدي؟ (Set B, viewer self-experiment). Facts: contagious yawning is triggered by seeing,
hearing, or even reading about yawning (Provine). Dogs yawn more after watching humans yawn, more so for their own
owner (Joly-Mascheroni 2008; Romero 2013)."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B05", kind="ليه", title="حاول متتاوبش وإنت بتتفرج على الفيديو ده 🥱",
          hook="التاوب بيعدي؟", music=_m, credit=_c, lines=lines(
    ("E", "إنت اتاوبت… وأنا اتاوبت وراك!"),
    ("P", "عادي… التاوب بيعدي."),
    ("P", "مجرد إنك تشوف حد بيتاوب، أو تسمعه، أو حتى تقرا عنه… ممكن يخليك تتاوب."),
    ("E", "حتى الكلاب؟"),
    ("P", "آه… فيه دراسات لقت إن الكلاب بتتاوب لما تشوف صاحبها بيتاوب."),
    ("E", "طب واللي بيتفرج دلوقتي… اتاوب ولا لسه؟"),
))
HEADER = "التاوب بيعدي؟"
TAIL = 1.4
CAPTION = "التحدي: متتاوبش لحد آخر الفيديو 🥱\n#فى_سبيل_العلم #تحدي #علوم #هل_تعلم"
PIN = "اتاوبت ولا صمدت للآخر؟ 🥱👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("اتاوبت!", "اتاوبت"),
         props=[P("1f971", w=0, x=800, y=560, size=240, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f971", w="التاوب", x=380, y=680, size=260, anim="bob"),
         P("1f971", w="بيعدي", x=720, y=680, size=260, anim="bob")], labels=[("بيعدي!", "بيعدي", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f440", w="تشوف", x=260, y=620, size=200, anim="pop"),
         P("1f442", w="تسمعه", x=540, y=620, size=200, anim="pop"),
         P("1f4d6", w="تقرا", x=820, y=620, size=200, anim="pop"),
         P("1f971", w="تتاوب", x=540, y=860, size=220, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("حتى الكلاب؟", "الكلاب"),
         props=[P("1f415", w="الكلاب", x=820, y=580, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f415", w="الكلاب", x=360, y=700, size=280, anim="bob"),
         P("1f971", w="بيتاوب", x=760, y=620, size=220, anim="pulse")]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("اتاوبت؟", "اتاوب"),
         props=[P("1f971", w="اتاوب", x=820, y=560, size=220, anim="pulse")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
