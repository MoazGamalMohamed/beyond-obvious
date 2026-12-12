import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TAIL = "\n\nAnimated science explainer. Narration is AI-generated."
R = [
 ("2027-02-02", "BO-E22", "BO-M17_cloud-weight.mp4", "A fluffy cloud weighs about 500 tonnes",
  "How Heavy Is a Cloud? ☁️ #shorts",
  "A fair-weather cloud about 1 km across holds roughly half a gram of water in every cubic metre. Add it up and that fluffy cloud weighs about 500 tonnes: as much as 100 elephants, floating over your head. ☁️🐘",
  "USGS Water Science School, 'How much does a cloud weigh?'; UCAR/NCAR (Peggy LeMone): a typical cumulus ~500 t, about 100 elephants.", "#science #weather",
  "Guess first: how many elephants would YOUR cloud weigh? ☁️🐘"),
 ("2027-02-06", "BO-E23", "BO-M18_moon-leaving.mp4", "The Moon drifts ~3.8 cm farther away every year",
  "Is the Moon Leaving Us? 🌕 #shorts",
  "Laser beams bounced off mirrors the Apollo astronauts left on the Moon show it drifting away from Earth by about 3.8 cm a year, roughly as fast as your fingernails grow. Earth's tides slowly push it outward. 🌕",
  "NASA lunar laser ranging (Apollo 11/14/15 retroreflectors): recession ~3.8 cm per year.", "#space #science",
  "If the Moon keeps drifting, what changes first here on Earth? 🌊👇"),
 ("2027-02-09", "BO-E24", "BO-M19_blood-vessels.mp4", "Your blood vessels are about 100,000 km long",
  "How Long Are Your Blood Vessels? ❤️ #shorts",
  "Laid end to end, an adult's arteries, veins and tiny capillaries add up to roughly 100,000 km: about two and a half times around the Earth. Most of that length is capillaries thinner than a hair. ❤️🌍",
  "The Franklin Institute, 'The Heart: Blood Vessels' (~60,000 miles in an adult); Earth's equator 40,075 km.", "#science #body",
  "Which surprised you more: the length or how thin they are? ❤️👇"),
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
 ("2027-02-27", "BO-E29", "BO-M24_pacific-moons.mp4", "The Pacific is wider than five Moons",
  "How Wide Is the Pacific Ocean? 🌊 #shorts",
  "At its widest, from Indonesia to Colombia, the Pacific stretches about 19,800 km. The Moon is 3,474 km across, so more than five Moons fit side by side. The Pacific covers about a third of Earth's whole surface. 🌊🌕",
  "Encyclopaedia Britannica / NOAA, 'Pacific Ocean' (greatest width ~19,800 km, area ~165 million km²); NASA Moon fact sheet (diameter 3,474.8 km).", "#geography #space",
  "Guess: how many Earths would fit across the Pacific? 🌍👇"),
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
                  "(BO film teaser). No topic repeats a BO episode, December/January micro or another brand's caption (grep of all "
                  "schedules on main). New for February (moaz, Dec 8): 1.5 s follow nudge 'New weird fact every day' after the payoff, "
                  "first_comment = a question (never a link), and the clean-audio mix (tonal SFX, music -15/-24 dB under the voice) "
                  "checked by audio_qa_micro.py on each final file (all pass, -14 LUFS). Narration checked with Whisper small.en."),
           count=len(ents), entries=ents)
json.dump(man, open("manifest_february.json", "w"), indent=1, ensure_ascii=False)
print(len(ents), [(e["code"], e["file"], e["duration_s"], e["audio_qa"]["passed"]) for e in ents])
