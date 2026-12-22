"""60 s vertical (1080x1920) teaser from the film's cold open: blurred fill, film window, hook title on top,
chunked burned-in captions, end card pointing to YouTube.

    python make_teaser.py <film.mp4> <film.en.srt> <out.mp4> <fonts_dir>
Env (defaults = the WL week-1 teaser): TEASER_T1 / TEASER_T2 (title lines, T2 in the accent colour),
TEASER_SUB (end-card line), TEASER_LAYOUT = crop (centre crop, big) | full (whole 16:9 frame, nothing cut),
TEASER_ACCENT = ASS BGR colour."""
import os, re, subprocess, sys
SRC = sys.argv[1]; SRT = sys.argv[2]; OUT = sys.argv[3]; FONTS = sys.argv[4]
END = 60.0; CARD = 56.0
def ts(s):
    h, m, r = s.split(":"); sec, ms = r.split(","); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def ass_t(t):
    cs = int(round(t*100)); return "%d:%02d:%02d.%02d" % (cs//360000, cs//6000 % 60, cs//100 % 60, cs % 100)
cues = []
for blk in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    L = blk.splitlines(); a, b = [ts(x.strip()) for x in L[1].split("-->")]
    if a >= CARD: break
    cues.append((a, b, " ".join(L[2:])))
ev = []
for a, b, text in cues:
    words = text.split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= 5 or re.search(r"[.,!?]$", w) and len(cur) >= 2:
            chunks.append(" ".join(cur)); cur = []
    if cur:
        if chunks and len(cur) == 1: chunks[-1] += " " + cur[0]
        else: chunks.append(" ".join(cur))
    tot = sum(len(c) for c in chunks); t = a
    for c in chunks:
        d = (b - a) * len(c) / tot
        ev.append("Dialogue: 0,%s,%s,Cap,,0,0,0,,%s" % (ass_t(t), ass_t(min(t + d, CARD)), c.upper())); t += d
Y = os.environ.get("TEASER_ACCENT", "&H004AC2FF&")   # film accent (#FFC24A) in ASS BGR
T1 = os.environ.get("TEASER_T1", "WHAT IF EVERY HUMAN"); T2 = os.environ.get("TEASER_T2", "VANISHED TONIGHT?")
# Guard: Feb-Mar 2027 teasers shipped with "4" / "64" as the title because numbers were passed as T1/T2.
for _t in (T1, T2):
    if sum(c.isalpha() for c in _t) < 6:
        sys.exit(f"make_teaser: title line {_t!r} has no real words; pass the hook title as TEASER_T1/TEASER_T2")
SUB = os.environ.get("TEASER_SUB", "What If Lab  ·  15 minutes  ·  link in bio")
FULL = os.environ.get("TEASER_LAYOUT", "crop") == "full"
CAP_V = 1290 if FULL else 1530
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Anton,132,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,0,6,8,50,50,175
Style: Cap,Montserrat,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,1,0,0,0,100,100,0,0,1,5,0,8,70,70,{CAP_V}
Style: Card,Anton,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,0,6,5,60,60,0
Style: Sub,Montserrat,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,0,4,5,60,60,0

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,{ass_t(0)},{ass_t(CARD)},Title,,0,0,0,,{T1}\\N{{\\c{Y}}}{T2}
Dialogue: 1,{ass_t(CARD)},{ass_t(END)},Card,,0,0,0,,{{\\fad(250,0)\\pos(540,1585)}}WATCH THE FULL FILM
Dialogue: 1,{ass_t(CARD)},{ass_t(END)},Card,,0,0,0,,{{\\fad(250,0)\\pos(540,1705)\\c{Y}}}ON YOUTUBE
Dialogue: 1,{ass_t(CARD+0.3)},{ass_t(END)},Sub,,0,0,0,,{{\\fad(300,0)\\pos(540,1815)}}{SUB}
"""
ASS = os.path.splitext(OUT)[0] + ".ass"   # one per teaser: parallel runs must not share it
open(ASS, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
vf = ("[0:v]split[a][b];"
      "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.30:saturation=0.8[bg];"
      + ("[b]scale=1080:608[fg];[bg][fg]overlay=0:600," if FULL else
         "[b]scale=1778:1000,crop=1080:948:349:0[fg];[bg][fg]overlay=0:486,") +
      f"ass={ASS}:fontsdir={FONTS},fade=t=in:st=0:d=0.3,fade=t=out:st={END-0.6}:d=0.6,format=yuv420p[v]")
# Light denoise + -14 LUFS with a -4 dBTP ceiling and a sample limiter at -4.4 dBFS: identical L/R channels
# peaking near -1.5 dBFS clipped once summed to mono (audio_qa.py) and in AAC decode.
af = (f"afade=t=out:st={END-1.5}:d=1.5,afftdn=nr=12:nf=-50,loudnorm=I=-14:TP=-4:LRA=11,"
      "alimiter=limit=0.6:level=disabled:attack=1:release=50,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", str(END), "-i", SRC, "-filter_complex", vf, "-map", "[v]",
                "-map", "0:a", "-af", af, "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT)
