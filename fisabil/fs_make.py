# -*- coding: utf-8 -*-
"""فى سبيل العلم — ONE command per episode, script to upload-ready files.

  python -I fs_make.py FS-A01            # check -> voice -> timing -> render -> cover -> publish pack -> QA
  python -I fs_make.py FS-A01 check      # only the pre-flight check (no audio): masri lint + lexicon coverage
  python -I fs_make.py FS-A01 render     # re-render from the existing voice (after a storyboard tweak)
  python -I fs_make.py FS-A01 fix        # FAST: after a lexicon/script/voice change, re-voice ONLY the lines the
                                         # gate rejects (stale or not clean), then re-time and render
  FS_VOICE_E=Mariam FS_VOICE_P=Mostafa   # env: pick the built-in voices without touching code
  python -I fs_make.py FS-C03,FS-D03     # several episodes in a row

Steps
 1 check   every spoken word must be masri (fisabil_masri.lint) and in the verified Egyptian lexicon (eg_lexicon);
           unknown words are listed with CALIMA-EGY proposals and the run stops (nothing is guessed).
 2 voice   fisabil_vo: up to N takes per line, word-by-word pronunciation listener,
           keeps the liveliest passing take. Any line still failing is reported and the run stops.
 3 timing  fs_words: word times for captions/beats + pause tightening (no mid-phrase gaps, short beats at punctuation).
 4 render  fs_story: cartoon, 60 fps, captions, SFX, ducked music, finish.
 5 pack    out/<code>/: <code>.mp4, cover.png (frame 0 = hook header + character mid-action), publish.json
           (title, description with the music credit, pinned comment), qa_sheet.png; copied to the project folder.
 6 QA      duration, loudness (-14 LUFS target), every line's pronunciation result, contact sheet.
HARD GATE (fisabil_tts.vo_gate, also enforced inside fs_story): nothing renders unless EVERY line was recorded
against the CURRENT lexicon vocalization of each of its words (fingerprint), with the current voice and text, and
every vowel of every word passed the listener on the audio that actually ships (after tightening/livening).
"""
import os, sys, json, subprocess, shutil, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PY = [sys.executable, "-I"]
STAGE = os.environ.get("FS_STAGE", "/mnt/project-files/studio/fisabil/episodes")


def sh(args, log):
    print("  $", " ".join(args[2:]) if args[:2] == PY else " ".join(args), flush=True)
    with open(log, "a") as f:
        r = subprocess.run(args, cwd=HERE, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode:
        print(open(log).read()[-3000:])
        raise SystemExit(f"step failed ({' '.join(args[2:4])}), see {log}")


def check(code):
    from fisabil_eps import EPS, MODS
    import fisabil_masri as MS, fisabil_tts as FT
    ep, mod = EPS[code], MODS[code]
    import fs_rules                                       # the FS rule book (FS_RULES.md) is binding on every path
    fs_rules.assert_binding()
    probs = fs_rules.check_script(code, [t for _, t, _o in ep["lines"]])  # banned words etc. (FS_RULES.md §3, §8)
    probs += [f"{f}: {p}" for f in ("title", "hook") for p in MS.lint(ep[f])]
    for i, (_, t, o) in enumerate(ep["lines"]):
        probs += [f"line {i}: {p}" for p in MS.lint(t) + MS.lint(o.get("cap", ""))]
        probs += [f"line {i}: no verified Egyptian entry for '{w}'" for w in FT.missing_words(t)]
        for tok in t.split():                # a feminine -ik written with kasra must have its own entry,
            tok = "".join(ch for ch in tok if "\u0600" <= ch <= "\u06ff")   # never fall back to the masc -ak one
            if tok.endswith("\u0650\u0643") and "\u0650\u0643" not in FT.lex_key(tok):
                probs.append(f"line {i}: feminine '{tok}' would be voiced as masculine '{FT.lex_key(tok)}' (add a kasra entry)")
        if code.split("-")[1][:1] == "U":    # ultra-shorts: EVERY word must be one moaz read aloud (no exceptions)
            import native_ref as NR
            probs += [f"line {i}: ultra-short word '{w}' is not in moaz's reading" for w in NR.uncovered_strict(t)]
        import eg_context as EC          # construct state must be decided by hand for every ة-word + next word pair
        for h, n in EC.undecided(t):
            probs.append(f"line {i}: decide «{h} {n}»: construct (taa said, -it) -> eg_context.CONSTRUCT, "
                         f"or plain (-a) -> eg_context.PLAIN")
        import eg_ref                   # every word's vowels against native Egyptian speech (moaz: compare with
        from eg_lexicon import LEX      # the known Egyptian Arabic): a clear disagreement must be fixed or reviewed
        for k, mine, ex, d in eg_ref.check_words([FT.lex_key(x) for x in FT.TOK.findall(t)], LEX):
            probs.append(f"line {i}: «{mine}» differs from native Egyptian speech {ex} at "
                         + ", ".join(f"{l}: ours {a}, natives {b} ({n}/{m})" for l, a, b, n, m in d)
                         + " -> fix eg_lexicon, or add the word to eg_ref.REVIEWED with the reason")
    for x in [mod.HEADER] + list(mod.SCREEN_TEXT):
        probs += [f"screen '{x}': {p}" for p in MS.lint(x)]
    if len(mod.SHOTS) != len(ep["lines"]) or len(mod.TRANS) != len(ep["lines"]):
        probs.append("storyboard: SHOTS/TRANS must have one entry per line")
    for k in ("CAPTION", "PIN"):
        if not getattr(mod, k, ""):
            probs.append(f"publish: {k} missing")
    try:                                   # warning only: the gate decides, this just saves wasted builds
        import fs_slips
        for i, (_, t, _o) in enumerate(ep["lines"]):
            for w, share, n in fs_slips.risky(t):
                print(f"  [{code}] line {i}: slip-prone word '{w}' (failed {share:.0%} of {n} takes) - consider rewording")
    except Exception as e:
        print("  (slip stats unavailable:", e, ")")
    if probs:
        try:
            import eg_propose
            for i, (_, t, _o) in enumerate(ep["lines"]):
                for w in FT.missing_words(t):
                    print("  proposal", w, "->", eg_propose.propose(w.split()[0], t))
        except Exception as e:
            print("  (analyzer proposals unavailable:", e, ")")
        raise SystemExit(f"[{code}] NOT READY:\n  " + "\n  ".join(probs))
    try:                                       # keep the corrections document in step with the rules
        import fs_corrections_doc; fs_corrections_doc.write()
    except Exception as e:
        print("  (corrections document not rebuilt:", e, ")")
    print(f"[{code}] check OK ({len(ep['lines'])} lines)")


WGOOD = 0.25          # Whisper word-error bar for a usable take (clean Egyptian sits ~0.0-0.2 under Whisper's MSA bias)


def vo_report(code):
    meta = json.load(open(os.path.join(HERE, "vo", code + ".json")))
    bad = [m["i"] for m in meta if m["nbad"] or m["score"] > WGOOD]
    for m in meta:
        print(f"   line {m['i']} {m['who']}: vowels {'OK' if not m['nbad'] else m['bad']} | words {m['score']} | "
              f"lively {m.get('live')} | {m['dur']}s")
    return bad


def pack(code):
    from fisabil_eps import EPS, MODS
    ep, mod = EPS[code], MODS[code]
    out = os.path.join(HERE, "out", code); os.makedirs(out, exist_ok=True)
    mp4 = os.path.join(out, code + ".mp4")
    sh(PY + ["fs_story.py", code, "frame", "0", os.path.join(out, "cover.png")], os.path.join(out, "log.txt"))
    sh(PY + ["fs_story.py", code, "sheet", os.path.join(out, "qa_sheet.png")], os.path.join(out, "log.txt"))
    desc = mod.CAPTION.strip() + "\n\n🎵 " + ep["credit"]
    if hasattr(mod, "BEATS"):                               # data-driven episodes use Noto emoji props
        import fs_auto
        desc += "\n" + fs_auto.EMOJI_CREDIT
    pub = dict(code=code, title=ep["title"], description=desc, pinned_comment=mod.PIN, made_for_kids=False,
               language="ar-EG", file=code + ".mp4", cover="cover.png")
    if hasattr(mod, "BEATS"):
        pub["render"] = fs_auto.RENDER_VERSION
    json.dump(pub, open(os.path.join(out, "publish.json"), "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lufs = [l for l in r.splitlines() if l.strip().startswith("I:")][-1].split()[1]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                               capture_output=True, text=True).stdout)
    print(f"[{code}] QA: {dur:.1f}s, {lufs} LUFS")
    if STAGE:
        dst = os.path.join(STAGE, code); os.makedirs(dst, exist_ok=True)
        for f in (code + ".mp4", "cover.png", "publish.json", "qa_sheet.png"):
            shutil.copy(os.path.join(out, f), os.path.join(dst, f))
        print(f"[{code}] staged -> {dst}")


def gate(code):
    import importlib, fisabil_tts as FT, eg_lexicon, fisabil_eps
    importlib.reload(eg_lexicon); importlib.reload(FT); importlib.reload(fisabil_eps)   # always the current files
    EPS, VOICE = fisabil_eps.EPS, fisabil_eps.VOICE
    js = os.path.join(HERE, "vo", code + ".json")
    meta = json.load(open(js)) if os.path.exists(js) else []
    return FT.vo_gate(EPS[code], meta, VOICE, WGOOD)


def voice_lines(code, lines, takes, log):
    """record (only) the given lines, with automatic extra rounds (FS_ROUNDS, default 2) on lines that still fail."""
    rounds = int(os.environ.get("FS_ROUNDS", "2"))
    for rnd in range(1, rounds + 1):
        sh(PY + ["fisabil_vo.py", code, str(takes)] + ([",".join(map(str, lines))] if lines is not None else []), log)
        vo_report(code)
        bad = [i for i, r in gate_pre_words(code).items()]
        if not bad:
            return
        print(f"[{code}] lines {bad} not clean yet -> {'another round' if rnd < rounds else 'stop'}")
        lines = bad
    raise SystemExit(f"[{code}] lines {lines} still fail the pronunciation/word check: reword them or add an "
                     f"ALTS spelling in eg_lexicon, then: python -I fs_make.py {code} fix")


def rescore(code):
    """re-check every stored take (its phonemes are saved) with the current listener; updates nbad/bad."""
    import fisabil_tts as FT
    from eg_vowels import check_line
    js = os.path.join(HERE, "vo", code + ".json")
    if not os.path.exists(js):
        return
    meta = json.load(open(js))
    for m in meta:
        toks = FT.TOK.findall(m["text"])
        if FT.missing_words(m["text"]) or not m.get("phones"):
            continue
        if m.get("phones_dev") and FT.PH_DEVICE == "cpu":   # phonemes heard on the Kaggle GPU: hear the take again on CPU
            raw = m.get("raw_wav", m["wav"])
            raw = raw if os.path.exists(raw) else os.path.join(HERE, "vo", os.path.basename(raw))
            if os.path.exists(raw):
                import phonemes as PH
                ph = PH.phones(raw)
                if ph != m["phones"]:
                    print(f"   line {m['i']}: CPU phonemes differ from the GPU pass")
                m["phones"] = ph
                m.pop("phones_dev")
        _t, tg, cons, brk = FT.line_targets(m["text"])
        st = FT.strict_set(toks) | FT.hard_set(toks)
        nb, rep = check_line(tg, m["phones"], st, FT.hard_set(toks), cons, brk)
        import eg_timing as TM                   # heavy letters (eg_emph) and t+ط pairs (eg_timing.clusters)
        if FT.heavy_words(m["text"]) or any(TM.cluster_units(w) for w in tg):   # need the take's own audio
            raw = m.get("raw_wav", m["wav"])
            raw = raw if os.path.exists(raw) else os.path.join(HERE, "vo", os.path.basename(raw))
            if os.path.exists(raw):
                nb, rep, _ph = FT.full_check(raw, tg, st, FT.hard_set(toks), cons, brk, m.get("voice"))
                m["heavy"] = FT.EMPH.VERSION
        if nb != m["nbad"]:
            print(f"   rescore line {m['i']}: {m['nbad']} -> {nb} {[(w, y) for _i, w, y in rep]}")
        m["nbad"], m["bad"] = nb, rep
        if m.get("listener") != FT.LISTENER and os.path.exists(m.get("raw_wav", m["wav"])):
            # a take heard by an older listener: hear the SAME take again with the careful one (no new audio)
            global _WM
            if _WM is None:
                _WM = FT.load_listener()
            m["heard"] = FT.hear(_WM, m.get("raw_wav", m["wav"])); m["listener"] = FT.LISTENER
            print(f"   re-listen line {m['i']} ({FT.LISTENER}): {m['heard']}")
        if m.get("heard") is not None:                 # word check: re-score what Whisper heard with the current scorer
            ws = round(FT.wscore(m["text"], m["heard"]), 3)
            if ws != m.get("score"):
                print(f"   rescore line {m['i']} words: {m.get('score')} -> {ws}")
            m["score"] = ws
            m["unheard"] = FT.unheard(m["text"], m["heard"])
            if m["unheard"]:
                print(f"   line {m['i']}: not heard {m['unheard']}")
    json.dump(meta, open(js, "w"), ensure_ascii=False, indent=1)


_WM = None


def gate_pre_words(code):
    """gate before fs_words (tightening not run yet): ignore only the 'final audio not verified' reason."""
    return {i: r for i, r in gate(code).items()
            if not r.startswith("final") and not r.startswith("pronunciation after tightening")
            and not r.startswith("pause problem")         # pauses are redone by fs_words first, takes only if still bad
            and not r.startswith("native reference missing")}   # new takes cannot fix that: moaz has to read it


POST_FAIL = ("pause problem", "pronunciation after tightening", "final audio:")


def words_and_pauses(code, takes, log):
    """word times + trimming; a line whose SHIPPED audio fails (an audible gap inside a sentence, a vowel or word the
    checks no longer hear after trimming) gets new takes right away, up to two rounds (Dec 7: such lines used to keep
    the same take forever, because only lines failing on the raw take were re-recorded)."""
    sh(PY + ["fs_words.py", code], log)
    for _rnd in range(2):
        pz = sorted(i for i, r in gate(code).items() if r.startswith(POST_FAIL))
        if not pz:
            return
        print(f"[{code}] lines {pz} fail on the shipped (trimmed) audio -> new takes")
        try:
            voice_lines(code, pz, takes, log)
        finally:
            sh(PY + ["fs_words.py", code], log)


def native_pass(code):
    """compare the shipped audio of every line with moaz's reading (native_ref.compare, as fs_words does after
    trimming) and store the result on the line; the audio, the word times and the video stay as they are."""
    import native_ref as NR
    from phonemes import phones_timed
    js, wj = os.path.join(HERE, "vo", code + ".json"), os.path.join(HERE, "vo", code + "_words.json")
    meta, W = json.load(open(js, encoding="utf-8")), json.load(open(wj, encoding="utf-8"))
    for m, words in zip(meta, W):
        wav = m["wav"] if os.path.exists(m["wav"]) else os.path.join(HERE, "vo", os.path.basename(m["wav"]))
        ph = phones_timed(wav)
        nc = NR.compare(m["text"], wav, words, ph)
        m["native_final"] = NR.VERSION if nc is not None else None
        m["native_bad"] = nc or []
        m["native_info"] = NR.info(m["text"], words, ph) if nc is not None else []
        print(f"[{code}] line {m['i']}: " + ("no reading" if nc is None else "; ".join(nc) or "matches moaz's reading"))
    json.dump(meta, open(js, "w"), ensure_ascii=False, indent=1)


def gpu_claimed(code, what):
    """an episode handed to a Kaggle GPU wave (gpu_claims.json) is voiced there only: a CPU build job that starts
    while the GPU has it would write a second, different set of takes for the same lines."""
    if what not in ("all", "voice", "fix") or os.environ.get("FS_DEVICE", "cpu") == "cuda":
        return False
    if not os.environ.get("GITHUB_ACTIONS") or os.environ.get("FS_IGNORE_CLAIMS"):
        return False
    p = os.path.join(HERE, "gpu_claims.json")
    return os.path.exists(p) and code in json.load(open(p)).get("codes", [])


def make(code, what="all", takes=None):
    takes = takes or int(os.environ.get("FS_TAKES", "8"))
    if what in ("sound", "soundfix"):               # SOUND FIRST (moaz, Dec 8-9): voice + every check, no picture.
        os.environ["FS_NO_RENDER"] = "1"            # the render comes later with `rerender`, which refuses unless
        what = {"sound": "voice", "soundfix": "fix"}[what]   # the gate still passes on exactly this audio
        if code.split("-")[1][:1] == "F" and "FS_NATIVE_REQUIRED" not in os.environ:
            os.environ["FS_NATIVE_REQUIRED"] = "0"  # film chunks are voiced BEFORE moaz reads the film: a missing
                                                    # reference is not a sound problem (lines he read are still compared)
    if gpu_claimed(code, what):
        print(f"[{code}] voiced on the Kaggle GPU (gpu_claims.json): this CPU job leaves it alone")
        return
    log = os.path.join(HERE, "out", f"{code}.log"); os.makedirs(os.path.dirname(log), exist_ok=True)
    t0 = time.time()
    check(code)
    if what == "check":
        g = gate(code)
        print(f"[{code}] voice gate: " + ("all lines verified" if not g else
              "; ".join(f"line {i}: {r}" for i, r in sorted(g.items()))))
        return
    if what in ("all", "voice"):
        voice_lines(code, None, takes, log)
        words_and_pauses(code, takes, log)
    if what == "native":                            # moaz's reading vs the SHIPPED takes: no new takes, no render
        native_pass(code)
        g = gate(code)
        print(f"[{code}] after the native comparison: " + ("all lines verified" if not g else
              "; ".join(f"line {i}: {r}" for i, r in sorted(g.items()))))
        return
    if what == "rerender":                          # layout change only: same verified audio, new video
        g = gate(code)
        if g:
            raise SystemExit(f"[{code}] REFUSING TO RE-RENDER (gate): " + "; ".join(f"line {i}: {r}" for i, r in sorted(g.items())))
        what = "render"
    elif what == "render":                          # takes made under an older listener: hear them again, then
        rescore(code)                               # re-run the trimming + final listen if the shipped audio lacks it
        if any(r.startswith("final") for r in gate(code).values()):
            words_and_pauses(code, takes, log)
    if what == "fix":                               # FAST PATH: re-voice only the lines the gate rejects
        rescore(code)                               # a listener refinement never needs new takes
        todo = sorted(gate_pre_words(code))
        if todo:
            print(f"[{code}] re-voicing only lines {todo}")
            voice_lines(code, todo, takes, log)
        words_and_pauses(code, takes, log)
    g = gate(code)
    if g:
        raise SystemExit(f"[{code}] REFUSING TO RENDER: " + "; ".join(f"line {i}: {r}" for i, r in sorted(g.items())))
    if os.environ.get("FS_NO_RENDER"):              # GPU voice pass (Kaggle): the render runs later on a CPU runner
        print(f"[{code}] voice verified (all lines pass the gate) in {(time.time() - t0) / 60:.1f} min")
        return
    if what in ("all", "voice", "render", "fix"):
        out = os.path.join(HERE, "out", code); os.makedirs(out, exist_ok=True)
        sh(PY + ["fs_story.py", code, "render", os.path.join(out, code + ".mp4")], log)
        pack(code)
    print(f"[{code}] done in {(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    import fs_rules; fs_rules.assert_binding()            # refuse to run any FS step without the rule book
    codes = sys.argv[1].split(",")
    what = sys.argv[2] if len(sys.argv) > 2 else "all"
    for c in codes:
        make(c, what)
