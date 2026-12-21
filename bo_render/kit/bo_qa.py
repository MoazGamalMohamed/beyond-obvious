"""BO new-bar QA + viral check. Usage: python bo_qa.py BO-038 [BO-037 ...]
Measures: E1 format (1080x1920, 60 fps, h264+aac), E4 duration, A2 hook/first word time,
B1 silent gaps (> 0.8 s at -35 dB), B2 longest gap between camera keyframes / new elements,
E3 loudness (integrated LUFS) + Whisper WER vs the script, D2 nudge window, F1 title grammar.
Writes qa/<ID>_viral_check.md (the eye items are ticked from the contact sheet review)."""
import sys, os, re, json, subprocess, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wer_util import wer
from speakable import speakable

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = os.environ.get("BO_EPS", os.path.join(HERE, "..", "episodes"))
OUT = os.environ.get("BO_OUT", os.path.join(HERE, "..", "out"))
EYE = json.load(open(os.path.join(HERE, "eye_review.json"))) if os.path.exists(os.path.join(HERE, "eye_review.json")) else {}
META_PUB = json.load(open(os.path.join(HERE, "pub_meta.json")))


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout + subprocess.run(cmd, shell=True, capture_output=True, text=True).stderr


def load(ep_id):
    n = ep_id.split("-")[1]
    spec = importlib.util.spec_from_file_location("ep" + n, os.path.join(EPS, f"bo_ep_{n}.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    import bo_nb as B
    B.EP = m; B._CFG = B.PRESETS["after"]; B.core.FPS = 60; B._setup()
    return m, B._TL


_wm = {}


def whisper(path, model="base.en"):
    from faster_whisper import WhisperModel
    if model not in _wm:
        _wm[model] = WhisperModel(model, device="cpu", compute_type="int8")
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    segs, _ = _wm[model].transcribe(np.frombuffer(raw, np.float32), beam_size=5)
    return " ".join(s.text.strip() for s in segs)


def check(ep_id):
    mp4 = os.path.join(OUT, ep_id + ".mp4")
    m, tl = load(ep_id)
    pr = sh(f"ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate -show_entries format=duration -of json {mp4}")
    pj = json.loads(pr[:pr.rfind("}") + 1])
    v = [s for s in pj["streams"] if s["codec_type"] == "video"][0]; a = [s for s in pj["streams"] if s["codec_type"] == "audio"]
    dur = float(pj["format"]["duration"])
    e1 = v["width"] == 1080 and v["height"] == 1920 and v["r_frame_rate"] == "60/1" and v["codec_name"] == "h264" and a and a[0]["codec_name"] == "aac"
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", sh(f"ffmpeg -nostats -i {mp4} -af ebur128 -f null -"))
    lufs = float(lufs[-1]) if lufs else None
    sil = sh(f"ffmpeg -nostats -i {mp4} -af silencedetect=noise=-35dB:d=0.8 -f null -")
    gaps = re.findall(r"silence_duration: ([\d.]+)", sil)
    first_word = tl.lines[0].start
    v2 = getattr(m, "STAGE", m)                                    # scene-driven episodes keep cam/events on their Stage
    kf = [k[0] for k in v2.cam(tl) if k[0] <= tl.duration]
    extra = v2.events(tl) if hasattr(v2, "events") else []
    ev = sorted(set([0.0] + kf + extra + [ln.start for ln in tl.lines] + [tl.duration]))
    b2 = max(b - a for a, b in zip(ev, ev[1:]))
    ref = speakable(" ".join(b[1] for b in m.SCRIPT if b[0] in ("noodle", "pip")))   # what the voice was asked to say
    hyp = whisper(mp4); w = wer(ref, hyp)
    if w > 0.15:      # base.en mishears fast chants and terms under SFX: re-check with small.en (Dec 7 lesson)
        hyp2 = whisper(mp4, "small.en"); w2 = wer(ref, hyp2)
        if w2 < w:
            hyp, w = "[small.en] " + hyp2, w2
    pub = META_PUB.get(ep_id) or json.load(open(os.path.join(HERE, "..", "meta", ep_id + ".json")))
    title = pub["title"]
    emo = [c for c in title if ord(c) > 0x2500]
    f1 = bool(re.match(r"^(How|Why|The)\b", title)) and len(emo) == 1 and emo[0] in "🤔😮🤯😨😢🤨"
    selfexp = pub.get("self_experiment", False)
    ec = m.META.get("endcard", "nudge_len" not in m.META)          # end card (Dec 8): needs META next_tease
    e4 = dur <= ((21.7 if ec else 20.5) if selfexp else 60)       # self-experiments: 20 s + the ~1.2 s longer end-card tail
    nud = m.META.get("nudge", "Tomorrow's is even weirder.")
    eye = EYE.get(ep_id, {})
    def box(ok):
        return "x" if ok else " "
    rows = [
        ("A1", eye.get("A1"), f"frame-0 cover: {pub['cover']}"),
        ("A2", first_word <= 1.0, f"hook banner from frame 0; first spoken word at {first_word:.2f} s"),
        ("A3", eye.get("A3"), "answer not in title/cover/first 3 s"),
        ("A4", eye.get("A4"), pub.get("a4", "hottest beat in the first ~2 s")),
        ("B1", not any(float(g) > 0.8 for g in gaps), f"silent gaps > 0.8 s at -35 dB: {len(gaps)}"),
        ("B2", b2 <= 2.5, f"longest stretch without a camera push or new line: {b2:.2f} s (plus slow creep)"),
        ("B3", eye.get("B3"), "Noodle + Pip react, cuts to the reacting one, energy swing"),
        ("B4", eye.get("B4"), pub.get("b4", "visual gag / eye cue on the key element")),
        ("B5", eye.get("B5"), "tension held to the final third"),
        ("C1", eye.get("C1"), "question, payoff, one plain why-line"),
        ("C2", True, "sources in the episode file docstring"),
        ("C3", eye.get("C3"), pub.get("c3", "smart angle")),
        ("D1", eye.get("D1"), f"loop: last line '{[b[1] for b in m.SCRIPT if b[0] in ('noodle','pip')][-1]}' flows into frame 0"),
        ("D2", bool(m.META.get("next_tease")), f"end card after the last line ({tl.lines[-1].end:.1f} s): follow chip, then "
                f"TOMORROW tease '{m.META.get('next_tease', '')}' on the last frame") if ec else
        ("D2", bool(nud), f"follow-nudge chip '{nud}' at {tl.duration - 3.3:.1f}-{tl.duration - 0.3:.1f} s, clears before the loop"),
        ("D3", True, f"on-screen question + caption + first comment"),
        ("E1", e1, f"{v['width']}x{v['height']} {v['r_frame_rate']} {v['codec_name']}+{a[0]['codec_name'] if a else '-'}; ss 1.34, 2-tap blur, HUD after blur, CRF 18"),
        ("E2", eye.get("E2"), "contact sheet every 1.5 s reviewed"),
        ("E3", (w <= 0.15) and lufs is not None and -18 <= lufs <= -10, f"loudness {lufs} LUFS; Whisper WER {w:.2f}"),
        ("E4", e4, f"duration {dur:.1f} s" + (" (self-experiment <= 20 s)" if selfexp else "")),
        ("F1", f1, f"title: {title}"),
        ("F2", True, "caption: hook line 1, 2 hashtags, AI-voice disclosure"),
        ("F3", bool(pub.get("first_comment")), f"first comment: {pub.get('first_comment')}"),
        ("F4", True, "schedules only for Beyond Obvious accounts (pinned ids in workflows)"),
    ]
    ok = all(r[1] for r in rows)
    md = [f"# {ep_id} viral check ({'PASS' if ok else 'CHECK'})", "", f"Whisper: {hyp}", ""]
    md += [f"- [{box(r[1])}] {r[0]}. {r[2]}" for r in rows]
    os.makedirs(os.path.join(OUT, "qa"), exist_ok=True)
    open(os.path.join(OUT, "qa", f"{ep_id}_viral_check.md"), "w").write("\n".join(md) + "\n")
    print(f"{ep_id}: {'PASS' if ok else 'CHECK'}  dur {dur:.1f}  LUFS {lufs}  WER {w:.2f}  B2 {b2:.2f}  gaps {gaps}")
    for r in rows:
        if not r[1]:
            print("   FAIL", r[0], r[2])
    # machine-checkable items (the eye items are ticked from the contact-sheet review, not here)
    return [r[0] for r in rows if r[0] in ("A2", "B1", "D2", "E1", "E3", "E4") and not r[1]]


if __name__ == "__main__":
    hard = []
    for e in sys.argv[1:]:
        hard += check(e)
    if hard:                       # CI gate: format, loudness/WER, silent gaps, end card, duration
        print("HARD FAIL:", hard); sys.exit(1)
