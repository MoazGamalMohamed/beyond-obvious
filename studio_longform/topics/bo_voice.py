# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Why Your Own Voice Sounds Weird on Recordings" (~8.2 min). Fri Mar 19 2027.

Almost everyone cringes at their own recorded voice. The film explains why: your voice reaches your own inner ear
by two roads (through the air, and as vibration through the bones of your skull); the bone road carries the low
notes best, so to yourself you sound deeper and fuller; your middle-ear muscles turn your own voice down while you
speak; and a recording only catches the air road, which is close to what everyone else hears. Then the psychology
(we prefer what is familiar: the mirror-photo study, the 2013 voice-rating study), what happens when the skull
"leaks" (superior canal dehiscence), bone-conduction headphones, and how to make peace with your voice.
All visuals are our own drawings.

Facts (checked Dec 15 2026; rounded on screen):
- Own voice reaches the cochlea by air conduction and by bone conduction (G. von Bekesy, 1949). Measurements put the
  two contributions in the same range, with bone conduction relatively strongest at low frequencies
  (Reinfeldt, Ostli, Hakansson & Stenfelt 2010, J. Acoust. Soc. Am. 128:751).
- Fundamental frequency of adult speech roughly 85-180 Hz (men) and 165-255 Hz (women): "about 100 to 250 times a
  second" for the vocal folds.
- Speed of sound: air about 343 m/s at 20 C; bone (cortical) roughly 3,000-4,000 m/s.
- Middle-ear muscles (stapedius, tensor tympani) contract during vocalisation and reduce the level reaching the inner
  ear (acoustic reflex / vocalisation-related middle-ear muscle activity).
- Occlusion effect: closing the ear canal boosts low-frequency bone-conducted sound (strongly below about 1 kHz).
- "Voice confrontation": Holzman & Rousey (1966) described the discomfort of hearing one's recorded voice.
- Hughes & Harrison (2013, Perception 42:941): people rated recordings of their own voice, when they did not
  recognise it as theirs, as more attractive than other listeners rated it.
- Mita, Dermer & Knight (1977, J. Pers. Soc. Psychol. 35:597): people preferred mirror-image photos of themselves;
  their friends preferred the true photos. Mere-exposure effect: R. Zajonc (1968).
- Superior canal dehiscence syndrome: L. Minor et al. (1998); missing bone over the superior semicircular canal;
  symptoms include hearing one's own eye movements, heartbeat and a booming own voice (autophony); can be repaired
  surgically.
- Bone-conduction headphones sit on the cheekbones. Beethoven is said to have used a rod held in his teeth against
  the piano to hear by bone conduction (told as a story, not documented in detail).
"""

TITLE = "Why Your Own Voice Sounds Weird on Recordings"
SLUG = "BeyondObvious_Own_Voice_on_Recordings"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "That's Not Me"),
    ("hour",    "Two Roads to Your Ear"),
    ("week",    "The Bass Only You Hear"),
    ("year",    "Your Ears Turn You Down"),
    ("k1000",   "Why It Bothers You"),
    ("million", "When the Skull Leaks"),
    ("payoff",  "Which One Is Real?"),
]

PAL = {   # Beyond Obvious: deep night, signal orange, signature yellow
    "cold":    ("0e0a14", "FF8A4C", "FFC23D"),
    "hour":    ("0c1226", "73E0FF", "FFC23D"),
    "week":    ("120c18", "FFC23D", "73E0FF"),
    "year":    ("160c14", "FF8A4C", "FFC23D"),
    "k1000":   ("0e1030", "73E0FF", "FF8A4C"),
    "million": ("0c1a1e", "7DE3A0", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF8A4C"),
}

CLIPS = {}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: a coin dropped from the top of a skyscraper. Would it really kill someone on the street below?",
            card="Next Friday: A Coin From a Skyscraper Won't Kill You")
COMMENT = "Be honest: do you skip your own voice notes? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You record a voice message, play it back, and something is wrong. That voice is too thin, too high, and nothing like you.",
      title="THAT'S NOT ME", viz="recorder"),
    S("cold", "shot",
      "Almost everyone feels this. Psychologists even have a name for it: voice confrontation. The squirm of meeting your own recorded voice.",
      viz="recorder", vopt={"cringe": True}),
    S("cold", "shot",
      "But here's the uncomfortable part. The voice on the recording is the one everybody else hears, every day. The voice in your head is the one only you have ever heard.",
      viz="voicehead", vopt={"mic": True}),
    S("cold", "shot",
      "So why are they different? It isn't your phone. It's your skull. And the answer means you have never once heard your own voice the way the rest of the world does.",
      viz="voicehead", vopt={"path": "bone"}),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. TWO ROADS ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with where your voice is made. Deep in your throat, two small folds of tissue snap open and shut as air from your lungs pushes through.",
      viz="folds"),
    S("hour", "shot",
      "They do it about a hundred to two hundred and fifty times every second when you talk. Each snap is a tiny puff of air, and together they make a buzz. Your mouth and tongue shape that buzz into words.",
      viz="folds"),
    S("hour", "shot",
      "When someone else listens to you, there's only one way the sound reaches them. It leaves your mouth, travels through the air, and goes into their ears.",
      viz="voicehead", vopt={"path": "air"}),
    S("hour", "shot",
      "Your own ears get that same sound. It leaves your mouth, curls around your head, and goes in. That's road number one: through the air.",
      viz="voicehead", vopt={"path": "air"}),
    S("hour", "statement",
      "But you have a second road that nobody else has.",
      title="A SECOND ROAD", viz="voicehead", vopt={"path": "bone"}),
    S("hour", "shot",
      "That buzz in your throat doesn't only go out of your mouth. It shakes your whole head: your jaw, your teeth, your skull. And the bone carries those vibrations straight to your inner ear.",
      viz="voicehead", vopt={"path": "bone"}),
    S("hour", "shot",
      "Sound actually moves faster in bone than in air. In air it travels at about three hundred and forty metres a second. In bone, at a few thousand. About ten times faster.",
      viz="speeds"),
    S("hour", "shot",
      "So your inner ear gets two copies of your voice at once, mixed together: one through the air, one through your own skull. Scientists call the second one bone conduction.",
      viz="voicehead"),
    S("hour", "shot",
      "And when they measured it, the bone road turned out not to be a small side effect. It's roughly as loud as the air road. Half of what you hear of yourself never leaves your head.",
      viz="voicehead"),

    # ==================== 2. THE BASS ONLY YOU HEAR ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Here's why it matters. Your skull is not a fair messenger. It's heavy and solid, and heavy things pass on slow, deep vibrations much better than fast, high ones.",
      viz="spectrum", vopt={"upto": 1}),
    S("week", "shot",
      "So the bone road adds mostly bass. Low notes, the warm, rumbly part of your voice. Mix it with the air road, and the voice you hear is deeper and fuller than the one that actually comes out.",
      viz="spectrum"),
    S("week", "statement",
      "Inside your head, you've got a built in bass boost. Nobody else gets it.",
      title="A BUILT IN BASS BOOST", viz="spectrum"),
    S("week", "shot",
      "Now record yourself. A microphone sits out in the air, in front of you. It can't feel your skull shaking. It only catches road number one.",
      viz="voicehead", vopt={"mic": True}),
    S("week", "shot",
      "So when you play it back, the bass boost is gone. Your voice comes back to you through the air alone, and to your ears it sounds higher, thinner, and weaker than you're used to.",
      viz="spectrum", vopt={"upto": 1}),
    S("week", "shot",
      "You can feel the bone road right now. Put your hand flat on top of your head and hum. That buzz in your palm is your voice, travelling through your skull.",
      viz="voicehead", vopt={"path": "bone"}),
    S("week", "shot",
      "It's the same reason crunchy food sounds so loud to you, and so quiet to the person next to you. You hear your own chewing mostly through your jaw bone.",
      viz="voicehead", vopt={"path": "bone"}),
    S("week", "shot",
      "And a cheap phone makes it a little worse. A small microphone and a tiny speaker lose some of the low notes too. But even the best studio microphone can't put back the part that only travels through bone.",
      viz="recorder"),

    # ==================== 3. YOUR EARS TURN YOU DOWN ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "There's a second trick going on inside your ear. Behind your eardrum sit the three smallest bones in your body. They pass the sound from the eardrum to the inner ear.",
      viz="reflex", vopt={"stage": 1}),
    S("year", "shot",
      "Attached to the last one, the stirrup, is the smallest muscle in your body. It's called the stapedius. And when you start to speak, it tightens.",
      viz="reflex"),
    S("year", "shot",
      "Pulling on the stirrup stiffens the chain of bones, so less sound gets through. Your ears turn down the volume on your own voice, while you're talking.",
      viz="reflex"),
    S("year", "statement",
      "Your body hears you, and decides you're too loud.",
      title="VOLUME DOWN", viz="reflex"),
    S("year", "shot",
      "That makes sense. Your mouth is just a few centimetres from your ears. Without that muscle, your own voice would drown out everything around you, every time you spoke.",
      viz="reflex"),
    S("year", "shot",
      "Here's a test you can try right now. Push a finger gently into each ear and hum. Your voice suddenly gets louder and deeper, not quieter.",
      viz="plugtest"),
    S("year", "shot",
      "With your ears blocked, the bass coming through your skull can't escape out of the ear canal. It bounces back in. Audiologists call it the occlusion effect, and it's why people hate the sound of their voice in new ear plugs or hearing aids.",
      viz="plugtest"),
    S("year", "shot",
      "If that just changed how you hear yourself, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="voicehead"),

    # ==================== 4. WHY IT BOTHERS YOU ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So the recording sounds different. But different isn't the same as bad. Why does it make so many people actually cringe?",
      viz="recorder", vopt={"cringe": True}),
    S("k1000", "shot",
      "Part of the answer is in your mirror. In nineteen seventy seven, psychologists photographed people, then showed them their real photo and a flipped, mirror version.",
      viz="selfmirror"),
    S("k1000", "shot",
      "People liked their mirror image better. Their friends liked the real photo better. Each side preferred the face they were used to seeing.",
      viz="selfmirror"),
    S("k1000", "statement",
      "We like what we know. Your voice in your head is the one you know.",
      title="WE LIKE WHAT WE KNOW", viz="selfmirror"),
    S("k1000", "shot",
      "Psychologists call it the mere exposure effect. The more often we meet something, the more we tend to like it. You've heard your inside voice every day of your life.",
      viz="spectrum"),
    S("k1000", "shot",
      "The recording breaks that. It's like a stranger using your words. And because it's you, you listen for every flaw.",
      viz="recorder"),
    S("k1000", "shot",
      "But here's the twist. In a study in twenty thirteen, people rated how attractive lots of recorded voices were. Hidden among them was their own, and most didn't notice.",
      viz="study"),
    S("k1000", "shot",
      "When they didn't know it was theirs, people rated their own voice more attractive than strangers did. It isn't that we hate our voice. We just hate being surprised by it.",
      viz="study"),

    # ==================== 5. WHEN THE SKULL LEAKS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Bone conduction is usually quiet and helpful. But for a small number of people, it gets turned up to a level that's hard to live with.",
      viz="canal", vopt={"stage": 1}),
    S("million", "shot",
      "Deep in your ear, next to the hearing part, are three loops of fluid that sense balance. Normally, a thin layer of bone sits over the top one.",
      viz="canal", vopt={"stage": 1}),
    S("million", "shot",
      "In some people, that bone has a tiny gap. Doctors described it in nineteen ninety eight, and called it superior canal dehiscence.",
      viz="canal"),
    S("million", "shot",
      "With that gap, sounds inside the body leak straight into the ear. Patients describe hearing their own heartbeat, their footsteps, even their eyes moving in their sockets. And their own voice booms.",
      viz="canal"),
    S("million", "statement",
      "Some people can hear their own eyes move.",
      title="HEARING YOUR EYES MOVE", viz="canal"),
    S("million", "shot",
      "The good news is it can be fixed. Surgeons can patch the gap, and for many patients the noise inside their head goes quiet again.",
      viz="canal", vopt={"stage": 1}),
    S("million", "shot",
      "Engineers have turned the same road into a product. Bone conduction headphones don't go in your ears at all. They rest on your cheekbones and shake your skull, gently.",
      viz="bonephones"),
    S("million", "shot",
      "Runners and cyclists use them, because their ears stay open to traffic. And the music reaches them by the very same road their own voice does.",
      viz="bonephones"),
    S("million", "shot",
      "There's a famous story that Beethoven, losing his hearing, held a rod between his teeth and rested it on his piano, so he could feel the notes through his jaw.",
      viz="bonephones", vopt={"beethoven": True}),

    # ==================== 6. WHICH ONE IS REAL ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So which voice is the real you? If real means what everyone else hears, the answer is the recording. A good microphone, played back on good headphones, comes close.",
      viz="voicehead", vopt={"mic": True}),
    S("payoff", "shot",
      "The voice in your head is real too. It's just private. A version with extra bass, a little volume turned down, mixed specially for one listener.",
      viz="voicehead"),
    S("payoff", "shot",
      "And the cringe fades. Singers, radio hosts and actors hear their recordings all the time, and most of them stopped noticing long ago.",
      viz="vtips", vopt={"upto": 2}),
    S("payoff", "shot",
      "If you want to get there faster, record yourself for a minute a day and listen back on headphones, not a tiny phone speaker. Exposure works in your favour too.",
      viz="vtips"),
    S("payoff", "shot",
      "So here's the whole story. Your voice reaches you by two roads, through the air and through your bones. The bone road adds bass.",
      viz="vrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "A tiny muscle turns your own voice down while you talk, and a recording only catches the air. The sound you cringe at is simply your voice, without your skull.",
      viz="vrecap"),
    S("payoff", "statement",
      "That voice on the recording is the one your friends love. They've just never heard the other one.",
      title="THE ONE THEY KNOW", viz="recorder"),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Almost everyone cringes at their own recorded voice. It isn't your phone. It's your skull.

Inside: how your vocal folds make sound, the two roads your voice takes to your own inner ear (air and bone conduction), why the bone road adds bass, the tiny stapedius muscle that turns your voice down while you speak, the occlusion effect you can try right now, the mirror-photo study and the 2013 voice-rating study, superior canal dehiscence (people who can hear their own eyes move), bone-conduction headphones, Beethoven's rod, and which voice is the real you.

Sources: G. von Bekesy (1949); Reinfeldt et al., J. Acoust. Soc. Am. (2010); Holzman & Rousey (1966); Hughes & Harrison, Perception (2013); Mita, Dermer & Knight, J. Pers. Soc. Psychol. (1977); R. Zajonc (1968); L. Minor et al. (1998). Figures are rounded. All visuals are our own drawings."""

TAGS = "#science #psychology #hearing #voice #beyondobvious"

THUMB = {
    "viz": ("recorder", {"shift": 420}),
    "lines": [("THAT'S", "F4F7FB"), ("NOT ME?!", "FFC23D")],
    "sub": "Why your voice sounds weird on recordings.",
    "size": 120,
}
