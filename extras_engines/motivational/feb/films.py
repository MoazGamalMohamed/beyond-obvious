"""February + March 2027 IZ motivational film specs (shots per sung line). make_film(ep, words, take) writes film.json."""
import json, os

def S(src, at, move="push", **kw):
    d = {("vid" if src.startswith("vid:") else "img"): src.replace("vid:", ""), "at": at, "move": move}
    d.update(kw); return d

EARTH20 = dict(fit=True, fit_y=0.56, zoom=[1.0, 1.06], fit_scale=1.75, rev=False, feather=60)

FILMS = {
 "IZ909": dict(title="Your Own Pace", bpm=104, next="Be Kind to You", shots=[
    S("iss036e005384", 0, focus=[0.45, 0.5]),
    S("PIA25970", "line:1", focus=[0.62, 0.35]),
    S("PIA24542", "line:1+0.55", "pull", focus=[0.55, 0.45]),
    S("iss035e017286", "line:2", "pull", focus=[0.5, 0.5]),
    S("vid:kscsunrise", "line:3", vs=441, speed=1, focus=[0.62, 0.5]),
    S("PIA18590", "line:4", "rise", focus=[0.5, 0.5]),
    S("PIA26344", "line:5", focus=[0.6, 0.5]),
    S("PIA24622", "line:6", "pan_r", focus=[0.5, 0.5]),
    S("PIA25739", "line:7", "pan_r", focus=[0.5, 0.5]),
    S("vid:artemis1launch", "line:8", vs=300, speed=1, focus=[0.5, 0.5]),
    S("PIA26574", "line:9", focus=[0.6, 0.5]),
    S("vid:earthviews20", "line:10", vs=2480, speed=25, **EARTH20),
    S("iss028e007274", "line:11", "pull", focus=[0.5, 0.6]),
    # take s6109 sings the chorus three times: four more shots for the third chorus
    S("KSC-20190627-PH_JBS01_0158", "line:12", "push", focus=[0.62, 0.42]),
    S("KSC-04012026-ArtemisII_Launch-1", "line:13", "push", focus=[0.48, 0.55]),
    S("art002e009166", "line:14", "pull", focus=[0.6, 0.55]),
    S("PIA19400", "line:15", "rise", focus=[0.55, 0.5]),
 ]),
 "IZ910": dict(title="Be Kind to You", bpm=84, next="Rest, Then Rise", shots=[
    S("PIA19857", 0, focus=[0.5, 0.55]),
    S("s120e008849", "line:1", focus=[0.5, 0.45]),
    S("iss058e003901", "line:2", "rise", focus=[0.45, 0.5]),
    S("iss072e189112", "line:3", focus=[0.5, 0.45]),
    S("PIA13112", "line:4", focus=[0.35, 0.5]),
    S("iss074e0325621", "line:5", focus=[0.55, 0.45]),
    S("iss072e159172", "line:6", "pan_l", focus=[0.5, 0.5]),
    S("GSFC_20171208_Archive_e001386", "line:7", "pull", focus=[0.5, 0.5]),
    S("iss023e058455", "line:8", focus=[0.5, 0.45]),
    S("iss039e009160", "line:9", "pull", focus=[0.4, 0.5]),
    S("iss040e080833", "line:10", focus=[0.6, 0.3]),
    S("PIA19857", "line:11", "pull", focus=[0.5, 0.55]),
 ]),
 "IZ911": dict(title="Rest, Then Rise", bpm=88, next="Lift Someone Up", shots=[
    S("iss035e017673", 0, focus=[0.5, 0.5]),
    S("iss064e053494", "line:1", "rise", focus=[0.5, 0.45]),
    S("iss063e002730", "line:2", "pan_r", focus=[0.5, 0.5]),
    S("iss046e017198", "line:3", focus=[0.6, 0.35]),          # ISS zinnia: nearly died, then bloomed ("every tree has winters")
    S("iss023e057948", "line:4", focus=[0.5, 0.5]),
    S("iss054e022260", "line:5", "pull", focus=[0.45, 0.6]),
    S("vid:artemis2sunset", "line:6", vs=2, speed=1, focus=[0.55, 0.6]),
    S("vid:kscsunrise", "line:7", vs=703, speed=1, focus=[0.62, 0.5]),
    S("iss073e0819960", "line:8", focus=[0.55, 0.4]),
    S("iss028e007274", "line:9", "pull", focus=[0.5, 0.55]),
    S("STS052-23-022", "line:10", focus=[0.5, 0.45]),
    S("vid:artemis2sunset", "line:11", vs=12, speed=2, rev=True, focus=[0.55, 0.6]),
 ]),
 "IZ912": dict(title="Lift Someone Up", bpm=100, next=None, shots=[
    S("iss072e487421", 0, focus=[0.5, 0.5]),
    S("s127e007240", "line:1", focus=[0.5, 0.5]),
    S("iss072e595426", "line:2", focus=[0.5, 0.45]),
    S("iss023e044690", "line:3", focus=[0.5, 0.45]),
    S("KSC-20250115-PH-FMX01_0004", "line:4", "rise", focus=[0.5, 0.5]),
    S("iss072e595424", "line:5", focus=[0.4, 0.5]),
    S("iss069e082538", "line:6", focus=[0.5, 0.45]),
    S("KSC-20260410-PH-JMB01_0004", "line:7", focus=[0.55, 0.5]),   # recovery crew helping the astronauts out (no logos)
    S("vid:crew2drone", "line:8", vs=78, speed=1, focus=[0.5, 0.5]),
    S("KSC-2011-6923", "line:9", "rise", focus=[0.5, 0.4]),
    S("vid:artemis1launch", "line:10", vs=324, speed=1, focus=[0.5, 0.5]),
    S("vid:kscsunrise", "line:11", vs=441, speed=1, focus=[0.62, 0.5]),
    S("KSC-20260410-PH-JNV01_0002", 51.0, "pull", focus=[0.5, 0.4]),        # outro: parachutes, coming home
 ]),

 # ---- March 2027 (Sundays Mar 7/14/21/28). Fresh NASA PD shots, none used in Dec-Feb films; no logos or name text.
 "IZ913": dict(title="One More Try", bpm=108, next="Not Alone", shots=[
    S("iss071e581260_alt", 0, "pull", focus=[0.57, 0.32]),            # intro: the Sun over the horizon, quiet before the fall
    S("JSC2001-00006", "line:0", focus=[0.62, 0.6]),                  # bailout drill: the fall into the water
    S("iss015e11769", "line:1", focus=[0.4, 0.45]),                   # a closed hatch, from the inside (ID strip cropped off)
    S("SSC-20101110-S02327", "line:2", "pan_r", focus=[0.6, 0.45]),   # engine test firing: practice, again and again
    S("NHQ201907120007", "line:3", "rise", focus=[0.68, 0.4]),        # silhouette climbing into the jet
    S("KSC-20240525-PH-RKL01_0006", "line:4", "pull", focus=[0.5, 0.55]),
    S("iss074e0604606", "line:5", "rise", focus=[0.4, 0.5]),           # crew looking up through the cupola
    S("NHQ201812200007", "line:6", focus=[0.5, 0.55]),                 # parachute down in the snow
    S("iss038e020224", "line:7", "pull", focus=[0.55, 0.5]),           # spacewalk over Earth
    S("NHQ20261001_admin_0011", "line:8", "rise", focus=[0.48, 0.4]),  # booster coming back to land
    S("iss038e020281", "line:9", focus=[0.45, 0.45]),
    S("s93-50705", "line:10", "pull", focus=[0.5, 0.5]),               # back up out of the water
    S("vid:artemis1launch", "line:11", vs=320.5, speed=1, focus=[0.5, 0.5]),   # ignition and liftoff
 ]),
 "IZ914": dict(title="Not Alone", bpm=84, next="Begin Again", shots=[
    # take s12914 sings from 0.4 s, so the first lyric shot opens the film (title_mode "end", designed cover)
    S("iss072e518461", 0, "pull", focus=[0.5, 0.45]),                  # an empty suit, alone in the airlock
    S("iss070e091704", "line:1", "pan_r", focus=[0.5, 0.5]),           # heavy snow-covered ranges
    S("iss074e0002581", "line:2", focus=[0.5, 0.55]),                  # the Himalayas resting on the land below
    S("iss074e0381633", "line:3", focus=[0.3, 0.45]),
    S("iss073e0420899", "line:4", "pull", focus=[0.5, 0.5]),           # eleven crew members together
    S("iss040e091208", "line:5", focus=[0.55, 0.5]),                   # city lights at night
    S("s120e008853", "line:6", "push", focus=[0.45, 0.45]),            # two crews' commanders holding hands through the hatch
    S("iss055e074781", "line:7", focus=[0.4, 0.45]),                   # a visiting ship arriving
    S("KSC-2011-2128", "line:8", focus=[0.32, 0.55]),                  # a hug on the runway
    S("KSC-20230727-PH-FMX01_0004", "line:9", "pull", focus=[0.6, 0.55]),  # the recovery team holding on
    S("iss073e0575226", "line:10", "rise", focus=[0.63, 0.5]),         # the station's robot hand (framed right of the arm's wordmark)
    S("iss056e097867", "line:11", "pull", focus=[0.45, 0.5]),          # sunrise on the station's wings
 ]),
 "IZ915": dict(title="Begin Again", bpm=100, next="Little Wins", shots=[
    S("iss038e000649", 0, "rise", focus=[0.55, 0.42]),                 # intro: the Moon over the dark limb, before dawn
    S("iss010e15457", "line:0", focus=[0.5, 0.5]),                     # winter: colourless snow
    S("iss072e617674", "line:1", "pull", focus=[0.55, 0.5]),           # storm clouds
    S("iss032e009123", "line:2", "pan_r", focus=[0.4, 0.5]),           # green fields at the desert's edge (Nile valley)
    S("as10-34-5013", "line:3", "pull", focus=[0.5, 0.5]),             # the whole Earth
    S("iss073e1068530", "line:4", focus=[0.35, 0.45]),                 # orbital sunrise
    S("iss053e023965", "line:5", "pan_l", focus=[0.55, 0.5]),          # aurora
    S("iss040e069192", "line:6", focus=[0.3, 0.6]),
    S("KSC-20181127-PH_JBS01_0005", "line:7", "rise", focus=[0.5, 0.45]),  # zinnias grown from seeds flown in space
    S("KSC-07pd1307", "line:8", "pull", focus=[0.6, 0.5]),             # launch pad at dawn
    S("iss052e004913", "line:9", focus=[0.4, 0.5]),
    S("iss073e0490038", "line:10", focus=[0.3, 0.4]),
    S("KSC-20181127-PH_JBS01_0013", "line:11", "pull", focus=[0.5, 0.5]),
    S("iss073e0299808", 51.0, "push", focus=[0.5, 0.42]),               # outro: an orbital sunrise through the window
 ]),
 "IZ916": dict(title="Little Wins", bpm=112, next=None, shots=[
    S("as17-140-21355", 0, focus=[0.6, 0.5]),                          # intro: a still, grey lunar plain
    S("iss072e001650", "line:0", "pan_r", focus=[0.4, 0.5]),           # "the day felt grey": solid cloud cover
    S("iss044e045825", "line:1", focus=[0.45, 0.45]),                  # sharing the first space-grown lettuce
    S("PIA24648", "line:2", focus=[0.48, 0.45]),                       # a tiny helicopter, alone on Mars
    S("as11-40-5880", "line:3", "pull", focus=[0.5, 0.6]),             # a footprint
    S("iss073e0510684", "line:4", focus=[0.42, 0.45]),                 # thumbs up
    S("iss069e036839", "line:5", focus=[0.7, 0.45]),
    S("iss063e087668", "line:6", "pull", focus=[0.4, 0.45]),
    S("KSC-20170808-PH_CSH01_0080", "line:7", "rise", focus=[0.45, 0.62]),  # a plant grown in orbit
    S("iss016e013184", 35.6, "pull", focus=[0.48, 0.5]),                 # instrumental break: floating, smiling
    S("iss060e006131", 39.4, "rise", focus=[0.45, 0.5]),                 # instrumental break: lettuce growing under red light
    S("6900937", "line:8", "rise", focus=[0.4, 0.55]),                 # one step off the ladder
    S("6975432", "line:9", "rise", focus=[0.5, 0.5]),                  # liftoff
    S("iss073e0917010", "line:10", focus=[0.6, 0.5]),
    S("2010-3378", "line:11", "pull", focus=[0.6, 0.45]),              # applause
 ]),
}


def make_film(ep, line_word_counts, first_word_t, song_label, energy, out):
    f = FILMS[ep]
    film = dict(song=song_label, title=f["title"], bpm=f["bpm"],
                line_word_counts=line_word_counts, chorus_lines=list(range(4, len(line_word_counts))),
                energy=energy, word_y=600, word_size=96, shots=f["shots"])
    if first_word_t < 4.0:
        film["title_mode"] = "end"          # vocal starts right away: title on frame 0 (cover) and closing
    if f["next"]:
        film["next"] = f["next"]
    json.dump(film, open(out, "w"), indent=1)
    return film


# April 2027 (IZ-E68..E71): new NASA public-domain photos only (none used in an earlier song), no logos
FILMS.update({
 "IZ917": dict(title="Breathe", bpm=84, next="Speak Up", shots=[
    S("iss061e123466", 0, "push", focus=[0.5, 0.55]),
    S("iss070e062746", "line:0", "push", focus=[0.5, 0.6]),
    S("iss056e150297", "line:1", "push", focus=[0.38, 0.62]),
    S("iss062e148363", "line:2", "pan_r", focus=[0.5, 0.6]),
    S("iss059e027932", "line:3", "rise", focus=[0.16, 0.5]),
    S("iss039e005387", "line:4", "pull", focus=[0.5, 0.5]),
    S("iss036e018174", "line:5", "push", focus=[0.47, 0.5]),
    S("iss031e035310", "line:6", "pan_r", focus=[0.5, 0.6]),
    S("iss030e119777", "line:7", "push", focus=[0.6, 0.78]),
    S("iss034e024622", "line:8", "pull", focus=[0.5, 0.5]),
    S("iss058e005282", "line:9", "push", focus=[0.5, 0.5]),
    S("iss040e092688", "line:10", "rise", focus=[0.55, 0.4]),
    S("art002e009288", "line:11", "pull", focus=[0.5, 0.42]),
 ]),
})

EPICFIT = dict(fit=True, fit_y=0.50, fit_scale=1.25, zoom=[1.0, 1.06], feather=60)

FILMS.update({
 "IZ918": dict(title="Speak Up", bpm=108, next="Stay Curious", shots=[
    S("iss038e032817", 0, "push", focus=[0.45, 0.42]),
    S("NHQ202103170001", "line:1", "pull", focus=[0.62, 0.45]),
    S("iss040e091231", "line:2", "pan_r", focus=[0.45, 0.5]),
    S("MSFC-201900258", "line:3", "rise", focus=[0.5, 0.62]),
    S("SLS_MAF_20260401_ArtemisIILaunch_07", "line:4", "rise", focus=[0.53, 0.45]),
    S("AFRC2026-0071-09", "line:5", "pan_r", focus=[0.58, 0.5]),
    S("KSC-20180307-PH_CSH01_0009", "line:6", "push", focus=[0.42, 0.45]),
    S("sts064-20-026", "line:7", "push", focus=[0.55, 0.45]),
    S("KSC - SLS_03302026_Artemis II Launch wide_5", "line:8", "rise", focus=[0.5, 0.45]),
    S("AFRC2026-0071-04", "line:9", "pan_r", focus=[0.47, 0.55]),
    S("KSC-20180307-PH_CSH01_0002", "line:10", "push", focus=[0.42, 0.45]),
    S("NHQ201704200029", "line:11", "push", focus=[0.42, 0.5]),
    # chorus 3 (the chosen take sings the chorus three times)
    S("iss074e0545538", "line:12", "push", focus=[0.37, 0.45]),
    S("KSC-81PC-0418", "line:13", "pan_r", focus=[0.45, 0.5]),
    S("Artemis II at the pad sunset 01282026_1", "line:14", "push", focus=[0.45, 0.5]),
    S("KSC - SLS_03302026_Artemis II Launch wide_2", "line:15", "rise", focus=[0.33, 0.5]),
 ]),
 "IZ919": dict(title="Stay Curious", bpm=116, next="Thank You", shots=[
    S("iss034e048455", 0, "rise", focus=[0.5, 0.45]),
    S("iss073e0427643", "line:1", "push", focus=[0.38, 0.4]),
    S("as11-40-5874", "line:2", "push", focus=[0.55, 0.6]),
    S("GSFC_20171208_Archive_e002212", "line:3", "pull", focus=[0.6, 0.45]),
    S("PIA23240", "line:4", "push", focus=[0.5, 0.42]),
    S("GSFC_20171208_Archive_e000676", "line:5", **EPICFIT),
    S("iss072e861697", "line:6", "push", focus=[0.48, 0.5]),
    S("s124e009876", "line:7", "push", focus=[0.48, 0.45]),
    S("PIA23624", "line:8", "pan_r", focus=[0.48, 0.4]),
    S("GSFC_20171208_Archive_e000670", "line:9", **EPICFIT),
    S("iss040e006039", "line:10", "push", focus=[0.5, 0.42]),
    S("KSC-04012026-Artemis II_Launch-3", "line:11", "rise", focus=[0.49, 0.5]),
    # chorus 3 (the chosen take sings the chorus three times)
    S("art002e008487", "line:12", "push", focus=[0.42, 0.5]),
    S("art002e000181", "line:13", "push", focus=[0.6, 0.5]),
    S("sts076-344-013", "line:14", "push", focus=[0.55, 0.5]),
    S("iss061e011882", "line:15", "pull", focus=[0.48, 0.45]),
 ]),
 "IZ920": dict(title="Thank You", bpm=100, next=None, shots=[
    S("iss040e104127", 0, "push", focus=[0.3, 0.5]),
    S("iss038e029073", "line:1", "push", focus=[0.42, 0.5]),
    S("iss075e0085375", "line:2", "push", focus=[0.5, 0.35]),
    S("iss047e000320", "line:3", "pan_r", focus=[0.5, 0.55]),
    S("KSC-2011-3609", "line:4", "push", focus=[0.55, 0.45]),
    S("s65-29645", "line:5", "pull", focus=[0.45, 0.4]),
    S("2010-2850", "line:6", "push", focus=[0.4, 0.5]),
    S("iss067e359828", "line:7", "pull", focus=[0.5, 0.5]),
    S("KSC-2011-3608", "line:8", "push", focus=[0.5, 0.45]),
    S("as15-85-11514", "line:9", "rise", focus=[0.45, 0.5]),
    S("as17-148-22727", "line:10", **dict(EPICFIT, fit_scale=1.35)),
    S("iss061e123468", "line:11", "pull", focus=[0.5, 0.5]),
 ]),
})
