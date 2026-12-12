# -*- coding: utf-8 -*-
"""FS-B111 — ليه الكانز الدايت بيعوم والعادي بيغرق؟ 🥤 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B111", kind="ليه", title="ليه الكانز الدايت بيعوم والعادي بيغرق؟ 🥤", hook="ليه الكانز الدايت بيعوم والعادي بيغرق؟",
          music=_m, credit=_c, lines=lines(
    ("E", "حطيت كانزين في الحوض… واحد غطس وواحد عام!"),
    ("P", "الكانز العادي فيه سكر كتير… حوالي تسع معالق!"),
    ("P", "السكر ده بيخلّي اللي جوه أتقل من المَيَّة."),
    ("E", "والدايت؟"),
    ("P", "فيه مُحلّي قليل جدًا… فبيبقى أخف شوية من المَيَّة، ويعوم."),
    ("E", "يعني الدايت خفيف بجد… حتى في الحوض!"),
))
HEADER = "ليه الكانز الدايت بيعوم والعادي بيغرق؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الكانز الدايت بيعوم والعادي بيغرق؟ 🥤\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه الكانز الدايت بيعوم والعادي بيغرق؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("حطيت كانزين في", "حطيت"), props=[P("1f964", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تسع", number=("تسع", "تسع", 540, 380, 120), props=[P("1f964", w="الكانز", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("والدايت", "والدايت"), props=[P("1f964", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("حتى في الحوض", "يعني"), confetti="يعني", props=[P("1f964", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
