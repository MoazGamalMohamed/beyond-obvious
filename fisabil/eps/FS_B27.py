# -*- coding: utf-8 -*-
"""FS-B27 — ارفع البنصر (Set B, viewer self-experiment; Jan 2). Facts: hand flat, middle finger folded under: thumb,
index and little finger lift, the ring finger will not. The ring and middle fingers' extensor tendons are tied by
connective bands (juncturae tendinum) on the back of the hand and share muscle; with the middle finger flexed, the
ring finger's tendon is held down."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B27", kind="جرّب", title="حط إيدك على الترابيزة كده… وارفع البنصر ✋", hook="البنصر مش هيرفع!",
          music=_m, credit=_c, lines=lines(
    ("E", "حط إيدك على الترابيزة… واطوي الصباع الوسطاني تحت."),
    ("E", "ارفع الصباع الكبير… سهل. والصغير… سهل."),
    ("E", "وبعدين ارفع البنصر… مش راضي يتحرك!"),
    ("P", "عشان أوتار البنصر والوسطاني مربوطين ببعض… من تحت الجلد."),
    ("P", "ولما الوسطاني يتطوي… البنصر بيتكتف معاه!"),
    ("E", "يعني صباعي متكتف؟ لازم أحرره حالًا!"),
))
HEADER = "البنصر مش هيرفع!"
TAIL = 1.4
CAPTION = "جرّب حالًا: إيدك على الترابيزة، الوسطاني متني… وارفع البنصر ✋\n#فى_سبيل_العلم #جرّب #جسمك #تجربة"
PIN = "رفعت البنصر؟ لو رفعته قولنا إزاي 😅👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("جرّب!", "حط"),
         props=[P("270b", w=0, x=820, y=560, size=250, anim="drop")]),
    dict(shot="scene", bg="sky", who="E", props=[P("1f44d", w="الكبير", x=360, y=720, size=240, anim="pop"),
         P("1f919", w="والصغير", x=760, y=720, size=240, anim="pop")], labels=[("سهل!", "سهل", 540, 380)]),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("مش راضي!", "راضي"),
         props=[P("1f48d", w="البنصر", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f590_fe0f", w="أوتار", x=540, y=720, size=380, anim="pop"),
         P("1f517", w="مربوطين", x=560, y=470, size=180, anim="pulse")], labels=[("مربوطين!", "مربوطين", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("26d3_fe0f", w="بيتكتف", x=540, y=720, size=320, anim="swing")],
         labels=[("متكتف!", "بيتكتف", 540, 380)], kick="بيتكتف"),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("أحرره!", "أحرره"),
         props=[P("1f48d", w="صباعي", x=820, y=560, size=200, anim="spin")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
