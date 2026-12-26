# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You Can't Tickle Yourself. Your Brain Knows Why" (~8.5 min). Fri Feb 12 2027.

Everyone has tried it and it never works. The reason is a prediction: every time you move, your brain sends a
copy of the command to a predictor, and whatever touch it expects gets turned down. From there: the tickle robot,
why the world doesn't jump when your eyes move, laughing rats, when the prediction breaks, and the playground
fight that nobody started.

Facts (checked Dec 14 2026; rounded on screen):
- Blakemore, Wolpert & Frith (Nature Neuroscience 1998): self-produced touch was rated less intense and
  ticklish; fMRI showed less activity in the somatosensory cortex for self-produced touch, and the cerebellum is
  thought to predict the sensory result of one's own movement.
- Blakemore, Frith & Wolpert (J Cogn Neurosci 1999): participants moved a robot arm that stroked their other
  palm; adding a delay of 100-300 ms (or rotating the stroke) made self-produced touch feel more ticklish; with
  enough delay it felt about as ticklish as touch from someone else (The Conversation summary, 2016).
- Efference copy / corollary discharge: a copy of the motor command predicts the sensory result; the world does
  not appear to move when you move your eyes, but it does when the eyeball is nudged from outside (Helmholtz).
- Blakemore et al. (Psychological Medicine 2000): people with schizophrenia who experience auditory
  hallucinations or passivity (delusions of control) rated self-produced tickle as ticklish as external tickle.
- Ishiyama & Brecht (Science 354:757, Nov 2016): tickled rats emit ~50 kHz ultrasonic calls and do joy jumps
  ("Freudensprunge"); trunk somatosensory cortex neurons fire during tickling; anxiety (bright raised platform)
  suppresses calls; stimulating those neurons alone evokes calls. Belly most ticklish.
- Human hearing tops out around 20 kHz.
- Hall & Allin (American Journal of Psychology 1897) named knismesis (light, itchy) and gargalesis (hard,
  laughter-inducing).
- Harris & Christenfeld (Psychonomic Bulletin & Review 1999, "Can a machine tickle?"): people laughed as much
  when they believed a machine was tickling them as when they believed a person was.
- Davila Ross, Owren & Zimmermann (Current Biology 2009): acoustic analysis of tickle-induced laughter in infant
  and juvenile great apes and human infants traces laughter to a shared ancestor.
- Speaking-induced suppression: auditory cortex responds less to one's own speech than to the same sound played
  back (Houde, Nagarajan, Sekihara & Merzenich, J Cogn Neurosci 2002).
- Shergill, Bays, Frith & Wolpert (Science 2003, "Two eyes for an eye"): six pairs, each told to press back with
  the force they had just felt; force rose by about 38 % on each turn. Self-made force is perceived as weaker.
"""

TITLE = "You Can't Tickle Yourself. Your Brain Knows Why"
SLUG = "BeyondObvious_You_Cant_Tickle_Yourself"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Try It"),
    ("hour",    "The Brain That Predicts Itself"),
    ("week",    "The Tickle Robot"),
    ("year",    "Why Tickling Exists"),
    ("k1000",   "When the Prediction Breaks"),
    ("million", "The Fight Nobody Started"),
    ("payoff",  "What You Never Notice"),
]

PAL = {   # Beyond Obvious: deep plum night, warm pink, signature yellow
    "cold":    ("140c22", "FF85A8", "FFC23D"),
    "hour":    ("0e1030", "73E0FF", "FFC23D"),
    "week":    ("120e2a", "FF85A8", "73E0FF"),
    "year":    ("16102a", "FFC23D", "FF85A8"),
    "k1000":   ("100c26", "C9A6FF", "FFC23D"),
    "million": ("1a0e1e", "FF8A5C", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF85A8"),
}

CLIPS = {
    # NASA (public domain) + Commons; Commons clips go through lf_prefetch (Wikimedia throttles runners). clip:key@seconds
    "robohand": dict(url="http://images-assets.nasa.gov/video/ksc_082710_robonaut/ksc_082710_robonaut~orig.mp4",
                     credit="NASA Kennedy Space Center, Robonaut 2 (public domain)", ss=24.85, t=1.1),   # hand only: NASA lower-third title + logo 19.5-24 s
    "robolab":  dict(url="http://images-assets.nasa.gov/video/ksc_082710_robonaut/ksc_082710_robonaut~orig.mp4",
                     credit="NASA Kennedy Space Center, Robonaut 2 (public domain)", ss=29.2, t=6.5),   # whole robot in the lab, clean to 41 s
    "robo2":    dict(url="http://images-assets.nasa.gov/video/ksc_082710_robonaut/ksc_082710_robonaut~orig.mp4",
                     credit="NASA Kennedy Space Center, Robonaut 2 (public domain)", ss=86.0, t=7.0),
    "ape":      dict(file="File:2023-08-18 ZOO LJUBLJANA - Pan troglodytes.webm"),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: why a crash at fifty kilometres an hour hits like falling off a three-storey building.",
            card="A new film every Friday")
COMMENT = "Be honest: where are you most ticklish? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Try something for me. Take one finger and run it, very lightly, across the palm of your other hand. Or the sole of your foot.",
      title="TRY TO TICKLE YOURSELF", viz="two"),
    S("cold", "shot",
      "Nothing. Maybe a faint itch. Now picture someone else doing exactly the same thing, same finger, same spot, same speed.",
      viz="loop", vopt={"who": "other"}),
    S("cold", "shot",
      "You're already squirming. Same touch, same skin, completely different feeling.",
      imgs=["clip:ape@2"]),
    S("cold", "statement",
      "Your skin can't tell the difference. Your brain can, and it does it before the touch even lands.",
      title="YOUR BRAIN GETS THERE FIRST", viz="loop", vopt={"who": "self"}),
    S("cold", "shot",
      "The trick it uses runs every second of your life. It's why the world doesn't jump when your eyes move, and it's why playground fights always get worse. Let's take it apart.",
      viz="loop", vopt={"who": "self"}),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE BRAIN THAT PREDICTS ITSELF ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Every time you move, your brain sends a command to your muscles. Lift that finger, press here, stroke there.",
      viz="loop", vopt={"who": "self"}),
    S("hour", "shot",
      "But it also sends a copy of that command somewhere else, to a part of the brain whose whole job is to predict what that movement is going to feel like.",
      viz="loop", vopt={"who": "self"}),
    S("hour", "shot",
      "Then the touch arrives, and the brain subtracts the prediction from what you actually feel. Whatever was expected gets turned down. What's left is the surprise.",
      viz="loop", vopt={"who": "self"}),
    S("hour", "shot",
      "When you tickle yourself, the prediction is perfect. You know exactly where the finger is going and exactly when. So almost nothing is left over.",
      viz="loop", vopt={"who": "self"}),
    S("hour", "shot",
      "When someone else does it, there's no command, no copy, and nothing to subtract. The whole touch hits you as a surprise. And surprise is what makes a tickle.",
      viz="loop", vopt={"who": "other"}),
    S("hour", "shot",
      "You can see the same trick with your eyes. Look left, then right. The room stays perfectly still, even though the picture on the back of your eye just slid across.",
      viz="eye"),
    S("hour", "shot",
      "Your brain predicted that slide, so it cancelled it. But if something nudges your eyeball from the side instead, there's no command and no prediction. And the whole world jumps.",
      viz="eye"),
    S("hour", "shot",
      "And it has to work this way. Your clothes touch you all day. Your fingers brush each other a thousand times an hour. If your brain treated every one of those as news, you'd never notice the one touch that matters, like a spider on your neck.",
      viz="two"),
    S("hour", "statement",
      "You don't feel the world. You feel the difference between the world and what you expected.",
      title="YOU FEEL THE SURPRISE", viz="eye"),

    # ==================== 2. THE TICKLE ROBOT ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "In the late nineteen nineties, a team at University College London decided to test this with a robot.",
      imgs=["clip:robohand@0*0.3", "clip:robolab@0*0.8"]),
    S("week", "shot",
      "You hold a little handle and move it. A robot arm copies your movement and strokes a piece of foam across the palm of your other hand. You're tickling yourself, just through a machine.",
      imgs=["clip:robo2@1"]),
    S("week", "shot",
      "With no delay, it felt like nothing much, just like tickling yourself by hand. Then the researchers made the robot a fraction of a second late.",
      viz="robot"),
    S("week", "shot",
      "A tenth of a second, and it got more ticklish. Two tenths, more again. Around three tenths of a second, it started to feel like someone else was doing it.",
      viz="robot"),
    S("week", "shot",
      "Twisting the direction of the stroke did the same thing. Anything that made the touch stop matching the prediction brought the tickle back.",
      imgs=["clip:robolab@3*0.8"]),
    S("week", "shot",
      "Three tenths of a second is about the time it takes to blink. That's how tight the prediction is. Your brain doesn't just know what you'll feel, it knows when, almost to the blink.",
      viz="robot"),
    S("week", "shot",
      "In a brain scanner, the same team saw it happen. The area that processes touch was noticeably quieter when the touch was self-made. And a structure at the back of the brain, the cerebellum, seems to be the one doing the predicting.",
      viz="brain", vopt={"who": "self"}),
    S("week", "statement",
      "So a tickle isn't in your skin. It's in the gap between what you expect and what you get.",
      title="A TICKLE IS A GAP", viz="brain", vopt={"who": "self"}),

    # ==================== 3. WHY TICKLING EXISTS ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Scientists split tickles into two kinds. The light one, a feather or an ant crawling up your arm, is called knismesis. It itches. It doesn't make you laugh.",
      viz="two"),
    S("year", "shot",
      "The heavy one, fingers in the ribs, is gargalesis. That's the one that makes you laugh until you can't breathe.",
      viz="two"),
    S("year", "shot",
      "And humans aren't the only ones who do it. Tickle a young chimpanzee or a gorilla, and it pants out a breathy laugh. Recordings of that laughter across the great apes and us trace it back to a common ancestor, millions of years ago.",
      imgs=["clip:ape@2"]),
    S("year", "shot",
      "Even rats laugh. In twenty sixteen, researchers in Berlin tickled rats on the belly, and the rats squeaked, and jumped for joy, and chased the tickling hand for more.",
      viz="hearing"),
    S("year", "shot",
      "You'd never hear it. The rat's laugh is at about fifty kilohertz, far above the top of human hearing.",
      viz="hearing"),
    S("year", "shot",
      "Stressed rats, though, on a bright, exposed platform, barely laughed at all. Tickling only works when you feel safe.",
      viz="hearing"),
    S("year", "shot",
      "Charles Darwin noticed the same thing in eighteen seventy two. A child tickled by a stranger may scream in fear. The mind, he wrote, has to be in a pleasurable state first.",
      imgs=["clip:ape@10"]),
    S("year", "shot",
      "So why would evolution keep such a strange reflex? One idea is play fighting. The most ticklish spots, the ribs, the belly, the neck, the armpits, are the ones you'd most need to protect. Tickle games may be practice.",
      imgs=["clip:ape@18"]),
    S("year", "shot",
      "One clever study tested whether tickling is really about another person. People were told a machine would tickle them. They laughed just as much as when they thought it was a person.",
      imgs=["clip:robo2@3"]),
    S("year", "statement",
      "It isn't the person that matters. It's that the touch didn't come from you.",
      title="NOT FROM YOU", viz="loop", vopt={"who": "other"}),

    # ==================== 4. WHEN THE PREDICTION BREAKS ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So what happens if the copy of the command never arrives, if your brain stops tagging your own actions as yours?",
      viz="loop", vopt={"who": "broken"}),
    S("k1000", "shot",
      "Then your own touch would feel like someone else's. And that's exactly what the same team found in some people with schizophrenia.",
      viz="loop", vopt={"who": "broken"}),
    S("k1000", "shot",
      "People who heard voices, or felt that their movements were being controlled from outside, could tickle themselves. Their own touch felt as ticklish as the experimenter's.",
      viz="brain", vopt={"who": "self"}),
    S("k1000", "shot",
      "Healthy volunteers, in the same test, couldn't do it at all. For them, self-tickling stayed as flat as ever.",
      viz="loop", vopt={"who": "self"}),
    S("k1000", "shot",
      "And that gives a hint about the voices themselves. If your brain fails to tag your own inner speech as yours, it may arrive as if someone else were talking.",
      viz="loop", vopt={"who": "broken"}),
    S("k1000", "statement",
      "The quiet little prediction that stops you tickling yourself is also part of how you know you're you.",
      title="HOW YOU KNOW YOU'RE YOU", viz="loop", vopt={"who": "self"}),

    # ==================== 5. THE FIGHT NOBODY STARTED ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "There's a side effect of this trick that you've definitely seen. If your own touch feels weaker, then your own push feels weaker too.",
      imgs=["clip:ape@14"]),
    S("million", "shot",
      "In two thousand and three, the same lab put pairs of people face to face. One pressed down on the other's finger. The other had to press back with exactly the same force. Then they took turns.",
      viz="escalate"),
    S("million", "shot",
      "Every single turn, the force went up, by about thirty eight percent on average. Each person was sure they were matching. Each person felt they'd been pushed harder than they pushed.",
      viz="escalate"),
    S("million", "shot",
      "Because your brain dims your own force, you always press a bit harder to make it feel equal. And so does the other person.",
      viz="escalate"),
    S("million", "shot",
      "Then the researchers gave people a joystick instead, so they set the force with a lever and not with their own finger. Suddenly they matched almost perfectly. No prediction to dim it, no escalation.",
      viz="escalate"),
    S("million", "shot",
      "If that one surprised you, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", imgs=["clip:ape@26"]),
    S("million", "shot",
      "So the next time two kids are shoving each other, and both swear the other one hit harder, they might both be telling the truth. As far as their brains can tell.",
      imgs=["clip:ape@22"]),
    S("million", "statement",
      "Nobody started it. Their brains did.",
      title="NOBODY STARTED IT", viz="escalate"),

    # ==================== 6. WHAT YOU NEVER NOTICE ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So here's what's running in the background, every second you're awake.",
      viz="cancels", vopt={"upto": 1}),
    S("payoff", "shot",
      "Your brain cancels your own touch, which is why you can't tickle yourself. It cancels your own eye movements, so the world holds still.",
      viz="cancels", vopt={"upto": 2}),
    S("payoff", "shot",
      "It dims your own strength, which is why a shove back always comes out harder. And when you speak, the hearing part of your brain turns down its response to your own voice.",
      viz="cancels", vopt={"upto": 4}),
    S("payoff", "shot",
      "Almost everything you feel has been edited first, by a brain that predicts its own moves and only shows you the surprises.",
      viz="loop", vopt={"who": "self"}),
    S("payoff", "shot",
      "So go ahead, try once more to tickle yourself. That nothing you feel is your brain doing its job perfectly.",
      viz="loop", vopt={"who": "self"}),
    S("payoff", "statement",
      "You can't surprise yourself. And that's exactly why you can't tickle yourself.",
      title="YOU CAN'T SURPRISE YOURSELF", viz="loop", vopt={"who": "self"}),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Try to tickle yourself. Nothing happens. Your brain sends a copy of every movement command to a predictor, and whatever touch it expects gets turned down before you feel it. A tickle is the gap between what you expect and what you get.

Inside: the tickle robot that made self-touch ticklish again with a three-tenths-of-a-second delay, why the world doesn't jump when your eyes move, the two kinds of tickle, apes and rats that laugh (at 50 kHz!), what happens when the prediction breaks, and the 2003 experiment where every shove came back about 38% harder.

Sources: Blakemore, Wolpert & Frith, Nature Neuroscience 1998; Blakemore, Frith & Wolpert, J Cogn Neurosci 1999; Blakemore et al., Psychological Medicine 2000; Ishiyama & Brecht, Science 2016; Hall & Allin 1897; Harris & Christenfeld 1999; Davila Ross et al., Current Biology 2009; Shergill et al., Science 2003. Figures are rounded."""

TAGS = "#brain #neuroscience #science #tickle #beyondobvious"

THUMB = {
    "img": "clip:robohand@0.5",
    "lines": [("YOU CAN'T", "F4F7FB"), ("TICKLE YOURSELF", "FFC23D")],
    "sub": "Your brain knows why.",
    "size": 118,
}
