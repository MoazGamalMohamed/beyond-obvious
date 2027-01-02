# -*- coding: utf-8 -*-
"""Replace ONE word (or a few adjacent words) in an approved take, and nothing else (moaz Dec 16: "only change the one
I told you"; "if I correct a word later, replace it with ease and get the final video immediately").

  python -I fs_swap.py BASE_DIR CODE LINE WORD[,WORD2..] [K]
    BASE_DIR  folder with the approved takes L00.wav + L00.json (fs_gate_voice output); edited in place (backup kept)
    WORD      the word(s) as written in the script line (adjacent words: give them all, comma-separated)
    K         donor takes to voice (default 6)

1 voices K donor takes of that line with the CURRENT lexicon/rules (fs_gate_voice, FS_KEEP_CANDS=1);
2 picks the donor whose named word(s) pass every check (ear, vowel rules, sound flags) and sit closest to moaz's own
  reading (SSL distance), ties broken by the whole-take score;
3 splices only those words into the approved take: cuts at PHONE boundaries (phonemes.phones_timed; word times left a
  doubled «ب» in المركب and ate the t of مسكت, moaz Dec 16), then the quietest point within 15 ms, 20 ms equal-power
  crossfades, loudness
  matched to the words it replaces, then 12 ms fades into every silent cut (no hard steps, no added noise);
4 updates the word times in L??.json; every other sample of the take is untouched.
"""
import time, json, os, re, shutil, subprocess, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)   # so local imports (phonemes, fisabil_tts...) work when run with -I from any cwd


HARD = ("heavy_light", "light_heavy", "qaf_hard", "qaf_soft", "geem", "unlike_moaz")   # same as fs_gate_voice.HARD


def rms(x): return float(np.sqrt(np.mean(x ** 2)) + 1e-9)


def quiet(a, sr, t, win=0.04):
    """move a cut to the quietest 10 ms frame within +-win of t"""
    n = int(0.010 * sr); best, bv = t, 1e9
    for c in np.arange(max(0, t - win), min(len(a) / sr, t + win), 0.005):
        i = int(c * sr); seg = a[max(0, i - n // 2):i + n // 2]
        if len(seg) and rms(seg) < bv: bv, best = rms(seg), c
    return best


def release_end(a, sr, t, w_start, nxt, step=0.005):
    """end of a word that is followed by a pause or the end of the line: the cut moves past the stop closure to the
    end of the word's last sound. Dec 18 sweep (T004 L9 «الموت», P040 «كملت», P020 «حصلت»): a final ت before a pause
    is a ~100 ms silent closure and then a weak burst AFTER the word's time stamp; the old cut (snapped to the burst's
    own onset, or quiet inside the closure) dropped the burst -> join check heard «d l m w» (moaz Dec 17 23:00Z:
    the last ت must be clear). nxt = start of the next word (None = end of line). Returns t when no pause follows."""
    lim = (len(a) / sr if nxt is None else nxt - 0.03)
    if lim - t < 0.06:
        return t
    lim = min(lim, t + 0.30)
    body = a[int(max(0, w_start) * sr):int(t * sr)]
    n = int(step * sr); last = None
    pk = max([rms(body[i:i + 2 * n]) for i in range(0, max(1, len(body) - 2 * n), n)] or [0.0])
    thr = max(0.002, 0.02 * pk)     # T004 L9: vowel 0.12 rms, the t burst 0.007-0.014 -> kept whole
    for c in np.arange(t, lim, step):
        seg = a[int(c * sr):int(c * sr) + n]
        if len(seg) and rms(seg) > thr:
            last = c + step
    return t if last is None else min(lim, last + 0.010)


def quiet_ms(a, sr, t0, t1, thr=0.004, step=0.005):
    """milliseconds of near-silence (5 ms frames under thr rms) between t0 and t1"""
    n = int(step * sr); q = 0
    for c in np.arange(max(0.0, t0), min(len(a) / sr, t1), step):
        seg = a[int(c * sr):int(c * sr) + n]
        if len(seg) and rms(seg) < thr:
            q += 1
    return q * step * 1000


def pause_end(a, sr, t, step=0.005, thr=0.004, reach=0.03, maxlen=0.6):
    """end of a pause (>= 30 ms of near-silence) that starts within 30 ms of t; None when there is none"""
    n = int(step * sr)
    q = lambda c: len(a[int(c * sr):int(c * sr) + n]) and rms(a[int(c * sr):int(c * sr) + n]) < thr
    st = next((c for c in np.arange(max(0.0, t - reach), t + reach, step) if q(c)), None)
    if st is None:
        return None
    c = st
    while c < min(len(a) / sr, st + maxlen) and q(c):
        c += step
    return c if c - st >= 0.03 else None


def xjoin(parts, sr, xf=0.02):
    n = int(xf * sr); out = parts[0]
    for p in parts[1:]:
        k = min(n, len(out), len(p))
        if k < 2: out = np.concatenate([out, p]); continue
        t = np.linspace(0, np.pi / 2, k)
        out = np.concatenate([out[:-k], out[-k:] * np.cos(t) + p[:k] * np.sin(t), p[k:]])
    return out


def smooth_cuts(a, sr, f=0.012):
    a = a.copy(); n = int(f * sr)
    z = (np.abs(a) < 1e-6).astype(np.int8); d = np.diff(np.r_[0, z, 0])
    for s, e in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
        if e - s < 0.008 * sr: continue
        k = min(n, s); a[s - k:s] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
        k = min(n, len(a) - e); a[e:e + k] *= np.sin(np.linspace(0, np.pi / 2, k)) ** 2
    return a


def joins(parts, sr, xf=0.02):
    """sample positions of the joins xjoin makes (each join overlaps the parts by xf)"""
    k = int(xf * sr); out = []; pos = len(parts[0])
    for p in parts[1:]:
        pos -= min(k, pos, len(p)); out.append(pos); pos += len(p)
    return out


def smooth_near(a, sr, at, win=0.15, f=0.012):
    """smooth_cuts only on the silences next to the new joins. Dec 17 A31 L1: fading EVERY silent cut of the line again
    (the voicer had already faded them) thinned «فعلًا» two words before the splice («f i E l a m a n» -> «… m a»).
    Everything else stays the very same samples as the approved take."""
    sm = smooth_cuts(a, sr, f); out = a.copy(); n = int(f * sr)
    z = (np.abs(a) < 1e-6).astype(np.int8); d = np.diff(np.r_[0, z, 0])
    for s0, e0 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
        if any(s0 - win * sr <= j <= e0 + win * sr for j in at):
            lo, hi = max(0, s0 - n), min(len(a), e0 + n); out[lo:hi] = sm[lo:hi]
    return out


def snap(ph, t, win=0.06, side=0, slack=0.015):
    """nearest phone onset to a word-time edge t (phone boundaries are where a cut cannot split a sound).
    side=-1: t is where the swapped word STARTS -> never snap more than 15 ms earlier, into the previous word;
    side=+1: t is where it ENDS -> never snap more than 15 ms later, into the next word.
    moaz Dec 17 17:45Z (T003 L8 «اعترفت بيه رسمي»: "the second word is not even there"): the start of «رسمي» snapped
    46 ms back to the onset of the long ii of «بيه» -> the splice cut «بيه» down to its b. A cut that lands a little
    late leaves a doubled sound, which join_check and words_check hear; one that lands early silently eats a word."""
    lo, hi = (t - slack, t + win) if side < 0 else (t - win, t + slack) if side > 0 else (t - win, t + win)
    on = [x for _p, x in ph if lo <= x <= hi]
    return min(on, key=lambda x: abs(x - t)) if on else t


def join_check(path, po, pn, os_, oe, ns, ne, m=0.12):
    """listen across the joins: the result must have the phones of (old before the cut) + (donor word) + (old after
    the cut), no more, no fewer. moaz's «المركب» had an extra «k i» left from the old word (…r k i p k i…); a dropped
    t in «مسكت» is the opposite case. A difference of 2+ phones = failed join (returns the problem, empty = clean)."""
    from phonemes import phones_timed
    ph = phones_timed(path); d = ne - ns
    exp = [p for p, x in po if os_ - m <= x < os_] + [p for p, x in pn if ns <= x < ne] + [p for p, x in po if oe <= x < oe + m]
    got = [p for p, x in ph if os_ - m <= x < os_ + d + m]
    return [] if abs(len(got) - len(exp)) < 2 else [f"heard {' '.join(got)} | expected {' '.join(exp)}"]


_SOUND = []


# the listener's own confusions on UNCHANGED audio (T005 L9: the same «متر» heard «m i ^ r» before the splice and
# «m i t a r» after it; «ستراسبورج» s/S): one class each. What a splice can really do is ADD or DROP a sound.
_EMPH = {"T": "t", "^": "t", "S": "s", "D": "d", "*": "d", "Z": "z", "j": "g"}


def _cons(per):
    """consonant skeleton of heard phones: vowels dropped, a geminate symbol (rr) as one consonant, emphatics plain
    (the listener's own noise on the SAME audio: «ستراسبورج» s/S, «طن» nn/n; heavy-light is judged by the gate)."""
    import fs_gate
    out = []
    for i, s in enumerate(per):
        if fs_gate._V(s.lower()):
            continue
        # Dec 18 (T003 L9 «ومشي»): the same final long ii heard «m i $ y» on the donor and «m i $ i» after the splice
        # -> a y that no vowel follows is the listener's spelling of ii (a w after u: uu), not a consonant; after an
        # a-vowel it stays (the diphthongs of «شاي», «جو»)
        nx = per[i + 1].lower() if i + 1 < len(per) else ""
        pv = per[i - 1].lower() if i else ""
        s = s.rstrip("ː")
        s = s[0] if len(s) == 2 and s[0] == s[1] else s
        if not (nx and fs_gate._V(nx)) and (s in ("y", "j") and not pv.startswith(("a", "æ", "ɑ"))
                                            or s == "w" and pv.startswith(("u", "ʊ"))):
            continue      # (a w after a consonant stays: the conjunction و, moaz Dec 17 «خمسمية و»)
        out.append(_EMPH.get(s, s))
    return out


def _vows(per):
    import fs_gate
    return [s.lower() for s in per if fs_gate._V(s.lower())]


def _eaten(vb, va, edge):
    """a neighbour's vowels after the splice vs before: lengthening or one extra vowel at the edge that touches the
    splice is the listener's noise; a vowel that got SHORTER, went missing or changed is an eaten sound (the «بيه»
    case: «b ii» -> «b i»). edge = -1: the splice is after this word (its end), +1: before it (its start)."""
    if vb == va:
        return False
    if len(va) == len(vb) + 1:                           # one extra vowel, only at the splice side
        va = va[:-1] if edge < 0 else va[1:]
    if len(va) != len(vb):
        return True
    return any(not (y == x or (y[0] == x[0] and len(y) >= len(x))) for x, y in zip(vb, va))


def words_check(before, after, donor, text, i0, i1, donor_text=None, j0=None):
    """listen to the whole line before and after the splice (the gate's own listener + word split).
    Neighbours (the words left and right of the swap): no consonant lost or added, no vowel shortened, lost or changed
    (moaz Dec 17 17:45Z: «بيه» was heard «b ii» before the «رسمي» swap and «b i» after it, and he heard it as missing).
    Swapped words: the same consonants as in the donor (one may move across the word edge in the listener's split),
    and the rule the swap is for must still hold in the spliced line (fs_word_rules + construct t).
    Dec 17 18:3xZ: the first version compared every heard phone exactly and refused 3 good splices on listener noise
    (T004 «بدو» uu/u, T005 «ستراسبورج» s/S, A89 «مَيَّة» a/aa). Returns (problems, heard phones of the result)."""
    import fisabil_tts as FT, fs_gate, fs_sound, fs_word_rules as WR
    if not _SOUND:
        _SOUND.append(fs_sound.Sound())
    S = _SOUND[0]
    toks, tg, cons, _b = FT.line_targets(text.replace(":", "،"))
    heard = {k: fs_gate.hear_t(S, p) for k, p in (("b", before), ("a", after), ("d", donor))}
    per = {k: fs_gate.split_words(tg, h)[0] for k, h in heard.items()}
    n = len(toks)
    lo, hi = max(0, i0 - 1), min(n - 1, i1 + 1)
    g0 = lambda k, x: per[k][x] if 0 <= x < len(per[k]) else []
    g = g0
    # Dec 18 (T004 L9 teaser from T005 L0): a donor from ANOTHER line is split by ITS OWN text; its word j0 + m stands
    # for the line's word i0 + m (before, the donor was split by this line's text and the check expected the donor
    # line's next words, «من غير ما يقدروا», after a splice that correctly kept this line's «لحد»)
    if donor_text and j0 is not None and donor_text.replace(":", "،") != text.replace(":", "،"):
        _dt = FT.line_targets(donor_text.replace(":", "،"))[1]
        _pd = fs_gate.split_words(_dt, heard["d"])[0]
        g = lambda k, x: ((_pd[j0 + x - i0] if 0 <= j0 + x - i0 < len(_pd) else []) if k == "d" else g0(k, x))
    probs = []
    # only the sounds NEXT TO the cuts are compared in the neighbours (their last / first 2 phones): the rest of a
    # neighbour is untouched audio, and its differences are the listener's (T004 L7 «ووصل» heard «b i w i S l» before,
    # «u i w i S l» after: its first w, far from the cut)
    side = lambda k, x: (g(k, x)[-2:] if x < i0 else g(k, x)[:2]) if (x < i0 or x > i1) else g(k, x)
    exp = sum((side("b", x) if (x < i0 or x > i1) else g("d", x) for x in range(lo, hi + 1)), [])
    got = sum((side("a", x) for x in range(lo, hi + 1)), [])
    ce, cg = _cons(exp), _cons(got)
    # equal, or ONE extra consonant that a word split moved across a word edge (T005 «ستراسبورج»: the donor's split
    # gave its final g to the next word); any other extra consonant is a doubled sound or a trace of the old word
    # (T005 L9 «m uu g a r a», «m i t a r t a r»), and a MISSING one is never the split -> refused (moaz's «مسكت»)
    end_c = lambda p, i: (_cons(p) or [None])[i]
    spill = {end_c(g("d", i1 + 1), 0), end_c(g("d", i0 - 1) if i0 else [], -1), end_c(g("b", i1), -1), end_c(g("b", i0), 0)}
    if not (cg == ce or (len(cg) == len(ce) + 1
                         and any(cg[:x] + cg[x + 1:] == ce and cg[x] in spill for x in range(len(cg))))):
        probs.append(f"consonants around the swap: expected «{' '.join(ce)}», heard «{' '.join(cg)}»")
    for k, edge in ((i0 - 1, -1), (i1 + 1, +1)):
        # Dec 18 (T004 L0 «أيام» «< a yy aa m» -> «< a yy aa m u»): one extra vowel at the splice edge shifts the
        # 2-phone side window (aa m -> m u) and read as a changed vowel; the whole word must ALSO show the loss
        # Dec 18 (T006 L4 «والناس غِرْقِت»): the old take linked «والناس» into a «غْرِقِت» cluster with an extra «u»
        # («w a nn aa z u»); the right word starts with a vowel and the extra u is gone. A final vowel that the
        # neighbour's TARGET does not have (it ends in a consonant letter) is a linking vowel, not part of the word
        import fs_gate as _G
        _bk, _ak = g("b", k) if 0 <= k < n else [], g("a", k) if 0 <= k < n else []
        if edge < 0 and len(_bk) >= 2 and _ak == _bk[:-1] and _G._V(_bk[-1].lower()) and not _G._V(_bk[-2].lower()) \
                and FT.bare(tg[k])[-1:] not in "اىيوةه":
            continue
        if 0 <= k < n and g("b", k) and _eaten(_vows(side("b", k)), _vows(side("a", k)), edge) \
                and _eaten(_vows(g("b", k)), _vows(g("a", k)), edge):
            probs.append(f"neighbour «{toks[k]}» was «{' '.join(g('b', k))}», now «{' '.join(g('a', k))}»")
    for k in range(i0, min(i1 + 1, n)):
        for p in WR.check(toks[k], tg[k], g("a", k), k in _b):
            probs.append(f"swapped «{toks[k]}»: {p} ({' '.join(g('a', k))})")
        b = FT.bare(tg[k])
        if b.endswith("ت") and k in cons and g("a", k) and not {"t", "T", "tt", "TT"} & set(g("a", k)):
            probs.append(f"swapped «{toks[k]}»: construct t missing ({' '.join(g('a', k))})")
    return probs, " ".join(heard["a"])


def pace_check(base, L, before, after, t0, t1, t0_old, t1_old):
    """the swapped words must keep the pace of the take (fs_pace): the speech run they sit in may not end up more
    than 18 % off the episode's pace, unless it already was before the swap (then it may not get worse).
    moaz Dec 17 17:45Z: "why some parts are slow and others are fast? keep it natural"."""
    import fs_pace
    others = [p for p in fs_pace.takes(base) if not p.endswith(f"L{L:02d}.wav")]
    med = fs_pace.median_rate(others + [after])
    if not med:
        return []
    da, db = fs_pace.span_dev(after, t0, t1, med), fs_pace.span_dev(before, t0_old, t1_old, med)
    lim = fs_pace.TOL if os.environ.get("FS_SWAP_PACE_STRICT") == "1" else max(fs_pace.TOL, abs(db) + 0.02)
    if abs(da) > lim:
        return [f"pace {da:+.0%} against the episode ({med:.1f} phones/s; before the swap {db:+.0%})"]
    return []


def bare(w):
    import re
    return re.sub(r"[\u064B-\u0652\u0670.،؟!:؛…\"]", "", w)


def find(words, names):
    ws = [bare(w) for w, _a, _b in words]; nb = [bare(x) for x in names]
    for j in range(len(ws) - len(nb) + 1):
        if ws[j:j + len(nb)] == nb: return j, j + len(nb) - 1
    raise SystemExit(f"word(s) {names} not found in {ws}")


def whole_line(base, code, L, K):
    """WORDS = "*": the script line itself changed (moaz Dec 17 17:52Z: «خمسمية و…», a reworded line), so no word of
    the old take can be kept. Voice K takes of the line with the current script and rules, keep only takes in which
    EVERY word passed every check (and the voice held), and install the one closest to the episode's pace (fs_pace),
    ties broken by the take score. The approved take is backed up in _before_swap/ as for word swaps."""
    import fs_pace
    donor = f"/tmp/fs_swap/{code}_L{L:02d}_line"
    shutil.rmtree(donor, ignore_errors=True)
    env = dict(os.environ, FS_KEEP_CANDS="1", FS_SSL_REF=os.environ.get("FS_SSL_REF", "1"),
               HF_HUB_OFFLINE=os.environ.get("HF_HUB_OFFLINE", "0"))
    env.pop("FS_SWAP_WORDS", None); env.pop("FS_SPEED", None)
    env.setdefault("FS_LINE_MIN_CLEAN", "14" if os.environ.get("FS_F0_TARGET") else "6")   # early stop (see fs_gate_voice)
    for attempt in range(4):
        pr = subprocess.run([sys.executable, "-u", "-I", os.path.join(HERE, "fs_gate_voice.py"), code, str(K), donor, str(L)],
                            env=env, cwd=HERE)
        if pr.returncode == 0:
            break
        if attempt == 3:
            raise SystemExit(f"voicing failed rc={pr.returncode}")
        time.sleep(90 * (attempt + 1)); shutil.rmtree(donor, ignore_errors=True)
    cands = []
    for f in sorted(os.listdir(donor)):
        if f.startswith(f"L{L:02d}") and f.endswith(".json"):
            c = json.load(open(os.path.join(donor, f))); c["path"] = os.path.join(donor, f[:-5] + ".wav")
            if os.path.exists(c["path"]) and "k" in c:
                cands.append(c)
    clean = [c for c in cands if not c.get("ear_bad") and not c.get("heavy_bad") and not c.get("voice_bad")
             and not any(x[1] in HARD for x in c.get("sound", []))]
    others = [p for p in fs_pace.takes(base) if not p.endswith(f"L{L:02d}.wav")]
    med = fs_pace.median_rate(others) if others else None
    def pace(c):
        if not med:
            return 0.0
        d = [fs_pace.off(v, med) for a, b, v in fs_pace.runs(c["path"]) if b - a >= fs_pace.MIN_RUN]
        return max(map(abs, d)) if d else 0.0
    print("whole-line takes (score, clean, pace dev):", [(c["score"], c in clean, round(pace(c), 2)) for c in cands])
    # Jan 2 2027 (B32 L1, B34 L2 L5): a take called OK here was refused afterwards by the package gate (word unlike moaz's
    # at distance 1.0, a word at 32 phones/s, a saved word rule). Same test in both places: only a take that fs_ready_check
    # accepts may be installed, so "OK" means the line is done.
    why = {}
    try:
        import fs_ready_check as RC
        from fisabil_eps import EPS as _E
        for c in clean:
            j_ = dict(c); j_.setdefault("text", _E[code]["lines"][L][1])
            why[id(c)] = RC.hard(j_) + RC.rules(code, L, j_)
    except Exception as e:
        print("package test n/a:", repr(e)[:200])
    if clean:
        b_ = min(clean, key=lambda c: (len(why.get(id(c), [])), pace(c) > fs_pace.TOL, c["score"]))
        print("BEST-OF-CLEAN:", "; ".join(map(str, why.get(id(b_), []))) or "no flag", f"| pace off {pace(b_):.2f} (limit {fs_pace.TOL:.2f})")
    clean = [c for c in clean if not why.get(id(c))]
    ok = [c for c in clean if pace(c) <= fs_pace.TOL]
    if not ok:
        print(f"NO CLEAN TAKE: none of {len(cands)} takes of L{L} passed every word check at a natural pace; take kept")
        # Dec 17: keep the 3 best near-misses (voice held, natural pace) with what each listener wrote, so a word that
        # fails in every take (T004 L7 «الجزاير» 16/16) can be judged: a listener spelling (الجزائر) or a real slip?
        # They are NOT installed; moaz's ear can pick one (fs_gate_install FS_EAR_OK) or they show what to fix.
        near = sorted([c for c in cands if not c.get("voice_bad") and pace(c) <= fs_pace.TOL], key=lambda c: c["score"])[:3]
        if near:
            cd = os.path.join(base, "_cands"); os.makedirs(cd, exist_ok=True)
            for n_, c in enumerate(near):
                stem = f"L{L:02d}_c{n_}"
                shutil.copy(c["path"], os.path.join(cd, stem + ".wav"))
                json.dump({k: v for k, v in c.items() if k != "path"}, open(os.path.join(cd, stem + ".json"), "w"),
                          ensure_ascii=False, indent=1)
                print("near-miss", stem, "score", c["score"], "ear", c.get("ear_bad"), "heavy", c.get("heavy_bad"),
                      "heard", json.dumps(c.get("heard"), ensure_ascii=False))
        raise SystemExit(3)
    # moaz Dec 19 19:01Z (A14 L5, a third voice the lock passed): Mariam sounded more like a stock female voice (Sarah
    # 0.94) than herself (0.87). Prefer takes in which her own print beats every other locked voice in every window.
    def vmargin(c):
        try:
            from fisabil_eps import EPS, VOICE
            import eg_voicelock as VL
            rows = VL.measure(c["path"], VOICE[EPS[code]["lines"][L][0]])
            return min(min(o - x, o - s) for _t, o, x, _a, s, _b in rows) if rows else 0.0
        except Exception as e:
            print("voice margin n/a:", e); return 0.0
    vm = {id(c): vmargin(c) for c in ok}
    print("whole-line voice margins:", sorted(round(v, 3) for v in vm.values()))
    # Jan 2 2027 (P038 L4): a take with «الرُّصيف» was installed over two flawless ones for +0.008 against -0.03 of voice
    # margin, while approved lines of the same episode sit at -0.01 ... -0.10 (Sarah-like Mariam, A14, was -0.07). A margin
    # is a doubt only below -0.05; above it a take without any soft flag wins.
    pick = min(ok, key=lambda c: (vm[id(c)] < -0.05, round(pace(c), 2) > 0.10, c["score"], -vm[id(c)], pace(c)))
    # moaz Dec 19 20:19Z (A14 L4 re-voiced, "has not changed at all"): the line sat ~15 Hz under the same speaker's
    # other lines of the episode (112 vs 125-131 Hz) = "another man". FS_F0_TARGET (Hz): among the clean takes, take
    # the one whose median pitch is closest to the speaker's other lines.
    if os.environ.get("FS_F0_TARGET"):
        import librosa, numpy as np, soundfile as _sf
        def f0(c):
            a, sr = _sf.read(c["path"], dtype="float32"); a = librosa.resample(a, orig_sr=sr, target_sr=16000)
            f, v, _ = librosa.pyin(a, fmin=70, fmax=400, sr=16000, frame_length=1024, hop_length=160)
            return float(np.median(f[v])) if v.any() else 0.0
        tgt = float(os.environ["FS_F0_TARGET"]); F = {id(c): f0(c) for c in ok}
        print("whole-line median F0 of clean takes:", sorted(round(x) for x in F.values()), "target", tgt)
        pick = min(ok, key=lambda c: (abs(F[id(c)] - tgt), c["score"]))
        print(f"picked F0 {F[id(pick)]:.0f} Hz")
    print(f"picked voice margin {vm[id(pick)]:+.3f}")
    # moaz Dec 20 (A14 L4: 4 single takes in a row "still a different voice"; no metric hears it): FS_KEEP_TOP=n keeps
    # n clean natural-pace takes in _cands/ (pick = ok0) so his ear chooses among them in one listen.
    if os.environ.get("FS_KEEP_TOP"):
        cd = os.path.join(base, "_cands"); os.makedirs(cd, exist_ok=True)
        rest = sorted([c for c in ok if c is not pick], key=lambda c: (c["score"], pace(c)))
        for n_, c in enumerate([pick] + rest[:int(os.environ["FS_KEEP_TOP"]) - 1]):
            shutil.copy(c["path"], os.path.join(cd, f"L{L:02d}_ok{n_}.wav"))
            json.dump({k: v for k, v in c.items() if k != "path"}, open(os.path.join(cd, f"L{L:02d}_ok{n_}.json"), "w"),
                      ensure_ascii=False, indent=1)
            print(f"kept L{L:02d}_ok{n_} score {c['score']} voice margin {vm[id(c)]:+.3f}")
    bk = os.path.join(base, "_before_swap"); os.makedirs(bk, exist_ok=True)
    for ext in ("wav", "json"):
        if os.path.exists(os.path.join(base, f"L{L:02d}.{ext}")):
            shutil.copy(os.path.join(base, f"L{L:02d}.{ext}"), os.path.join(bk, f"L{L:02d}.{ext}"))
    shutil.copy(pick["path"], os.path.join(base, f"L{L:02d}.wav"))
    j = {k: v for k, v in pick.items() if k != "path"}
    j.setdefault("text", json.load(open(os.path.join(donor, f"L{L:02d}.json"))).get("text"))
    j["model"] = json.load(open(os.path.join(donor, f"L{L:02d}.json"))).get("model")
    j.setdefault("swaps", []).append({"words": ["*"], "donor": pick["path"], "say": pick.get("say"), "pace": round(pace(pick), 2)})
    json.dump(j, open(os.path.join(base, f"L{L:02d}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"L{L}: whole line re-voiced (take k={pick['k']}, score {pick['score']}, pace {pace(pick):+.0%})")


def main(base, code, line, names, K=6):
    if names == "*":
        return whole_line(base, code, int(line), K)
    names = names.split(","); L = int(line)
    # moaz Dec 17 05:30Z (P014 «بطارية عربيتك»: "traces from the previous recording"): a construct head is said
    # linked into the next word (battariyyit-ʕarabiitak), so swapping the head alone leaves a seam. Take the pair.
    try:
        import fisabil_tts as FT
        _txt = json.load(open(os.path.join(base, f"L{L:02d}.json")))["text"].replace(":", "،")
        _toks, _tg, _cons, _brk = FT.line_targets(_txt)
        _b = [bare(t) for t in _toks]; _nb = [bare(x) for x in names]
        for j in range(len(_b) - len(_nb) + 1):
            if _b[j:j + len(_nb)] == _nb:
                end = j + len(_nb) - 1
                if end in _cons and end + 1 < len(_toks) and end not in _brk:
                    names = names + [_toks[end + 1]]
                    print("construct head: swapping it together with the next word:", names)
                break
    except Exception as e:
        print("note: construct pairing not checked:", e)
    donor = f"/tmp/fs_swap/{code}_L{L:02d}"
    # several words on one line share ONE donor voicing (FS_SWAP_REUSE=1, set by fs_swap_jobs for the 2nd+ word of a
    # line in the same run): voicing K takes is the slow part, the splice per word takes seconds
    reuse = os.environ.get("FS_SWAP_REUSE") == "1" and os.path.isdir(donor) and \
        any(f.startswith(f"L{L:02d}.c") and f.endswith(".json") for f in os.listdir(donor))
    ready = os.environ.get("FS_SWAP_DONOR")       # e.g. gpu_takes_d16/FS-P014/L01: a finished take (any line) whose
    if ready:                                      # same word passed every check (moaz Dec 16: the first «مركب» came
        reuse = True                               # from line 3's «المركب»); no voicing at all
    if not reuse:
        shutil.rmtree(donor, ignore_errors=True)
        env = dict(os.environ, FS_KEEP_CANDS="1", FS_SSL_REF=os.environ.get("FS_SSL_REF", "1"), HF_HUB_OFFLINE=os.environ.get("HF_HUB_OFFLINE", "0"),
                   FS_SWAP_WORDS=os.environ.get("FS_SWAP_LINE_WORDS") or ",".join(names),   # stop once takes say them clean:
                   FS_SWAP_MIN_CLEAN=os.environ.get("FS_SWAP_MIN_CLEAN", "2"),     # 2 = a spare donor if a join fails
                   FS_SWAP_SOFT_OK="|".join(f"{x[0]}:{x[1]}" for x in json.load(open(os.path.join(base, f"L{L:02d}.json"))).get("sound", [])
                                            if x[1] not in HARD))   # soft flags the take already has (see word_bad)
        # Dec 17: many parallel runners share one IP and Hugging Face answered 429 (rate limit) while the voicer loaded
        # its models -> the swap failed in 2 minutes. Wait the window out and try again (up to 4 times).
        for attempt in range(4):
            pr = subprocess.Popen([sys.executable, "-u", "-I", os.path.join(HERE, "fs_gate_voice.py"), code, str(K), donor, str(L)],
                                  env=env, cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            seen429 = False
            for ln in pr.stdout:
                print(ln, end="", flush=True); seen429 = seen429 or "429 Too Many Requests" in ln
            if pr.wait() == 0:
                break
            if not seen429 or attempt == 3:
                raise subprocess.CalledProcessError(pr.returncode, "fs_gate_voice.py")
            print(f"Hugging Face rate limit: waiting {90 * (attempt + 1)} s, then voicing again", flush=True)
            time.sleep(90 * (attempt + 1)); shutil.rmtree(donor, ignore_errors=True)
    else:
        print("reusing donor takes of this line:", donor)
    cands = []
    if ready:
        c = json.load(open(ready + ".json")); c["path"] = ready + ".wav"; c["sound"] = [x for x in c.get("sound", [])
            if bare(x[0]) not in {bare(n) for n in names}] if c.get("swaps") else c.get("sound", [])
        cands.append(c)
    for f in (sorted(os.listdir(donor)) if not ready else []):
        if not (f.startswith(f"L{L:02d}.c") and f.endswith(".json")): continue
        c = json.load(open(os.path.join(donor, f))); c["path"] = os.path.join(donor, f[:-5] + ".wav")
        if os.path.exists(c["path"]): cands.append(c)
    best = os.path.join(donor, f"L{L:02d}.json")
    if not ready and os.path.exists(best):
        b = json.load(open(best)); b["path"] = os.path.join(donor, f"L{L:02d}.wav"); cands.append(b)
    nb = {bare(x) for x in names}
    # flags name the word in its SPOKEN target form (تنقذ is checked as «تِنْقِز»): match those too, or a donor that
    # still fails a respelled word looks clean (P014 L10, Dec 17: «تنقذ» swapped for another take with no ق)
    try:
        import fisabil_tts as FT
        _toks, _tg, _c, _b = FT.line_targets(json.load(open(os.path.join(base, f"L{L:02d}.json")))["text"].replace(":", "،"))
        nb |= {bare(g) for t, g in zip(_toks, _tg) if bare(t) in nb}
    except Exception as e:
        print("note: spoken forms not matched:", e)

    # P014 L0 (Dec 17): every donor of «بطارية عربيتك» carried the soft word-bank flag (عربيتك 'not_like_moaz') that the
    # approved take ALSO carries and moaz never named -> no donor was "clean" and the seam he heard stayed. A soft flag
    # (not in HARD) only counts against a donor when the take being fixed does NOT already have it on that word:
    # a donor must never be worse than the take, but it need not beat guesses moaz did not ask about.
    soft_ok = {(bare(x[0]), x[1]) for x in json.load(open(os.path.join(base, f"L{L:02d}.json"))).get("sound", [])
               if x[1] not in HARD}

    def word_bad(c):
        flagged = {bare(w.split(" (")[0]) for w in c.get("ear_bad", [])} | {bare(w) for w in c.get("heavy_bad", [])} \
                  | {bare(x[0]) for x in c.get("sound", []) if x[1] in HARD or (bare(x[0]), x[1]) not in soft_ok}
        soft = sum(1 for x in c.get("sound", []) if bare(x[0]) in nb)
        same = sum(d for w, d in c.get("same", []) if bare(w) in nb)
        # a donor whose voice slipped (voice lock: third voice) is never spliced in, whatever its words say
        return (len(flagged & nb) + (len(nb) if c.get("voice_bad") else 0), soft, same, c["score"])
    cands.sort(key=word_bad)
    pick = cands[0]
    print("donor takes (word flags, soft flags, distance to moaz, take score):", [word_bad(c) for c in cands])
    if word_bad(pick)[0] and os.environ.get("FS_SWAP_FORCE") != "1":
        # P014 L8 (Dec 17): all 8 donors still had the light ط -> a blind swap changes nothing for the better.
        # Keep the take, say so; the caller tries a donor from another line (FS_SWAP_DONOR) or more takes.
        print(f"NO CLEAN DONOR: every donor take still fails {names}; the take is left as it was")
        raise SystemExit(3)
    oa, sr = sf.read(os.path.join(base, f"L{L:02d}.wav")); oj = json.load(open(os.path.join(base, f"L{L:02d}.json")))
    from phonemes import phones_timed
    po = phones_timed(os.path.join(base, f"L{L:02d}.wav"))
    i0, i1 = find(oj["words"], names)
    os_, oe = quiet(oa, sr, snap(po, oj["words"][i0][1], side=-1), 0.015), quiet(oa, sr, snap(po, oj["words"][i1][2], side=1), 0.015)
    _onx = oj["words"][i1 + 1][1] if i1 + 1 < len(oj["words"]) else None
    oe = max(oe, release_end(oa, sr, oj["words"][i1][2], oj["words"][i1][1], _onx))   # the old word's own tail goes too
    # moaz Dec 18 04:31Z («after مسافة there is some sound»): an old pause right before the swapped word stays whole;
    # the cut starts where the old pause ends (this block sat in whole_line by mistake until Dec 18 11:2xZ, so the
    # Dec 18 word swaps ran without it; whole_line crashed on it: NameError oa)
    _pe = pause_end(oa, sr, os_)
    if _pe is not None:
        os_ = _pe - 0.005
    bk = os.path.join(base, "_before_swap"); os.makedirs(bk, exist_ok=True)
    for ext in ("wav", "json"):
        shutil.copy(os.path.join(base, f"L{L:02d}.{ext}"), os.path.join(bk, f"L{L:02d}.{ext}"))
    # T003 L8 (Dec 17): the best donor's join failed while 3 other clean donors were unused -> try each clean donor
    # (best first) until one joins without a doubled or missing sound
    clean = [c for c in cands if not word_bad(c)[0]] or [pick]
    for n_try, pick in enumerate(clean[:int(os.environ.get("FS_SWAP_TRIES", "4"))]):
        na, sr2 = sf.read(pick["path"]); assert sr == sr2
        j0, j1 = find(pick["words"], names)
        pn = phones_timed(pick["path"])
        # donor cut: the swapped word is taken WHOLE -> its start may move earlier but not later, its end later but not
        # earlier (Dec 17 T004 «بدو»: the old side rule cut the donor's final uu short = a cut ending)
        ns, ne = quiet(na, sr, snap(pn, pick["words"][j0][1], side=1), 0.015), quiet(na, sr, snap(pn, pick["words"][j1][2], side=-1), 0.015)
        # moaz Dec 18 04:31Z (T003 v6 «after the word مسافة there is some sound»): the old take paused before the swapped
        # word, the donor ran «المسافة» into «منه», and the cut 60 ms early carried the donor's own «-a» into the pause.
        # When the old take pauses there, the donor starts at the end of ITS silence if it has one within 80 ms, else
        # exactly at its word stamp (never earlier).
        if _pe is not None:
            _ws = pick["words"][j0][1]
            _q = [c for c in np.arange(_ws - 0.08, _ws + 0.005, 0.005) if quiet_ms(na, sr, c, c + 0.01) >= 10]
            ns = max(_q) if _q else max(ns, _ws)
            if not _q:
                # Dec 18 (T004 L9 from T005 L0): the donor's stamp sat ~150 ms EARLY, inside the previous word's tail
                # («وتمنتاشر،» … 2.00 s, silence 2.01-2.08, «مِيَّات» from 2.09; stamp 1.93), so the cut carried that
                # tail in as a 20 ms sliver. A silence of >= 30 ms that starts within 250 ms after the stamp is the
                # real gap before the word: start at its end.
                _pe2 = next(((c, pe) for c in np.arange(_ws, _ws + 0.25, 0.005)
                             for pe in [pause_end(na, sr, c, reach=0.005)] if pe is not None), None)
                if _pe2 is not None:     # inside the silence, 40 ms before its end (a soft nasal onset reads as quiet)
                    ns = max(_pe2[0], _pe2[1] - 0.04)
                    print(f"donor stamp {_ws:.2f} s was early: the word starts after the silence ending {_pe2[1]:.2f} s")
        _nnx = pick["words"][j1 + 1][1] if j1 + 1 < len(pick["words"]) else None
        _re = release_end(na, sr, pick["words"][j1][2], pick["words"][j1][1], _nnx)
        if _re > pick["words"][j1][2]:
            ne = _re          # a pause follows: take the donor word to the end of its last sound (final stop burst)
        pad = 0.015
        seg = na[int(max(0, ns - pad) * sr):int((ne + pad) * sr)].copy()
        seg *= rms(oa[int(os_ * sr):int(oe * sr)]) / rms(na[int(ns * sr):int(ne * sr)])
        parts = ([oa[:int((os_ + pad) * sr)]] if os_ > pad else []) + [seg, oa[int(max(0, oe - pad) * sr):]]
        out = smooth_near(xjoin(parts, sr), sr, joins(parts, sr))
        # Dec 18 (T004 L9): the APPROVED take already had a 19 ms tick alone in the pause after «وبكرة:» (2.59 s, a
        # trim leftover between two digital silences) and every splice next to it was refused for that "sliver".
        # A sliver of the old take within 0.3 s of a join is cleared (it is never speech: fs_gate.blips).
        try:
            import fs_gate as _FG
            _sh = (ne - ns) - (oe - os_)
            for _a, _b in _FG.blips(os.path.join(bk, f"L{L:02d}.wav")):
                if _b <= os_ + 0.005 and os_ - _a < 0.3:
                    _t0, _t1 = _a, _b
                elif _a >= oe - 0.005 and _a - oe < 0.3:
                    _t0, _t1 = _a + _sh, _b + _sh
                else:
                    continue
                out[int(_t0 * sr):int(_t1 * sr) + 1] = 0.0
                print(f"cleared a {1000 * (_b - _a):.0f} ms tick the old take had at {_a:.3f} s (alone between silences)")
        except Exception as _e:
            print("note: old ticks not checked:", _e)
        sf.write(os.path.join(base, f"L{L:02d}.wav"), out, sr)
        here = os.path.join(base, f"L{L:02d}.wav")
        probs = join_check(here, po, pn, os_, oe, ns, ne)
        # a pause the listener heard in the old take must still be a pause after the splice (no sound filled into it)
        for _ot, _nt in ((os_, os_), (oe, os_ + (ne - ns))):
            _oq = quiet_ms(oa, sr, _ot - 0.10, _ot + 0.10)
            if _oq >= 40 and _ot < len(oa) / sr - 0.05 and quiet_ms(out, sr, _nt - 0.10, _nt + 0.10) < 0.5 * _oq:
                probs.append(f"the pause at {_ot:.2f} s ({_oq:.0f} ms) got filled with sound at the join")
        heard_after = None
        if not probs and os.environ.get("FS_SWAP_WORDS_CHECK", "1") == "1":
            probs, heard_after = words_check(os.path.join(bk, f"L{L:02d}.wav"), here, pick["path"], oj["text"], i0, i1,
                                             donor_text=pick.get("text"), j0=j0)
        if not probs and os.environ.get("FS_SWAP_PACE_CHECK", "1") == "1":
            probs = pace_check(base, L, os.path.join(bk, f"L{L:02d}.wav"), here, os_, os_ + (ne - ns), os_, oe)
        if not probs:
            # moaz Dec 17 20:48Z (T003 L08 «something after اللي… weird»): no stray sliver of sound and no pause after a
            # run-on word («اللي») at the joins
            import fs_gate
            jl = [os_, os_ + (ne - ns)]
            sl = [b_ for b_ in fs_gate.blips(here) if any(abs(b_[0] - x) < 0.3 for x in jl)]
            nw_ = [list(x) for x in oj["words"][:i0]] + [[x[0], x[1] - ns + os_, x[2] - ns + os_] for x in pick["words"][j0:j1 + 1]] \
                + [[x[0], x[1] + (ne - ns) - (oe - os_), x[2] + (ne - ns) - (oe - os_)] for x in oj["words"][i1 + 1:]]
            near = {k for k, x in enumerate(nw_) if any(abs(x[2] - y) < 0.3 or abs(x[1] - y) < 0.3 for y in jl)}
            ro = [r for r in fs_gate.run_on_flags(here, nw_) if "dip " in r[2] and int(r[2].split("dip ")[1].split(" ")[0]) >= 60]
            ro = [r for r in ro if any(bare(nw_[k][0]) == bare(r[0]) for k in near)]
            probs = ([f"stray sound slivers next to a join: {sl}"] if sl else []) + [f"pause after «{r[0]}»: {r[2]}" for r in ro]
            # moaz Dec 18 04:31Z (T003 v6 «بالظبط seems that you skipped the baa»): a swapped word ending in ب + stop
            # must show the b RELEASED in the spliced audio (fs_gate.b_release_bursts >= 2)
            import fisabil_tts as FT
            _tk, _tgs = FT.line_targets(oj["text"].replace(":", "،"))[:2]
            for k in range(i0, i1 + 1):
                if k < len(_tgs) and len(nw_) == len(_tk) and re.search(r"بْ[طتدكق]$", _tgs[k]):
                    _nb = fs_gate.b_release_bursts(here, nw_[k][1], nw_[k][2], nw_[k + 1][1] if k + 1 < len(nw_) else None)
                    if _nb is not None and _nb < 2:      # ear note only: moaz's own «بالظبط» has 1 burst in 21/24
                        print(f"ear note: swapped «{_tk[k]}» shows {_nb} burst after its last vowel (moaz to listen)")
        if not probs:
            break
        print(f"JOIN CHECK FAILED with donor {n_try + 1}:", probs)
    else:
        print("JOIN CHECK FAILED with every clean donor -> restoring the approved take")
        for ext in ("wav", "json"):
            shutil.copy(os.path.join(bk, f"L{L:02d}.{ext}"), os.path.join(base, f"L{L:02d}.{ext}"))
        raise SystemExit(1)
    d = (ne - ns) - (oe - os_); w = oj["words"]
    new = [list(x) for x in w[:i0]] + [[x[0], x[1] - ns + os_, x[2] - ns + os_] for x in pick["words"][j0:j1 + 1]] \
          + [[x[0], x[1] + d, x[2] + d] for x in w[i1 + 1:]]
    oj["words"] = new; oj.setdefault("swaps", []).append({"run": os.environ.get("GITHUB_RUN_ID", "local"),
                                                          "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                                          "words": names, "donor": pick["path"], "say": pick.get("say"),
                                                          "donor_flags": word_bad(pick)[0]})
    if not word_bad(pick)[0]:      # the swapped-in word passed every check: its old flags no longer describe the take
        oj["sound"] = [x for x in oj.get("sound", []) if bare(x[0]) not in nb] \
            + [x for x in pick.get("sound", []) if bare(x[0]) in nb]       # soft flags the donor word still carries
        oj["ear_bad"] = [w for w in oj.get("ear_bad", []) if bare(w.split(" (")[0]) not in nb]
        oj["heavy_bad"] = [w for w in oj.get("heavy_bad", []) if bare(w) not in nb]
    if heard_after:                # the gate listener's phones of the NEW audio: fs_rule_sweep re-judges from these
        oj["phones"] = heard_after
    json.dump(oj, open(os.path.join(base, f"L{L:02d}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"L{L}: {names} replaced ({os_:.2f}-{oe:.2f} s <- donor {ns:.2f}-{ne:.2f} s); rest of the take untouched")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 6)
