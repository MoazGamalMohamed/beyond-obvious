# -*- coding: utf-8 -*-
"""FS-A07 — لو وقعت في ثقب أسود؟ (Set A). Facts: near a stellar-mass black hole tides stretch you head-to-foot
('spaghettification'). A distant observer sees the infaller slow down and redden/fade at the event horizon and
never sees them cross it (gravitational time dilation + redshift)."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A07", kind="لو", title="لو وقعت في ثقب أسود… اللي برّه هيشوف إيه؟ 🕳️",
          hook="لو وقعت في ثقب أسود؟", music=_m, credit=_c, lines=lines(
    ("E", "لو نطيت في الحفرة السودا دي… هيجرالي إيه؟"),
    ("P", "قبل ما تدخل… جسمك بيطول زي المكرونة."),
    ("P", "الجاذبية بتسحب رجليك أكتر من راسك بكتير… وتطول وتطول!"),
    ("E", "طب واللي واقف برّه… هيشوف إيه؟"),
    ("P", "هيشوف اللي وقع بيهدّي ويبهت عند الحافة… ومش هيعدّيها أبدًا."),
    ("E", "يعني هفضل واقفة على الباب… زي الضيف اللي مش عايز يمشي!"),
))
HEADER = "لو وقعت في ثقب أسود؟"
TAIL = 1.4
CAPTION = "وقعت في ثقب أسود… وصاحبك برّه بيتفرج. هيشوف إيه؟ 🕳️\n#فى_سبيل_العلم #لو #الفضاء #فيزياء"
PIN = "تنط في ثقب أسود عشان تعرف جواه إيه؟ 👀"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("ثقب أسود!", "السودا"),
         props=[P("1f573_fe0f", w="الحفرة", x=800, y=560, size=260, anim="spin")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f573_fe0f", w=0, x=540, y=640, size=380, anim="spin"),
         P("1f35d", w="المكرونة", x=830, y=420, size=200, anim="pop"),
         P("1f9cd", w="بيطول", x=280, y=520, size=200, anim="stretch")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f9cd", w=0, x=540, y=660, size=260, anim="stretch")],
         labels=[("زي الخيط!", "وتطول", 540, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("هيشوف إيه؟", "هيشوف"),
         props=[P("1f440", w="هيشوف", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f573_fe0f", w=0, x=540, y=760, size=400, anim="spin"),
         P("1f9cd", w="بيهدّي", x=540, y=500, size=200, anim="fade")], labels=[("أبدًا!", "أبدًا", 540, 300)]),
    dict(shot="react", who="E", mood="smug", arms="hips", bg="burst3", sticker=("ضيف تقيل!", "الضيف"),
         props=[P("1f6aa", w="الباب", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
