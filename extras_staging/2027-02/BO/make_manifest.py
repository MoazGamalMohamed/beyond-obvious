import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TAIL = "\n\nAnimated science explainer. Narration is AI-generated."
R = [
 ("2027-02-02", "BO-E22", "BO-M25_raindrop-shape.mp4", "A falling raindrop is shaped like a hamburger bun, not a tear",
  "What Shape Is a Raindrop Really? 💧 #shorts",
  "Everyone draws raindrops as teardrops, but no falling drop looks like that. Small drops are round. Bigger ones get pushed flat underneath by the air they fall through, so they look like the top of a hamburger bun. Drops bigger than about 4.5 mm break apart. 💧🍔",
  "USGS Water Science School, 'The Shape of a Raindrop'; Villermaux & Bossa, Nature Physics 5, 697 (2009).", "#science #weather",
  "Be honest: how did YOU draw raindrops as a kid? 💧👇"),
 ("2027-02-06", "BO-E23", "BO-M26_butterfly-feet.mp4", "Butterflies taste with their feet",
  "How Do Butterflies Taste Their Food? 🦋 #shorts",
  "Butterflies have taste sensors on their legs. When a female lands on a leaf she drums it with her front feet to taste whether it's the right plant to lay her eggs on. 🦋🌿",
  "Ozaki K. et al., Nature Communications 2, 542 (2011): a gustatory receptor on swallowtail forelegs used to recognise host plants; Smithsonian Institution, 'Butterflies'.", "#science #animals",
  "If you tasted with your feet, what's the first thing you'd step on? 🦶👇"),
 ("2027-02-09", "BO-E24", "BO-M27_giraffe-neck.mp4", "A giraffe's neck has 7 bones, the same as yours",
  "How Many Bones Are in a Giraffe's Neck? 🦒 #shorts",
  "A giraffe's neck has seven bones, exactly as many as yours. Almost every mammal has seven. The giraffe's are just much longer: each one can be up to about 25 cm. 🦒",
  "Smithsonian's National Zoo, 'Giraffe'; Badlangana, Adams & Manger, Journal of Anatomy 214 (2009): the giraffe cervical vertebral column.", "#science #animals",
  "Guess: which mammal has the most neck bones? (Hint: it's slow) 🦥👇"),
 ("2027-02-13", "BO-E25", "BO-M20_ice-floats.mp4", "Water grows about 9% when it freezes",
  "Why Does Ice Float? 🧊 #shorts",
  "When water freezes, its molecules lock into an open hexagon pattern that takes up about 9% more space. Same weight, more space, so ice is lighter than the water around it and floats, with about 90% of it under the surface. That's also why frozen pipes burst. 🧊",
  "CRC Handbook of Chemistry and Physics: ice 0.917 g/cm³ vs liquid water ~1.000 g/cm³ at 0 °C.", "#science #physics",
  "What would happen to lakes in winter if ice sank? 🐟👇"),
 ("2027-02-16", "BO-E26", "BO-M21_cats-sugar.mp4", "Cats can't taste sweet at all",
  "Can Cats Taste Sugar? 🐱 #shorts",
  "Sweet taste needs two receptor proteins working together. In cats, the gene for one of them is broken, so cats have no working sweet receptor and show no interest in sugar. Your cat wants the cake's cream, not its sweetness. 🐱🍰",
  "Li X. et al., PLoS Genetics 1(1): e3 (2005): pseudogenization of the cat Tas1r2 sweet-receptor gene.", "#science #animals",
  "What's the weirdest food YOUR cat goes crazy for? 🐱👇"),
 ("2027-02-20", "BO-E27", "BO-M22_bamboo-growth.mp4", "Some bamboo grows up to 91 cm in a day",
  "The Fastest Growing Plant on Earth? 🎋 #shorts",
  "Certain species of bamboo can grow up to 91 cm in a single day: almost 4 cm every hour. Stand next to it in the morning and it can be taller than you by evening. 🎋",
  "Guinness World Records, 'Fastest growing plant': certain bamboo species, up to 91 cm per day.", "#science #nature",
  "How tall would it be by the end of a week? Do the math 👇🎋"),
 ("2027-02-23", "BO-E28", "BO-M23_dolphin-sleep.mp4", "Dolphins sleep with one half of the brain at a time",
  "How Do Dolphins Sleep Without Drowning? 🐬 #shorts",
  "Dolphins have to choose every breath, so they can't fully switch off. Instead one half of the brain sleeps while the other half stays awake to surface for air and watch for danger, often with one eye open. Then they swap. 🐬",
  "Mukhametov et al., Brain Research 134, 581 (1977); Rattenborg, Amlaner & Lima, Neurosci. Biobehav. Rev. 24, 817 (2000).", "#science #animals",
  "Would you want half-brain sleep? What would you do with the awake half? 🐬👇"),
 ("2027-02-27", "BO-E29", "BO-M28_polar-bear-skin.mp4", "A polar bear's skin is black and its hairs are clear",
  "What Colour Is a Polar Bear's Skin? 🐻‍❄️ #shorts",
  "Under all that fur, a polar bear's skin is black, which soaks up sunlight. And the fur isn't really white: each hair is clear and hollow, and only looks white because it scatters light, the same way snow does. 🐻‍❄️",
  "Polar Bears International, 'Are polar bears white?'; Stirling I., Polar Bears: The Natural History of a Threatened Species (2011).", "#science #animals",
  "What other 'white' thing do you think is secretly see-through? ❄️👇"),
]
ents = []
for date, code, f, topic, yt, body, src, tags, fc in R:
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    qa = json.load(open("/home/user/feb/bo/" + f.replace(".mp4", ".audioqa.json")))
    ents.append(dict(brand="BO", code=code, file=f, lane="ultra_short", topic=topic, duration_s=round(d, 2), youtube_title=yt,
                     caption=f"{body}\n\nSource: {src}\n\n{tags}{TAIL}", source=src, first_comment=fc,
                     publishAt=f"{date}T17:00:00Z", platforms=["yt", "ig", "fb", "tiktok", "threads"],
                     audio_qa=dict(passed=qa["pass"], lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"],
                                   bed_gaps_db=qa.get("bed_gaps_db"), worst_noise_burst_db=qa.get("worst_noise_burst_db"))))
man = dict(batch="BO-february-extras", brand="BO", created="2026-12-12",
           notes=("Eight Beyond Obvious ultra-shorts for February 2027, 17:00Z Tuesdays and Saturdays (Feb 2 - Feb 27), no Fridays "
                  "(BO film teaser). No topic repeats a BO episode, a December/January micro or a What If Lab / Idiom Zoo caption (keyword grep of "
                  "every schedule and manifest on main, Dec 12). New for February (moaz, Dec 8): 1.5 s follow nudge 'New weird fact every day' after the payoff, "
                  "first_comment = a question (never a link), and the clean-audio mix (tonal SFX, music -15/-24 dB under the voice) "
                  "checked by audio_qa_micro.py on each final file (all pass, -14 LUFS). Narration checked with Whisper small.en."),
           count=len(ents), entries=ents)
json.dump(man, open("manifest_february.json", "w"), indent=1, ensure_ascii=False)
print(len(ents), [(e["code"], e["file"], e["duration_s"], e["audio_qa"]["passed"]) for e in ents])
