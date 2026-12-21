# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Why Glass Floors Terrify You Even When You Know They're Safe" (~8.5 min).
Fri Apr 23 2027. Fear film.

You step onto a glass box 412 metres above Chicago. You know it's safe. Your legs refuse anyway. The film shows why the
floor is safe, then why your body doesn't believe it: a fast fear route that fires before thinking, a balance system
that loses its grip when everything you can see is far away, clear glass that hides the floor, and a wariness of drops
that babies build as soon as they start to crawl. It ends with why that old alarm saved our ancestors, and how people
learn to quiet it.

Facts (checked Dec 2026; rounded on screen):
- Willis Tower Skydeck "The Ledge" (Chicago, opened 2009): glass boxes on the 103rd floor, about 412 m (1,353 ft) up,
  sticking out about 1.3 m (4.3 ft); floor = three layers of half-inch glass laminated into one unit (~3.8 cm); each
  box rated for about 5 tonnes (Skydeck). May 2014: the protective coating on top of a floor cracked; the glass
  underneath was undamaged (Willis Tower statement).
- Laminated safety glass: glass layers bonded by a plastic interlayer; if one layer breaks, the pieces stay stuck and the
  other layers carry the load.
- Fear routes: LeDoux (The Emotional Brain, 1996; Annual Review of Neuroscience 2000): a fast, rough route from the
  thalamus to the amygdala can trigger fear responses before the slower route through the cortex finishes; the body
  responds with a faster heart, sweating, tense muscles, freezing or crouching.
- Height and balance: Brandt et al., Acta Otolaryngologica 1980 ("physiological height vertigo"): when the nearest
  things you can see are far away, the eyes can no longer detect the body's small sways, so sway increases and you feel
  unsteady; balance relies on the eyes, the inner ear (vestibular system) and sensors in muscles and joints.
- Visual cliff: Gibson & Walk, Scientific American 1960: 36 infants aged 6-14 months; 27 crawled onto the "shallow"
  side when their mothers called (9 never left the centre board); only 3 of the 27 crept onto the glass over the
  "deep" side. Newborn chicks, and kid goats and
  lambs as soon as they could stand, also avoided the deep side.
- Campos, Bertenthal & Kermoian, Psychological Science 1992: babies who could not yet crawl showed a slowing heart rate
  over the drop (interest); experienced crawlers showed a faster heart rate (wariness). Wariness of heights grows with
  crawling experience.
- Huppert, Grill & Brandt, Journal of Neurology 2013 (about 3,500 adults): lifetime visual height intolerance ~28 %
  (about 1 in 3); fear of heights as a phobia (acrophobia) ~6 %.
- Skydeck: on a clear day the view reaches four states (Illinois, Indiana, Michigan, Wisconsin).
- Falls: WHO fact sheet (2021): about 684,000 people die from falls each year, the second leading cause of unintentional
  injury death after road traffic injuries.
- Freeman et al., Lancet Psychiatry 2018: automated virtual-reality therapy, 100 adults with fear of heights; on average
  the fear score dropped by about two-thirds (68 %) in the VR group.
All visuals are our own drawings plus public-domain / CC footage from Wikimedia Commons.
"""

TITLE = "Why Glass Floors Terrify You Even When You Know They're Safe"
SLUG = "BeyondObvious_Why_Glass_Floors_Terrify_You"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "412 Metres of Air"),
    ("hour",    "The Ledge"),
    ("week",    "Two Roads to Fear"),
    ("year",    "The Wobble"),
    ("k1000",   "Born Afraid?"),
    ("million", "The Alarm That Saved Us"),
    ("payoff",  "Your Brain Isn't Broken"),
]

PAL = {   # Beyond Obvious: deep night, signature yellow, glass cyan, alarm red
    "cold":    ("0c1226", "FFC23D", "8FE6FF"),
    "hour":    ("0b1418", "8FE6FF", "FFC23D"),
    "week":    ("160c10", "FF6A5C", "FFC23D"),
    "year":    ("0c1020", "8FD3FF", "FFC23D"),
    "k1000":   ("101410", "B6E07A", "FFC23D"),
    "million": ("140c14", "FF8A9A", "8FE6FF"),
    "payoff":  ("0e1030", "FFD24D", "8FE6FF"),
}

CLIPS = {   # Wikimedia Commons; same specs as earlier films so they come from the lf-clips mirror
    "city":        dict(file="File:Time-lapse of New York City skyline July 2023.webm", ss=0, t=60),
    "beach_drone": dict(file="File:Aerial view of sand beach. Top view sea waves. Drone footage.webm"),
    "coast":       dict(file="File:Oregon Coast Odyssey- FPV Drone Captures Stunning Ocean Views.webm", ss=5, t=60),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: why we're the only animals that cry when we're sad.",
            card="Next Friday: Only Humans Cry When They're Sad. Why?")
COMMENT = ("Would you step out onto a glass floor 412 metres up? And what's the one height you'd never try? 👇")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You're on the hundred and third floor of a skyscraper in Chicago. In front of you, a box made of glass sticks out into the sky. Under it, four hundred and twelve metres of air.",
      title="412 METRES OF AIR", viz="gl_ledge", vopt={"stage": 0}),
    S("cold", "shot",
      "You know it's safe. Millions of people have stood there. You watched a child jump on it a minute ago. And still, your legs won't move.",
      viz="gl_ledge", vopt={"stage": 1}),
    S("cold", "shot",
      "Your heart is racing. Your hands are wet. Some part of you is screaming that you're about to fall. Why does your body ignore what your brain knows?",
      imgs=["clip:city@20"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE LEDGE ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "The place is real. It's called the Ledge, at the top of the Willis Tower. Four glass boxes, each sticking out about one point three metres from the side of the building. On a clear day, you can see four states from up there.",
      viz="gl_ledge", vopt={"stage": 2}),
    S("hour", "shot",
      "The floor isn't one sheet of glass. It's three layers, bonded together with a tough plastic film in between. Almost four centimetres thick.",
      viz="gl_layers", vopt={"stage": 0}),
    S("hour", "shot",
      "That's the same idea as a car windscreen. If one layer cracks, the pieces stay stuck to the plastic, and the other layers keep holding the weight.",
      viz="gl_layers", vopt={"stage": 1}),
    S("hour", "shot",
      "Each box is built to hold about five tonnes. That's roughly the weight of a large elephant, standing on a floor meant for a few people.",
      viz="gl_weight"),
    S("hour", "shot",
      "In twenty fourteen, visitors heard a crack, and saw a spider web of lines under their feet. It made the news all over the world.",
      viz="gl_crack", vopt={"stage": 0}),
    S("hour", "shot",
      "But it was only a thin protective coating on top, made to stop scratches. It did its job. The glass underneath wasn't damaged at all.",
      viz="gl_crack", vopt={"stage": 1}),
    S("hour", "shot",
      "So the floor is safe. Seriously safe. The problem isn't the glass. The problem is you. Or rather, three systems inside you that never got the memo.",
      viz="gl_ledge", vopt={"stage": 1}),

    # ==================== 2. TWO ROADS TO FEAR ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "When your eyes see a drop, the signal takes two roads through your brain. One is fast and rough. The other is slow and careful.",
      viz="gl_roads", vopt={"stage": 0}),
    S("week", "shot",
      "The fast road runs straight to a small, almond-shaped part of the brain called the amygdala. It's your alarm. It doesn't think. It reacts, in a fraction of a second.",
      viz="gl_roads", vopt={"stage": 1}),
    S("week", "shot",
      "The slow road goes through the thinking part of your brain, the part that knows about laminated glass and safety tests. It gets there too, just a little later.",
      viz="gl_roads", vopt={"stage": 2}),
    S("week", "shot",
      "By the time the careful part says, it's fine, the alarm has already rung. Your heart speeds up. Your palms sweat. Your muscles lock, and you want to crouch. It's the same freeze response that keeps an animal still when a hawk flies over.",
      viz="gl_body"),
    S("week", "shot",
      "Even the way you walk changes. On a high walkway, people take shorter, slower steps, stiffen their ankles, and keep their eyes glued to their feet.",
      viz="gl_body", vopt={"walk": True}),
    S("week", "shot",
      "That's why you can't simply talk yourself out of it. You're not arguing with a thought. You're arguing with a reflex that fired before the thought arrived. And that's a good design. When a real edge appears, a split second matters.",
      viz="gl_roads", vopt={"stage": 3}),

    # ==================== 3. THE WOBBLE ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Here's the strange part. Even people who aren't scared at all often feel a little wobbly up there. And that's not just in their heads.",
      imgs=["clip:beach_drone@2"]),
    S("year", "shot",
      "Standing still is never really still. Your body sways a tiny bit all the time, and your brain corrects it using three sources: your eyes, your inner ear, and sensors in your muscles and joints.",
      viz="gl_senses"),
    S("year", "shot",
      "Your inner ear has tiny loops filled with fluid that sense your head turning, and little crystals that sense tilting. They're great at big movements. But the slow, tiny sways of standing still are hard for them to feel.",
      viz="gl_senses", vopt={"ear": True}),
    S("year", "shot",
      "On the ground, your eyes do a lot of that work. When you sway, nearby things seem to shift a little, and your brain catches it instantly.",
      viz="gl_sway", vopt={"stage": 0}),
    S("year", "shot",
      "But high up, everything you can see is far away. When you sway, distant things barely move at all. Your eyes lose track of your own body.",
      viz="gl_sway", vopt={"stage": 1}),
    S("year", "shot",
      "In nineteen eighty, scientists measured it. When the nearest things people could see were far away, their bodies swayed more, and they felt unsteady. They called it height vertigo.",
      viz="gl_sway", vopt={"stage": 2}),
    S("year", "shot",
      "Now add glass. Clear glass hides the one thing your brain is looking for: a surface. Your feet say floor. Your eyes say nothing. Your senses disagree, and your brain treats disagreement as danger.",
      viz="gl_glass"),
    S("year", "shot",
      "That's why some glass floors have frosted edges, or a pattern printed on them. It gives your eyes a floor to believe in. If this changed how you see heights, follow Beyond Obvious. There's a new film every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="gl_glass", vopt={"frost": True}),

    # ==================== 4. BORN AFRAID? ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So were you born with this fear? In nineteen sixty, two scientists built a famous test. A thick sheet of glass over a table, with a checkered pattern right under one half, and far below the other half.",
      viz="gl_cliff", vopt={"stage": 0}),
    S("k1000", "shot",
      "They called it the visual cliff. They put babies on the middle, and asked their mothers to call them from the other side.",
      viz="gl_cliff", vopt={"stage": 1}),
    S("k1000", "shot",
      "And there was no real drop. The glass covered the whole table. The babies could touch it, and pat it with their hands. Their eyes alone told them not to go.",
      viz="gl_cliff", vopt={"stage": 1, "pat": True}),
    S("k1000", "shot",
      "Of thirty six babies, twenty seven left the middle, and every one of them crawled onto the shallow side. Only three crept out over the drop. Even with mom calling, most simply refused. That experiment is still in psychology textbooks today.",
      viz="gl_cliff", vopt={"stage": 2}),
    S("k1000", "shot",
      "Baby goats and lambs avoided the deep side as soon as they could stand. Chicks did it within a day of hatching. For animals that walk from birth, the fear seems to come built in.",
      viz="gl_animals"),
    S("k1000", "shot",
      "Human babies are different. Later studies found that babies who couldn't crawl yet were curious about the drop. Their heart rate slowed down, the way it does when you're interested.",
      viz="gl_crawl", vopt={"stage": 0}),
    S("k1000", "shot",
      "But babies who'd been crawling for a few weeks reacted with a faster heart rate. Wary. Moving around the world, bumping and wobbling, taught them that drops are dangerous.",
      viz="gl_crawl", vopt={"stage": 1}),

    # ==================== 5. THE ALARM THAT SAVED US ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "And it's a lesson worth learning. Falls are one of the biggest killers there is. Around the world, about six hundred and eighty thousand people die from falls every year. Among accidental injuries, only road traffic kills more.",
      viz="gl_falls"),
    S("million", "shot",
      "For our ancestors, living near cliffs, climbing trees and crossing rocky ground, a brain that froze at the edge was a brain that lived to have children.",
      imgs=["clip:coast@10"]),
    S("million", "shot",
      "So we're all a little afraid. In a big survey, about one in three adults said heights make them uneasy. About six in every hundred have a real phobia, strong enough to change how they live.",
      viz="gl_people"),
    S("million", "shot",
      "The good news: this alarm can be retrained. The trick is to face heights a little at a time, until the fast road learns that this drop never hurts you.",
      viz="gl_steps"),
    S("million", "shot",
      "In twenty eighteen, a hundred people with a fear of heights tried a virtual reality program, climbing a virtual building floor by floor. On average, their fear dropped by about two thirds.",
      viz="gl_vr"),
    S("million", "shot",
      "And there's a trick for the next time you're up high. Look at something close, like the frame of the glass, or a railing next to you. A nearby target gives your eyes back their grip, and the wobble eases.",
      viz="gl_sway", vopt={"stage": 3}),

    # ==================== 6. YOUR BRAIN ISN'T BROKEN ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So, back on the Ledge. The glass is three layers thick and built for five tonnes. It's one of the safest floors you'll ever stand on.",
      viz="gl_recap", vopt={"upto": 1}),
    S("payoff", "shot",
      "But your fast alarm reacts before your thinking catches up. Your eyes can't feel your sway. And the clear floor hides the surface your senses are looking for.",
      viz="gl_recap", vopt={"upto": 4}),
    S("payoff", "shot",
      "And that wariness of drops is a lesson you started learning the day you began to crawl, written by millions of years of ancestors who didn't fall.",
      viz="gl_recap", vopt={"upto": 5}),
    S("payoff", "shot",
      "A glass floor is a kind of magic trick. It shows your eyes the one thing your body is built to avoid, while keeping you perfectly safe. That's exactly why skyscrapers and theme parks build them. A safe scare is a thrill.",
      imgs=["clip:beach_drone@12"]),
    S("payoff", "statement",
      "So if your legs freeze on a glass floor, your brain isn't broken. It's an ancient alarm doing exactly what it was built to do. The bravest thing is stepping out anyway.",
      title="IT'S AN ALARM, NOT A FLAW", viz="gl_ledge", vopt={"stage": 3}),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """You're standing on a glass box 412 metres above Chicago. You know it's safe. So why won't your legs move?

Inside: how the Willis Tower's Ledge is built (three layers of laminated glass, rated for about five tonnes) and what really cracked in 2014, the fast fear route that fires before you can think, why everyone feels wobbly up high (your eyes can't see your own sway), why clear glass confuses your senses, the famous 1960 visual cliff experiment, why babies grow wary of drops once they crawl, how deadly falls are, and how virtual reality is helping people beat their fear of heights.

Sources: Willis Tower Skydeck; Gibson & Walk, Scientific American (1960); Campos, Bertenthal & Kermoian, Psychological Science (1992); Brandt et al., Acta Otolaryngologica (1980); LeDoux, Annual Review of Neuroscience (2000); Huppert, Grill & Brandt, Journal of Neurology (2013); WHO falls fact sheet (2021); Freeman et al., Lancet Psychiatry (2018). Figures are rounded. Footage: Wikimedia Commons."""

TAGS = "#science #psychology #fear #brain #beyondobvious"

THUMB = {
    "viz": ("gl_ledge", {"stage": 1, "shift": 380}),
    "lines": [("412 M", "FFC23D"), ("OF AIR", "F4F7FB")],
    "sub": "Why won't your legs move?",
    "size": 130,
}
