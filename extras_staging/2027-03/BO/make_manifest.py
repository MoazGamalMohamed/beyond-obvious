"""Beyond Obvious March 2027 ultra-shorts manifest (17:00Z Tue + Sat). Run in this folder after the renders
(each BO-M*.mp4 next to its .audioqa.json): python3 make_manifest.py -> manifest_march.json"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TAIL = "\n\nAnimated science explainer. Narration is AI-generated."
R = [
 ("2027-03-02", "BO-E30", "BO-M29_owl-eyes.mp4", "An owl can't move its eyes, so it turns its head up to 270 degrees",
  "Why Can't an Owl Move Its Eyes? 🦉 #shorts",
  "An owl's eyes aren't balls like ours. They're long tubes held in place by rings of bone, so they can't roll in their sockets. To look around, an owl turns its whole head instead, up to about 270 degrees either way. 🦉",
  "de Kok-Mercado F. et al., Science 339, 514 (2013): how owls rotate their heads up to 270 degrees; Cornell Lab of Ornithology, 'All About Birds'.",
  "#science #animals", "Try it: how far can YOU turn your head without moving your shoulders? 🦉👇"),
 ("2027-03-06", "BO-E31", "BO-M33_lightning-heat.mp4", "A lightning bolt is about five times hotter than the Sun's surface",
  "How Hot Is a Bolt of Lightning? ⚡ #shorts",
  "A lightning bolt heats the air around it to about 27,000 °C (50,000 °F) in a split second. The visible surface of the Sun is about 5,500 °C, so lightning is roughly five times hotter. That sudden heat makes the air burst outward, and that's the thunder you hear. ⚡",
  "NOAA National Weather Service, 'Understanding Lightning' (air heated to about 50,000 °F, five times hotter than the Sun's surface); NASA, 'Sun: Facts' (surface about 5,500 °C).",
  "#science #weather", "What's your trick for telling how far away a storm is? ⚡👇"),
 ("2027-03-09", "BO-E32", "BO-M31_rats-laugh.mp4", "Rats laugh when they're tickled, too high-pitched for us to hear",
  "Do Rats Laugh When You Tickle Them? 🐀 #shorts",
  "Tickled rats make happy chirps, chase the hand that tickles them and come back for more. We just can't hear it: the chirps are around 50 kHz, and human hearing stops at about 20 kHz. Scientists listen in with bat detectors. 🐀😂",
  "Panksepp J. & Burgdorf J., Physiology & Behavior 79, 533 (2003); Ishiyama S. & Brecht M., Science 354, 757 (2016).",
  "#science #animals", "Which animal do you think laughs the most? 🐀👇"),
 ("2027-03-13", "BO-E33", "BO-M36_mars-sunset.mp4", "Sunsets on Mars are blue",
  "What Colour Is a Sunset on Mars? 🌅 #shorts",
  "On Mars the daytime sky is a dusty butterscotch, but around the setting Sun it glows blue. The very fine dust in the Martian air lets blue light through toward you better than red light. NASA's Curiosity rover photographed one in 2015. 🔵🌅",
  "NASA/JPL, 'Sunset in Mars' Gale Crater' (PIA19400, 2015).",
  "#science #space", "Would you rather watch a sunset on Mars or on Earth? 🌅👇"),
 ("2027-03-16", "BO-E34", "BO-M30_bird-chili.mp4", "Birds can eat the hottest chilies because they can't feel the burn",
  "Why Can Birds Eat the Hottest Chilies? 🌶️ #shorts",
  "The burn in a chili comes from capsaicin, which switches on a heat-and-pain sensor in mammals. The bird version of that sensor ignores it, so birds feel nothing. That suits the plant: birds swallow the seeds whole and drop them far away, while mammals that would chew them up get the burn. 🌶️🐦",
  "Tewksbury J. J. & Nabhan G. P., Nature 412, 403 (2001); Jordt S.-E. & Julius D., Cell 108, 421 (2002).",
  "#science #animals", "What's the hottest thing you've ever eaten? 🌶️🔥👇"),
 ("2027-03-20", "BO-E35", "BO-M32_turtle-sand.mp4", "The warmth of the sand decides whether a baby sea turtle is a girl",
  "What Makes a Baby Sea Turtle a Girl? 🐢 #shorts",
  "Sea turtles don't get their sex from chromosomes. It's set by how warm the sand is while the eggs develop: warm nests (above about 29 °C) hatch mostly girls, cooler nests mostly boys. 🐢🏖️",
  "NOAA Fisheries, sea turtles and temperature-dependent sex determination; Jensen M. P. et al., Current Biology 28, 154 (2018).",
  "#science #animals", "Guess: what happens to turtle nests as beaches get warmer? 🐢👇"),
 ("2027-03-23", "BO-E36", "BO-M35_gecko-glass.mp4", "A gecko walks up glass with millions of tiny hairs and no glue",
  "How Can a Gecko Walk Up Glass? 🦎 #shorts",
  "Each gecko foot carries about half a million microscopic hairs that split into billions of even tinier tips. They touch the glass so closely that weak pulls between molecules (van der Waals forces) hold the gecko on, even upside down. No glue, no suction cups. 🦎",
  "Autumn K. et al., Nature 405, 681 (2000); Autumn K. et al., PNAS 99, 12252 (2002).",
  "#science #animals", "If you had gecko feet, where's the first place you'd climb? 🦎👇"),
 ("2027-03-27", "BO-E37", "BO-M34_sloth-week.mp4", "A sloth climbs down from its tree about once a week, just to poop",
  "Why Does a Sloth Ever Leave Its Tree? 🦥 #shorts",
  "Sloths digest so slowly that they only need to go about once a week. When they do, they climb all the way down to the ground and poop at the base of their tree, the most dangerous trip of their week. 🦥💩",
  "Smithsonian's National Zoo, 'Two-toed sloth'; Pauli J. N. et al., Proceedings of the Royal Society B 281, 20133006 (2014).",
  "#science #animals", "Why do you think a sloth risks the climb instead of going from the branch? 🦥👇"),
 ("2027-03-30", "BO-E38", "BO-M37_crow-faces.mp4", "Crows remember a face for years and teach other crows to scold it",
  "Can a Crow Remember Your Face? 🐦 #shorts",
  "Scientists in Seattle wore one mask while catching a few wild crows. For years afterwards, crows scolded anyone wearing that mask, and more and more crows joined in, even ones that were never caught. They learned the face from other crows. 🐦",
  "Marzluff J. M. et al., Animal Behaviour 79, 699 (2010); Cornell N. et al., Proceedings of the Royal Society B 279, 499 (2012).",
  "#science #animals", "Have you ever been scolded by a bird? What happened? 🐦👇"),
]
ents = []
for date, code, f, topic, yt, body, src, tags, fc in R:
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    qa = json.load(open(f.replace(".mp4", ".audioqa.json")))
    assert qa["pass"], f
    ents.append(dict(brand="BO", code=code, file=f, lane="ultra_short", topic=topic, duration_s=round(d, 2), youtube_title=yt,
                     caption=f"{body}\n\nSource: {src}\n\n{tags}{TAIL}", source=src, first_comment=fc,
                     publishAt=f"{date}T17:00:00Z", platforms=["yt", "ig", "fb", "tiktok", "threads"], made_for_kids=False,
                     audio_qa=dict(passed=qa["pass"], lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"],
                                   bed_gaps_db=qa.get("bed_gaps_db"), worst_noise_burst_db=qa.get("worst_noise_burst_db"))))
man = dict(batch="BO-march-extras", brand="BO", created="2026-12-14",
           notes=("Nine Beyond Obvious ultra-shorts for March 2027, 17:00Z Tuesdays and Saturdays (Mar 2 - Mar 30), no Fridays "
                  "(BO film teaser). No topic repeats a BO episode, an earlier micro or a What If Lab / Idiom Zoo caption (meaning-based grep "
                  "of every schedule on main plus the staged February manifests, Dec 14). Same growth rules as February: 1.5 s follow nudge "
                  "'New weird fact every day' right after the payoff, first_comment = a question (never a link), clean-audio mix checked by "
                  "audio_qa_micro.py on each final file (all pass, -14 LUFS)."),
           count=len(ents), entries=ents)
json.dump(man, open("manifest_march.json", "w"), indent=1, ensure_ascii=False)
print(len(ents), [(e["code"], e["file"], e["duration_s"], e["audio_qa"]["passed"]) for e in ents])
