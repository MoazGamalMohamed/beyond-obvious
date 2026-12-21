# -*- coding: utf-8 -*-
"""Beyond Obvious: "Only Humans Cry When They're Sad. Why?" (long-form, ~9 min). Slot: Fri 30 Apr 2027.

Premise: plenty of animals make tears, but as far as scientists can tell, only humans cry tears because of feelings.
The film opens the eye's plumbing (three kinds of tears, the three-layer tear film, where tears drain), then asks what
emotional tears are FOR: Darwin thought they were purposeless; modern studies show they are a close-range signal that
makes sadness unmistakable, that tells others you're harmless and need help, that may even carry a chemical message,
and that helps us feel better, mostly because of how people respond. Emotion film for the April batch.
Visuals: our own cairo drawings (lf_cry.py, viz=..., options in vopt={...}) plus Wikimedia Commons footage.

Fact notes (checked Dec 2026; rounded on screen):
- Three kinds of tears: basal (always there, keep the eye wet and clean), reflex (onions, smoke, dust, wind), and
  emotional (psychic) tears. Tear film = three layers: an oily layer on top (meibomian glands in the eyelids), a watery
  middle (lacrimal gland, above the outer corner of each eye) and a mucus layer that holds it onto the eye.
- Blinking spreads the film; tears drain through two tiny holes (puncta) at the inner corner of the eyelids into the
  nose, which is why crying makes your nose run.
- People blink roughly 15-20 times a minute at rest; the film is a few micrometres thick (a hair is ~50-100 um).
- Tears contain salt and lysozyme, an enzyme that breaks down bacterial cell walls; Alexander Fleming described
  lysozyme in 1922 (penicillin 1928).
- Crocodile tears: Shaner & Vliet, BioScience 2007 - 5 of 7 captive caimans/alligators teared while feeding; likely
  from hissing/huffing forcing air through the sinuses past the tear glands. Not emotional.
- Onions: cutting releases syn-propanethial-S-oxide, a gas that irritates the eye and triggers reflex tears.
- Animals have basal and reflex tears; no animal has been shown to shed emotional tears (Vingerhoets, "Why Only Humans
  Weep", Oxford 2013). Darwin, The Expression of the Emotions in Man and Animals (1872), called weeping an "incidental"
  result, of no use in itself.
- Newborns cry loudly but usually without tears for the first weeks; tears appear around 1-3 months.
- Provine, Krosnowski & Brocato, Evolutionary Psychology 2009: digitally removing tears from photos of sad faces made
  them look much less sad; often ambiguous (puzzled, worried, even neutral).
- Hasson, Evolutionary Psychology 2009: tears blur the crier's vision, an honest sign of lowered defences, best seen up
  close; crying out loud reaches far, tears only reach the people near you.
- Vingerhoets et al., Evolutionary Psychology 2016: people feel more connected to tearful faces and say they are more
  willing to help them.
- Agron et al., PLOS Biology 2023: men who sniffed women's emotional tears (versus saline) showed about 44 % less
  aggression in a computer game, and less activity in aggression-related brain areas; tears carry a chemical signal.
  (Gelstein et al., Science 2011: a first chemosignal effect.) Mole rats smear tear-gland (Harderian) secretions on
  their bodies, which reduces attacks by dominant animals (Shanas & Terkel 1997, cited by Agron 2023).
- Gracanin et al., Motivation and Emotion 2015 (sad-film study): people who cried felt worse right after, then, about
  90 minutes later, felt better than before the film. Bylsma, Vingerhoets & Rottenberg 2008 (about 3,000 crying
  episodes): people more often felt better when someone comforted them.
- van Hemert, van de Vijver & Vingerhoets, Cognition and Emotion 2011 (37 countries): women reported crying more often
  than men in every country; people in wealthier, more individualistic countries reported crying more.
- Happy tears (weddings, reunions, winning): Aragon et al., Psychological Science 2015, "dimorphous expressions".
All visuals are our own drawings plus public-domain / CC footage from Wikimedia Commons.
"""

TITLE = "Only Humans Cry When They're Sad. Why?"
SLUG = "BeyondObvious_Only_Humans_Cry_When_Sad"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "The Only Ones"),
    ("hour",    "Three Kinds of Tears"),
    ("week",    "Darwin's Puzzle"),
    ("year",    "A Signal Up Close"),
    ("k1000",   "A Message in the Air"),
    ("million", "Why It Helps"),
    ("payoff",  "Built to Be Seen"),
]

PAL = {   # Beyond Obvious: deep night, signature yellow, tear blue, warm rose
    "cold":    ("0c1226", "FFC23D", "8FD3FF"),
    "hour":    ("0a1420", "8FD3FF", "FFC23D"),
    "week":    ("12100c", "FFC23D", "8FD3FF"),
    "year":    ("0c1020", "8FD3FF", "FF8A9A"),
    "k1000":   ("101014", "B9A0FF", "8FD3FF"),
    "million": ("140c14", "FF8A9A", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "8FD3FF"),
}

CLIPS = {   # Wikimedia Commons; same specs as earlier films so they come from the lf-clips mirror
    "carrain":    dict(file="File:The nighttime attack of freezing rain rattled the front windows of the car..webm"),  # CC BY 4.0
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),                                              # NASA, PD
    "moonclouds": dict(file="File:Arising Moon and clouds.webm"),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: a brand new Beyond Obvious film, to start the month of May.",
            card="Next Friday: A Brand New Film")
COMMENT = ("What's the last thing that made you cry happy tears? 👇")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "A dog whimpers when it's sad. A baby elephant cries out when it's lost. But as far as scientists can tell, only one animal cries tears because of how it feels.",
      title="THE ONLY ONES", viz="cy_eye", vopt={"stage": 0}),
    S("cold", "shot",
      "You. You cry at funerals and at weddings. At films you've seen ten times. When you're hurt, and when you're so happy you can't speak. Nobody teaches you how. It just happens.",
      viz="cy_moments"),
    S("cold", "shot",
      "Charles Darwin thought those tears were an accident, a side effect with no use at all. So why would evolution give only us a way to leak water from our eyes when we're sad?",
      imgs=["clip:carrain@2"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THREE KINDS OF TEARS ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with the plumbing. You're making tears right now. Your eye is always covered by a thin film of them, thinner than a hair.",
      viz="cy_film", vopt={"stage": 0}),
    S("hour", "shot",
      "That film has three layers. Oil on top, so it doesn't dry out. Water in the middle. And a sticky mucus layer that holds it all onto your eye.",
      viz="cy_film", vopt={"stage": 1}),
    S("hour", "shot",
      "The water comes from a gland tucked above the outer corner of each eye. Every time you blink, about fifteen times a minute, your eyelids spread a fresh coat across.",
      viz="cy_gland", vopt={"stage": 0}),
    S("hour", "shot",
      "Then the tears drain away through two tiny holes at the inner corner of your eyelids, straight into your nose. That's why crying gives you a runny nose.",
      viz="cy_gland", vopt={"stage": 1}),
    S("hour", "shot",
      "Tears aren't just water, either. They carry salt, and an enzyme called lysozyme that breaks bacteria open. Alexander Fleming discovered it in nineteen twenty two, years before he found penicillin.",
      viz="cy_film", vopt={"stage": 2}),
    S("hour", "shot",
      "Those everyday tears are the first kind. The second kind is the flood you get from smoke, dust, wind, or cutting an onion.",
      viz="cy_kinds", vopt={"upto": 2}),
    S("hour", "shot",
      "An onion releases a gas that stings your eyes, and your eyes wash it out. Lots of animals do the same. Those are reflex tears.",
      viz="cy_onion"),
    S("hour", "shot",
      "The third kind is the strange one. Tears with no dust and no onion, just a feeling. Those are emotional tears. And they seem to be ours alone.",
      viz="cy_kinds", vopt={"upto": 3}),

    # ==================== 2. DARWIN'S PUZZLE ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Other animals have the same glands, and the same everyday and reflex tears. What no one has ever shown is an animal crying tears from sadness or joy.",
      viz="cy_animals"),
    S("week", "shot",
      "What about crocodile tears? Crocodiles really do shed tears while they eat. In two thousand seven, a scientist filmed alligators and caimans feeding, and most of them teared up. But it's plumbing, not guilt. Huffing and hissing while they eat likely pushes air past their tear glands.",
      viz="cy_animals", vopt={"stage": 1}),
    S("week", "shot",
      "Even we don't start with them. Newborn babies scream loudly, but for their first weeks, most cry without a single tear. Their first real tears usually show up somewhere between one and three months. Emotional tears come later still.",
      viz="cy_baby", vopt={"stage": 0}),
    S("week", "shot",
      "In eighteen seventy two, Darwin wrote a whole book on how humans and animals show emotions. He decided weeping was just a by-product of squeezing the eyes, with no real purpose.",
      viz="cy_darwin"),
    S("week", "shot",
      "But a crying baby makes noise for a reason. Noise travels. It reaches a parent in the next room. So what are silent tears for? Who are they talking to?",
      viz="cy_baby", vopt={"stage": 1}),
    S("week", "shot",
      "Over the last twenty years, scientists started testing that question. And the answers suggest Darwin missed something big. If you like finding out why your body does what it does, follow Beyond Obvious. There's a new film every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="cy_darwin", vopt={"q": True}),

    # ==================== 3. A SIGNAL UP CLOSE ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "In two thousand nine, researchers showed people photos of sad, tearful faces. Then they showed the same photos with the tears digitally removed.",
      viz="cy_faces", vopt={"stage": 0}),
    S("year", "shot",
      "With tears, the faces looked clearly sad. Without them, people weren't sure. Some faces looked worried, or puzzled, or even calm. The tears were doing the talking.",
      viz="cy_faces", vopt={"stage": 1}),
    S("year", "shot",
      "And notice who can see a tear. Not someone across a field. Only someone close to you, close enough to help.",
      viz="cy_range"),
    S("year", "shot",
      "Tears also blur your own vision. One idea is that this is part of the message: I'm not a threat. I can't even see properly. I need you.",
      viz="cy_blur"),
    S("year", "shot",
      "Tears are also hard to fake. Most of us can't make them on demand, which helps make them believable. And studies back the idea up. People shown tearful faces feel more connected to them, and say they're more willing to help.",
      viz="cy_help"),
    S("year", "shot",
      "So a scream calls for help from far away. Tears ask for help from the people right next to you. Quietly, and without waking up every predator in the valley. For an animal that lived in small groups, that's a very useful message to be able to send.",
      viz="cy_range", vopt={"both": True}),

    # ==================== 4. A MESSAGE IN THE AIR ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "And tears may carry a message you can't even see. In twenty twenty three, scientists in Israel collected women's emotional tears, from people watching sad films.",
      viz="cy_sniff", vopt={"stage": 0}),
    S("k1000", "shot",
      "Then men sniffed either the tears or salt water. Neither smelled of anything, and nobody knew which they had.",
      viz="cy_sniff", vopt={"stage": 1}),
    S("k1000", "shot",
      "Next, the men played a computer game built to make them angry, with chances to get revenge on an annoying opponent.",
      viz="cy_game", vopt={"stage": 0}),
    S("k1000", "shot",
      "After sniffing tears, their revenge dropped by about forty four percent. Brain scans showed that areas linked with aggression calmed down too.",
      viz="cy_game", vopt={"stage": 1}),
    S("k1000", "shot",
      "Some rodents are known to use chemicals from their tears to calm attackers. This was one study, and it needs repeating. But it hints that tears say: please don't hurt me, in more than one language.",
      viz="cy_game", vopt={"stage": 2}),
    S("k1000", "shot",
      "It wasn't the first hint. Back in twenty eleven, a study in the journal Science found that sniffing women's tears lowered men's testosterone a little. Something in tears changes the person who breathes them in.",
      viz="cy_sniff", vopt={"stage": 2}),

    # ==================== 5. WHY IT HELPS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So does a good cry really make you feel better? In one experiment, people watched sad films. Those who cried felt worse right afterwards.",
      viz="cy_mood", vopt={"stage": 0}),
    S("million", "shot",
      "But about an hour and a half later, the criers felt better than they had before the film began. The dip came first, then the lift.",
      viz="cy_mood", vopt={"stage": 1}),
    S("million", "shot",
      "And a study of about three thousand real crying episodes found people were most likely to feel better when someone was there to comfort them.",
      viz="cy_comfort"),
    S("million", "shot",
      "The opposite mattered too. People who felt ashamed or judged while they cried were much less likely to feel better. A cry seems to work best when it's met with kindness.",
      viz="cy_comfort", vopt={"stage": 1}),
    S("million", "shot",
      "How often we cry changes from place to place. In a survey of thirty seven countries, women said they cried more often than men in every single one.",
      viz="cy_world", vopt={"stage": 0}),
    S("million", "shot",
      "And people in wealthier countries, where showing feelings is more accepted, said they cried more. Tears follow the rules of the people around us.",
      viz="cy_world", vopt={"stage": 1}),
    S("million", "shot",
      "Even happy tears fit. When something is too much to hold, at a wedding or a reunion, the body borrows the signal for: I'm overwhelmed. Stay close.",
      viz="cy_moments", vopt={"happy": True}),
    S("million", "shot",
      "Psychologists have a name for that: a dimorphous expression, a reaction that looks like the opposite feeling. It's the same reason people squeeze a cute baby's cheeks and say I could eat you up.",
      viz="cy_moments", vopt={"happy": True, "label": True}),

    # ==================== 6. BUILT TO BE SEEN ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So here's the whole story. Your eyes make three kinds of tears. Two of them, every animal with tear glands shares.",
      viz="cy_recap", vopt={"upto": 1}),
    S("payoff", "shot",
      "The third, emotional tears, seem to be human. They make sadness easy to read, they work only up close, and they ask the people near you to help.",
      viz="cy_recap", vopt={"upto": 3}),
    S("payoff", "shot",
      "They may even carry a chemical that calms anger. And they help us feel better, mostly by bringing someone closer. Darwin saw an accident. The evidence points to a tool.",
      viz="cy_recap", vopt={"upto": 4}),
    S("payoff", "shot",
      "We're a species that survives by looking after each other. It makes sense that we'd evolve a way of asking for help that only works when someone is right beside us.",
      imgs=["clip:earthnight@20"]),
    S("payoff", "shot",
      "So the next time someone near you starts to cry, you'll know what's really happening. Their body isn't malfunctioning. It's asking you, the person closest to them, to stay.",
      viz="cy_range", vopt={"both": True}),
    S("payoff", "statement",
      "Darwin thought tears were useless. It turns out they're one of the most human things we do. A silent message that says: I need you. Come closer.",
      title="A MESSAGE THAT SAYS: COME CLOSER", viz="cy_eye", vopt={"stage": 1}),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Lots of animals make tears. But as far as scientists can tell, only humans cry because of how they feel. Why?

Inside: the three kinds of tears and the three-layer film on your eye, the germ-fighting enzyme Fleming found in tears, where tears drain (and why crying gives you a runny nose), why onions make you cry, whether crocodile tears are real, why newborn babies cry without tears, Darwin's idea that weeping is useless, the experiment that removed tears from photos, why tears only work up close, the 2023 study where sniffing tears lowered aggression, whether a good cry really helps, how crying changes across 37 countries, and happy tears.

Sources: Vingerhoets, Why Only Humans Weep (Oxford, 2013); Fleming, Proc. Royal Society B (1922); Shaner & Vliet, BioScience (2007); Darwin, The Expression of the Emotions in Man and Animals (1872); Provine, Krosnowski & Brocato, Evolutionary Psychology (2009); Hasson, Evolutionary Psychology (2009); Vingerhoets et al., Evolutionary Psychology (2016); Agron et al., PLOS Biology (2023); Gelstein et al., Science (2011); Gračanin et al., Motivation and Emotion (2015); Bylsma, Vingerhoets & Rottenberg, Journal of Social and Clinical Psychology (2008); van Hemert, van de Vijver & Vingerhoets, Cognition and Emotion (2011); Aragón et al., Psychological Science (2015). Figures are rounded. Footage: Wikimedia Commons."""

TAGS = "#science #psychology #emotions #crying #beyondobvious"

THUMB = {
    "viz": ("cy_eye", {"stage": 0, "shift": 560}),
    "lines": [("ONLY HUMANS", "F4F7FB"), ("CRY. WHY?", "FFC23D")],
    "sub": "Darwin thought tears were useless.",
    "size": 118,
}
