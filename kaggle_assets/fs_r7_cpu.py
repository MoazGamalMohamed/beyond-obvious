# Fi Sabil (FS) ONLY: voice training round 7 on GitHub CPU runners (Kaggle weekly GPU quota was used up on Dec 15).
# Same recipe as fs_r7_kernel.py, split in two stages (.github/workflows/fisabil_round7_cpu.yml):
#   asr   SHARD N AUDIO OUT.jsonl  : faster-whisper (Arabic, VAD, word timestamps) on this shard's files (first MAXMIN
#                                    minutes of each), cut 3-12 s spans at word gaps, keep only confident pure-Arabic
#                                    spans with a quiet background. Writes TEXT + times only (no audio).
#   train AUDIO ASR_DIR PRIV FSDIR : cut the kept spans from the private audio, LoRA on merged860 (r1..r5), checkpoints
#                                    A/B, evaluate both on the T002 story with the production gate; writes
#                                    $OUT/r7_summary.json, $OUT/r7_eval_takes.tar.gz, $OUT/r7_adapters.tar.
import os, sys, json, glob, re, subprocess, tarfile, time, shutil
import numpy as np

CFG = json.load(open(os.environ.get("R7_CFG", "fisabil/round7.json")))
AUDIO_EXT = (".opus", ".m4a", ".webm", ".mp3", ".wav")
AR = re.compile(r"^[ء-ي٠-٩ٮ-ۓ\s،؟.,!?…-]+$")
SR = 24000


def audio_files(root):
    fs = []
    for b in ("lectures", "egy", "hf"):
        fs += sorted(p for p in glob.glob(f"{root}/**/{b}/**/*", recursive=True) if p.lower().endswith(AUDIO_EXT))
    return [f for f in fs if "_UmoLcP5LR4" not in f]


def bucket(p):
    p = "/" + p
    return "lectures" if "/lectures/" in p else "hf" if "/hf/" in p else "egy"


def relp(p):
    for b in ("/lectures/", "/hf/", "/egy/"):
        if b in p:
            return p[p.index(b) + 1:]
    raise ValueError(p)


def hf_parquets(dsets=None):
    """Public Egyptian speech sets on Hugging Face (train files only), as (dataset, "p", index, url)."""
    import urllib.request
    out = []
    for d in ([{"ds": x} for x in dsets] if dsets else CFG.get("hf", [])):
        tree = json.load(urllib.request.urlopen(f"https://huggingface.co/api/datasets/{d['ds']}/tree/main/data?recursive=true"))
        fs = sorted(x["path"] for x in tree if x["path"].endswith(".parquet") and "test" not in x["path"].lower())
        out += [(d["ds"], "p", i, f"https://huggingface.co/datasets/{d['ds']}/resolve/main/{f}") for i, f in enumerate(fs)]
    return out


def hf_materialize(ds, sp, i, url, root, rows=None):
    """Write the parquet's clips as root/hf/<slug>/<split>_<i>/<row>.wav (only `rows` if given)."""
    import urllib.request, io, pyarrow.parquet as pq, soundfile as sf
    d = f"{root}/hf/{ds.replace('/', '__')}/{sp}_{i}"; os.makedirs(d, exist_ok=True)
    tmp = f"/tmp/hf_{os.getpid()}.parquet"
    for k in range(4):
        try:
            urllib.request.urlretrieve(url, tmp); break
        except Exception as e:
            print("hf retry", url, e, flush=True); time.sleep(20)
    else:
        return 0
    t = pq.read_table(tmp)
    col = [c for c in t.column_names if c == "audio"][0]
    n = 0
    for r, a in enumerate(t.column(col).to_pylist()):
        if rows is not None and r not in rows:
            continue
        try:
            y, sr = sf.read(io.BytesIO(a["bytes"]), dtype="float32", always_2d=True)
            sf.write(f"{d}/{r:06d}.wav", y.mean(1), sr); n += 1
        except Exception as e:
            print("hf skip", r, e)
    os.remove(tmp)
    return n


def load(p, sr, maxmin=None):
    import librosa
    y, _ = librosa.load(p, sr=sr, mono=True, duration=maxmin * 60 if maxmin else None)
    return y


def snr_db(seg):
    fr = seg[: len(seg) // 480 * 480].reshape(-1, 480)
    lv = np.sort(20 * np.log10(np.sqrt((fr * fr).mean(1)) + 1e-9))
    return float(np.median(lv) - np.mean(lv[: max(1, len(lv) // 10)]))


def asr(shard, n, root, out):
    from faster_whisper import WhisperModel
    m = WhisperModel(CFG.get("asr_model", "large-v3-turbo"), device="cpu", compute_type="int8", cpu_threads=4)
    only = CFG.get("only")                         # e.g. "lectures" / "hf": transcribe one bucket only
    if CFG.get("hf"):                                # each shard fetches its own share of the public parquet files
        for ds, sp, i, u in hf_parquets()[shard::n]:
            print("hf", ds, sp, i, hf_materialize(ds, sp, i, u, root), "clips", flush=True)
        hf_mine = {f"hf/{ds.replace('/', '__')}/{sp}_{i}/" for ds, sp, i, u in hf_parquets()[shard::n]}
    files = [f for f in audio_files(root) if not only or bucket(f) == only]
    files = [f for f in files if not any(f"/{d}/" in f for d in CFG.get("exclude_dirs", []))]   # already transcribed
    files = [f for f in files if any(h in f for h in hf_mine)] if only == "hf" else files[shard::n]
    LAT = re.compile(r"[A-Za-z]")
    relax = CFG.get("relax", {})                  # per-bucket thresholds, e.g. {"lectures": {"min_p":0.35,"mean_p":0.75,"snr":16}}
    fw = open(out[:-6] + ".words", "w")           # every word with time + confidence, for later re-filtering / word mining
    rel = relp
    print("shard", shard, "files", len(files), flush=True)
    with open(out, "w") as fo:
        for src in files:
            t0 = time.time()
            y16 = load(src, 16000, CFG.get("maxmin", 25))
            segs, _ = m.transcribe(y16, language="ar", vad_filter=True, vad_parameters={"min_silence_duration_ms": 300},
                                   word_timestamps=True, condition_on_previous_text=False, beam_size=1)
            words = [w for s in segs if s.no_speech_prob < 0.4 and s.compression_ratio < 2.4 for w in s.words]
            kept = 0
            th = {"min_p": 0.45, "mean_p": 0.80, "snr": 22, **relax.get(bucket(src), {})}
            fw.write(json.dumps({"src": rel(src), "w": [[round(w.start, 2), round(w.end, 2), w.word.strip(),
                                 round(w.probability, 3)] for w in words]}, ensure_ascii=False) + "\n"); fw.flush()

            def flush(cur):
                nonlocal kept
                if len(cur) < 4:
                    return
                a, b = max(0.0, cur[0].start - 0.08), cur[-1].end + 0.12
                if not 3.0 <= b - a <= 12.0:
                    return
                text = " ".join(w.word.strip() for w in cur).strip()
                pr = [w.probability for w in cur]
                if not AR.match(text) or min(pr) < th["min_p"] or float(np.mean(pr)) < th["mean_p"]:
                    return
                seg = y16[int(a * 16000): int(b * 16000)]
                s = snr_db(seg)
                if s < th["snr"] or np.abs(seg).max() > 0.99:
                    return
                kept += 1
                fo.write(json.dumps({"src": rel(src), "t0": round(a, 3), "t1": round(b, 3), "text": text,
                                     "q": round(float(np.mean(pr)) + s / 200, 4)}, ensure_ascii=False) + "\n")
            cur = []
            for w in words:
                if relax.get(bucket(src), {}).get("cut_latin") and LAT.search(w.word):
                    flush(cur); cur = []                  # drop just the English word, keep the Arabic on both sides
                    continue
                if cur and ((w.start - cur[-1].end >= 0.25 and cur[-1].end - cur[0].start >= 3.0) or w.end - cur[0].start > 12.0):
                    flush(cur); cur = []
                cur.append(w)
            flush(cur); fo.flush()
            print(f"{rel(src)}: {kept} spans, {time.time() - t0:.0f}s", flush=True)


TAKE = re.compile(r"^\[(\d+)\] take \d+: score=(\d+) ear=(\[.*?\]) sound=(\[.*?\]) .*?voice=(\S+)")
# unseen lines per speaker: Mohammed = the T002 story; Mariam = her held-out E lines (mtrain/eval.sh set)
EVAL_SET = {"P": [("FS-T002", "0,1,2,3,4,5,6,7,8,9")],
            "E": [("FS-B09", "0"), ("FS-A10", "2"), ("FS-A14", "0"), ("FS-A15", "5"), ("FS-B17", "0"), ("FS-B18", "0"),
                  ("FS-A19", "0,2"), ("FS-A20", "0,5"), ("FS-A21", "2"), ("FS-B21", "5")]}


def evaluate(model, d, priv, fsdir, spk, K):
    """Voice the speaker's unseen lines with `model` (the other speaker stays on its production model) through the
    production gate; count per-line best score, clean takes and voice drift."""
    M860, ME = "/tmp/m/merged860", "/tmp/m/mergedM3"
    env = dict(os.environ, FS_DEVICE="cpu", FS_THREADS="4", FS_VOICE_MODEL=model if spk == "P" else M860,
               FS_VOICE_MODEL_E=model if spk == "E" else ME, FS_SSL_REF="1", FS_NATIVE_DIR=f"{priv}/native",
               FS_NATIVE_PRIVATE=f"{priv}/priv/", PYTHONUNBUFFERED="1")
    t0, takes, logs, rc = time.time(), [], [], 0
    for code, lines in EVAL_SET[spk]:
        r = subprocess.run([sys.executable, "-I", "fs_gate_voice.py", code, str(K), f"{d}/{code}", lines], cwd=fsdir,
                           env=env, capture_output=True, text=True)
        rc |= r.returncode
        log = (r.stdout + r.stderr).replace("\r", "\n")
        logs += [l for l in log.splitlines() if "Loading weights" not in l and priv not in l]
        takes += [(code + ":" + m.group(1),) + m.groups()[1:] for m in map(TAKE.match, log.splitlines()) if m]
    open(d + ".log", "w").write("\n".join(logs))
    best = {}
    for ln, sc, ear, snd, voice in takes:
        if voice == "OK":
            best[ln] = min(best.get(ln, 99), int(sc))
    n = sum(len(l.split(",")) for _, l in EVAL_SET[spk])
    return {"min": round((time.time() - t0) / 60, 1), "lines": n, "takes": len(takes), "drift": sum(t[4] != "OK" for t in takes),
            "clean_takes": sum(int(t[1]) <= 2 and t[4] == "OK" and t[2] == "[]" for t in takes),
            "lines_clean": sum(b <= 2 for b in best.values()), "best": best,
            "mean_best": round((sum(best.values()) + 30 * (n - len(best))) / n, 2), "rc": rc}


def sh(cmd, **kw):
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def clip_f0(seg):
    """Median pitch (Hz) of the voiced, louder half of a 24 kHz clip."""
    import librosa
    y = librosa.resample(seg.astype(np.float32), orig_sr=SR, target_sr=8000)
    f0 = librosa.yin(y, fmin=60, fmax=400, sr=8000, frame_length=1024, hop_length=256)
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0][: len(f0)]
    f0 = f0[: len(rms)][rms >= np.median(rms)]
    f0 = f0[(f0 > 65) & (f0 < 390)]
    return float(np.median(f0)) if len(f0) else 0.0


_LEXMOD = []


def tts_form(text, i, fsdir):
    """Training text in the SAME form the voicer feeds at synthesis (fisabil_tts.build_input): known words get their
    lexicon tashkeel / first-mode spelling, with the Egyptian consonants (ق -> ء ...). Mixed with plain text
    (the voicer re-rolls bare spellings too), so the LoRA learns the Egyptian sound of exactly what it will read."""
    if not CFG.get("tts_form") or not fsdir:
        return text
    if not _LEXMOD:
        sys.path.insert(0, fsdir)
        import eg_lexicon as E, fisabil_masri as MS
        _LEXMOD.extend([E, MS])
    E, MS = _LEXMOD
    har = re.compile(r"[\u064b-\u0652\u0670]")
    v = i % 4                                        # 0,1: tashkeel  2: tashkeel + masri consonants  3: plain
    if v == 3:
        return text

    def key(w):
        for c in (w, w[:-1] + "ة" if w.endswith("ه") else w, w.replace("أ", "ا"), "أ" + w[1:] if w[:1] == "ا" else w):
            if c in E.LEX:
                return c

    def one(m):
        w = m.group(0); k = key(har.sub("", w))
        if not k or k in E.AMBIG or har.sub("", w) in E.AMBIG:
            return w                                 # unknown, or a look-alike word whose reading the audio decides
        mode = E.FIRST_MODE.get(k, "diac")
        out = (har.sub("", w) if mode == "bare" else
               E.ALTS[k][int(mode[3:]) % len(E.ALTS[k])] if mode.startswith("alt") and E.ALTS.get(k) else E.LEX[k][0])
        return MS.masri_consonants(out) if v == 2 else out
    return re.sub(r"[\u0621-\u064a\u064b-\u0652\u0670]+", one, text)


def make_clips(root, asr_dir, S, save, W, shard=0, n=1, fsdir=None):
    """Pick the best spans (same choice in every shard), cut this shard's clips: W/r7.jsonl + W/r7b.jsonl (boosted)."""
    import soundfile as sf
    os.makedirs(W, exist_ok=True)
    by_rel = {relp(p): p for p in audio_files(root)}
    ab = CFG.get("asr_buckets")                     # {"<asr run id>": ["egy"], ...}: which buckets to take from which run
    rows = []
    for f in glob.glob(f"{asr_dir}/**/*.jsonl", recursive=True):
        run = os.path.relpath(f, asr_dir).split(os.sep)[0]
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                if not ab or r["src"].split("/")[0] in ab.get(run, []):
                    rows.append(r)
    keep, S["found_h"], S["used_h"] = [], {}, {}
    for b in ("lectures", "egy", "hf"):
        rb = sorted([r for r in rows if r["src"].startswith(b + "/")], key=lambda r: -r["q"])
        S["found_h"][b] = round(sum(r["t1"] - r["t0"] for r in rb) / 3600, 2)
        tot, cap = 0.0, float(CFG.get({"lectures": "cap_lect", "egy": "cap_egy", "hf": "cap_hf"}[b], 2)) * 3600
        for r in rb:
            if tot >= cap:
                break
            keep.append(r); tot += r["t1"] - r["t0"]
        S["used_h"][b] = round(tot / 3600, 2)
    norm = lambda t: re.sub(r"[\u064b-\u0652]", "", t).translate(str.maketrans("أإآةى", "اااهي"))
    BW = [norm(w) for w in CFG.get("boost_words", [])]
    boosted = lambda t: bool(BW) and any(b in norm(t).split() or any(x.endswith(b) for x in norm(t).split() if len(b) > 3) for b in BW)
    if BW:                                           # every clean span with a failing word, even past the caps
        have = {(r["src"], r["t0"]) for r in keep}
        extra = [r for r in sorted(rows, key=lambda r: -r["q"]) if (r["src"], r["t0"]) not in have and boosted(r["text"])]
        tot, cap = 0.0, float(CFG.get("cap_boost", 3)) * 3600
        for r in extra:
            if tot >= cap:
                break
            keep.append(r); tot += r["t1"] - r["t0"]
        S["used_h"]["boost_extra"] = round(tot / 3600, 2)
    print("found", S["found_h"], "used", S["used_h"], flush=True); save()
    if sum(S["used_h"].values()) < 0.3:
        S["error"] = "too little clean speech"; save(); sys.exit(7)
    keep = sorted(keep, key=lambda r: (r["src"], r["t0"]))[shard::n]
    need = {}                                        # public HF clips: fetch only the parquet rows that were kept
    for r in keep:
        if r["src"].startswith("hf/"):
            _, slug, part, fn = r["src"].split("/")
            need.setdefault((slug, part), set()).add(int(fn[:-4]))
    if need:
        urls = {(ds.replace("/", "__"), f"{sp}_{i}"): (ds, sp, i, u)
                for ds, sp, i, u in hf_parquets(sorted({k[0].replace("__", "/", 1) for k in need}))}
        for key, rs in need.items():
            hf_materialize(*urls[key], root, rows=rs)
        by_rel = {relp(p): p for p in audio_files(root)}
    clips = f"{W}/clips"; os.makedirs(clips, exist_ok=True)
    cache = {}
    nb = nskip = 0
    f0r = CFG.get("f0_range")                        # e.g. [70, 155] for Mohammed, [175, 330] for Mariam
    with open(f"{W}/r7.jsonl", "w") as f, open(f"{W}/r7b.jsonl", "w") as fb:
        for i, r in enumerate(keep):
            if r["src"] not in cache:
                cache.clear(); cache[r["src"]] = load(by_rel[r["src"]], SR, CFG.get("maxmin", 25))
            seg = cache[r["src"]][int(r["t0"] * SR): int(r["t1"] * SR)]
            if f0r:                                  # moaz Dec 16: never mix male and female sound -> each voice
                f0 = clip_f0(seg)                    # trains only on speakers of its own gender (median pitch)
                if not f0r[0] <= f0 <= f0r[1]:
                    nskip += 1
                    continue
            p = f"{clips}/c{shard:02d}_{i:06d}.wav"
            sf.write(p, seg / max(1e-3, float(np.abs(seg).max())) * 0.9, SR)
            bo = boosted(r["text"])         # a native saying a word the voice gets wrong -> own manifest, repeated
            nb += bo
            (fb if bo else f).write(json.dumps({"id": f"r7_{shard:02d}_{i:06d}", "audio_path": p, "text": tts_form(r["text"], i, fsdir),
                                                "language_id": "arz"}, ensure_ascii=False) + "\n")
    cache.clear(); S["boosted_clips"] = nb; S["pitch_skipped"] = nskip; S["clips"] = len(keep) - nskip
    save(); print("boosted clips", nb, "skipped by pitch", nskip, "of", len(keep), flush=True)
    return clips


def tokens(W, tag):
    """OmniVoice audio tokens for W/<tag>.jsonl -> W/tok_<tag>/ ; returns its data.lst (None if the list is empty)."""
    if not os.path.getsize(f"{W}/{tag}.jsonl"):
        return None
    x = sh([sys.executable, "-m", "omnivoice.scripts.extract_audio_tokens", "--input_jsonl", f"{W}/{tag}.jsonl",
            "--tar_output_pattern", f"{W}/tok_{tag}/audios/shard-%06d.tar", "--jsonl_output_pattern", f"{W}/tok_{tag}/txts/shard-%06d.jsonl"])
    lst = glob.glob(f"{W}/tok_{tag}/**/data.lst", recursive=True)
    if x.returncode or not lst:
        raise RuntimeError("tokens: " + (x.stdout + x.stderr)[-1500:])
    return lst[0]


def prep(shard, n, root, asr_dir, fsdir=None):
    """One parallel token shard (the data is too big for one 6 h job): /tmp/r7tok/p<shard>/tok_r7{,b}/."""
    W = f"/tmp/r7tok/p{shard:02d}"; S = {"shard": shard}
    os.makedirs(W, exist_ok=True)
    save = lambda: json.dump(S, open(f"{W}/prep.json", "w"), ensure_ascii=False, indent=1)
    t0 = time.time(); clips = make_clips(root, asr_dir, S, save, W, shard, n, fsdir)
    for tag in ("r7", "r7b"):
        S[tag] = tokens(W, tag)
    shutil.rmtree(clips, ignore_errors=True)
    S["min"] = round((time.time() - t0) / 60, 1); save(); print(S, flush=True)


def train(root, asr_dir, priv, fsdir):
    OUT = os.environ.get("R7_OUT", "/tmp/r7out"); W = "/tmp/r7"; os.makedirs(OUT, exist_ok=True); os.makedirs(W, exist_ok=True)
    S = {"started": time.time(), "cfg": CFG}
    save = lambda: json.dump(S, open(f"{OUT}/r7_summary.json", "w"), ensure_ascii=False, indent=1)
    t0 = time.time()
    if os.environ.get("R7_TOK_DIR"):               # tokens made by the parallel prep jobs
        T = os.environ["R7_TOK_DIR"]
        main = sorted(glob.glob(f"{T}/p*/tok_r7/**/data.lst", recursive=True))
        boost = sorted(glob.glob(f"{T}/p*/tok_r7b/**/data.lst", recursive=True))
        for f in sorted(glob.glob(f"{T}/p*/prep.json")):
            pj = json.load(open(f)); S["boosted_clips"] = S.get("boosted_clips", 0) + pj.get("boosted_clips", 0)
            S["pitch_skipped"] = S.get("pitch_skipped", 0) + pj.get("pitch_skipped", 0); S["clips"] = S.get("clips", 0) + pj.get("clips", 0)
            S["found_h"], S["used_h"] = pj.get("found_h"), pj.get("used_h")
        S["prep_shards"] = len(main)
    else:
        clips = make_clips(root, asr_dir, S, save, W, fsdir=fsdir)
        try:
            main, boost = [tokens(W, "r7")], [x for x in [tokens(W, "r7b")] if x]
        except RuntimeError as e:
            S["error"] = str(e); save(); sys.exit(8)
        shutil.rmtree(clips, ignore_errors=True)
    S["tok_min"] = round((time.time() - t0) / 60, 1); save()
    if not main or None in main:
        S["error"] = "no tokens"; save(); sys.exit(8)
    BOOST_X = int(CFG.get("boost_x", 1))
    M860, ME = "/tmp/m/merged860", "/tmp/m/mergedM3"
    SPK = os.environ.get("R7_SPEAKER", "P")          # P = Mohammed (from merged860), E = Mariam (from mergedM3)
    BASE = M860 if SPK == "P" else ME
    S["speaker"] = SPK
    A, B = int(CFG.get("steps_a", 300)), int(CFG.get("steps_b", 600))
    tr_sets = [{"language_id": "arz", "manifest_path": main, "repeat": 1}]
    if boost:
        tr_sets.append({"language_id": "arz", "manifest_path": boost, "repeat": BOOST_X})
    json.dump({"train": tr_sets, "dev": [{"language_id": "arz", "manifest_path": main[:1], "repeat": 1}]},
              open(f"{W}/data.json", "w"))
    json.dump({"init_from_checkpoint": BASE, "use_lora": True, "lora_r": 16, "lora_alpha": 32,
               "learning_rate": float(CFG.get("lr", 3e-5)), "steps": B, "warmup_type": "steps", "warmup_steps": 10,
               "batch_tokens": 1000, "max_batch_size": 4, "gradient_accumulation_steps": 1, "num_workers": 1,
               "mixed_precision": "no", "allow_tf32": False, "attn_implementation": "sdpa", "max_sample_tokens": 450,
               "min_sample_tokens": 20, "logging_steps": 10, "eval_steps": 100000, "save_steps": A,
               "keep_last_n_checkpoints": 3, "language_ratio": 1.0, "instruct_ratio": 0.0, "use_pinyin_ratio": 0.0},
              open(f"{W}/train.json", "w"))
    t0 = time.time()
    tr = sh([sys.executable, "-m", "omnivoice.cli.train", "--train_config", f"{W}/train.json", "--data_config",
             f"{W}/data.json", "--output_dir", f"{W}/out"])
    S["train_min"] = round((time.time() - t0) / 60, 1)
    S["train_tail"] = [l for l in (tr.stdout + tr.stderr).replace("\r", "\n").splitlines() if "loss" in l][-3:]
    ck = {"r7a": f"{W}/out/checkpoint-{A}", "r7b": f"{W}/out/checkpoint-{B}"}
    if tr.returncode or not all(os.path.exists(c) for c in ck.values()):
        S["error"] = "train: " + (tr.stdout + tr.stderr)[-2000:]; save(); sys.exit(9)
    with tarfile.open(f"{OUT}/r7_adapters.tar", "w") as tf:
        for tag, c in ck.items():
            for a in glob.glob(f"{c}/adapter_*"):
                tf.add(a, arcname=f"voice_lora/{tag}/{os.path.basename(a)}")
    save()
    if os.environ.get("R7_TRAIN_ONLY"):            # eval runs as separate resumable jobs (evalone)
        S["ended"] = time.time(); save(); return
    K = str(CFG.get("k", 6))
    for tag in ("r7b", "r7a"):
        mdir = f"/tmp/m/merged_{tag}"
        m = sh([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", BASE, "--lora_adapter", ck[tag], "--output_dir", mdir])
        if m.returncode:
            S["error"] = f"merge {tag}: " + (m.stdout + m.stderr)[-1500:]; save(); sys.exit(6)
        shutil.copytree(f"{M860}/reference_speakers", f"{mdir}/reference_speakers", dirs_exist_ok=True)
        S.setdefault("eval", {})[tag] = evaluate(mdir, f"{W}/eval/{tag}", priv, fsdir, SPK, K)
        print("EVAL", tag, S["eval"][tag], flush=True); save()
        shutil.rmtree(mdir, ignore_errors=True)
    with tarfile.open(f"{OUT}/r7_eval_takes.tar.gz", "w:gz") as tf:
        for tag in ("r7a", "r7b"):
            for p in sorted(glob.glob(f"{W}/eval/{tag}/**/L??.wav", recursive=True) + glob.glob(f"{W}/eval/{tag}/**/L??.json", recursive=True)) + [f"{W}/eval/{tag}.log"]:
                if os.path.exists(p):
                    tf.add(p, arcname=os.path.relpath(p, f"{W}/eval"))
    S["ended"] = time.time(); save()


if __name__ == "__main__":
    if sys.argv[1] == "evalone":                  # evalone TAG ADAPTER_DIR PRIV FSDIR OUT.json: merge one checkpoint, gate-test it
        tag, ad, priv, fsdir, out = sys.argv[2:7]
        spk = os.environ.get("R7_SPEAKER", "P")
        if tag.endswith("m") and not os.path.exists(ad):   # r7m = weight average of the A and B checkpoints
            from safetensors.torch import load_file, save_file
            root = os.path.dirname(ad); a, b = f"{root}/{tag[:-1]}a", f"{root}/{tag[:-1]}b"
            os.makedirs(ad, exist_ok=True); shutil.copy(f"{a}/adapter_config.json", ad)
            ta, tb = load_file(f"{a}/adapter_model.safetensors"), load_file(f"{b}/adapter_model.safetensors")
            save_file({k: (ta[k].float() + tb[k].float()).div(2).to(ta[k].dtype) for k in ta}, f"{ad}/adapter_model.safetensors")
            print("averaged", a, b)
        base = "/tmp/m/merged860" if spk == "P" else "/tmp/m/mergedM3"
        mdir = f"/tmp/m/merged_{tag}"
        m = sh([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", base, "--lora_adapter", ad, "--output_dir", mdir])
        if m.returncode:
            print((m.stdout + m.stderr)[-1500:]); sys.exit(6)
        shutil.copytree("/tmp/m/merged860/reference_speakers", f"{mdir}/reference_speakers", dirs_exist_ok=True)
        res = evaluate(mdir, f"/tmp/r7eval/{tag}", priv, fsdir, spk, CFG.get("k", 6))
        res["speaker"] = spk; json.dump(res, open(out, "w"), indent=1); print("EVAL", tag, res)
        with tarfile.open(out.replace(".json", "_takes.tar.gz"), "w:gz") as tf:
            for q in sorted(glob.glob(f"/tmp/r7eval/{tag}/**/L??.wav", recursive=True) + glob.glob(f"/tmp/r7eval/{tag}/**/L??.json", recursive=True)) + [f"/tmp/r7eval/{tag}.log"]:
                if os.path.exists(q):
                    tf.add(q, arcname=os.path.relpath(q, "/tmp/r7eval"))
    elif sys.argv[1] == "evalbase":                 # baseline: the production model of speaker argv[2]
        spk, priv, fsdir, out = sys.argv[2:6]
        res = evaluate("/tmp/m/merged860" if spk == "P" else "/tmp/m/mergedM3", "/tmp/r7base", priv, fsdir, spk,
                       CFG.get("k", 6))
        json.dump(res, open(out, "w"), indent=1); print("BASE", res)
    elif sys.argv[1] == "prep":                     # prep SHARD N AUDIO ASR_DIR
        prep(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6] if len(sys.argv) > 6 else None)
    elif sys.argv[1] == "asr":
        asr(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5])
    else:
        train(*sys.argv[2:6])
