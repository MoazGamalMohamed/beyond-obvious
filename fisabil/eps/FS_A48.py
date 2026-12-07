# -*- coding: utf-8 -*-
"""FS-A48 — لو مفيش هوا… السما لونها إيه؟ (Set A; Jan 23). Facts: the sky is blue because air molecules scatter blue sunlight
much more than red (Rayleigh scattering). With no atmosphere there is nothing to scatter it, so the sky is black even at
noon and stars show next to the Sun, as astronauts see on the Moon."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A48", kind="لو", title="لو مفيش هوا… السما هتبقى لونها إيه؟ 🌌", hook="لو مفيش هوا؟",
          music=_m, credit=_c, lines=lines(
    ("E", "السما زرقا ليه؟ مين لوّنها؟"),
    ("P", "الهوا بيبعتر اللون الأزرق من نور الشمس… في السما كلها!"),
    ("P", "لو مفيش هوا… السما هتكون سودا حتى في الضهر!"),
    ("E", "سودا؟! يعني نشوف النجوم الضهر؟"),
    ("P", "أيوه… زي القمر بالظبط، النجوم باينة والشمس منورة!"),
    ("E", "حلو… يبقى أتفرج على النجوم وأنا بفطر!"),
))
HEADER = "لو مفيش هوا؟"
TAIL = 1.4
CAPTION = "السما زرقا ليه أصلًا؟ ولو الهوا اختفى… لونها هيبقى إيه؟ 🌌\n#فى_سبيل_العلم #لو #فضاء #السما"
PIN = "تحب تفطر والنجوم طالعة؟ ☀️✨👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("مين لوّنها؟", "لوّنها"),
         props=[P("2600_fe0f", w=0, x=820, y=500, size=240, anim="pulse"), P("1f499", w="زرقا", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2600_fe0f", w="الشمس", x=360, y=720, size=240, anim="pulse"),
         P("1f499", w="الأزرق", x=780, y=720, size=220, anim="spin")], labels=[("الهوا بيبعتر الأزرق", "بيبعتر", 540, 380)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f311", w="سودا", x=540, y=720, size=300, anim="grow")],
         labels=[("سودا في الضهر!", "الضهر", 540, 380)], kick="سودا"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("نجوم الضهر؟!", "النجوم"),
         props=[P("2728", w="النجوم", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f315", w="القمر", x=360, y=720, size=240, anim="pop"),
         P("2600_fe0f", w="والشمس", x=780, y=700, size=220, anim="pulse"), P("2b50", w="النجوم", x=560, y=880, size=150, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("فطار مع النجوم!", "بفطر"),
         props=[P("1f373", w="بفطر", x=820, y=560, size=220, anim="bob"), P("2728", w="النجوم", x=250, y=560, size=190, anim="pulse")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
