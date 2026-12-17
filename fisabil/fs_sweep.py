# -*- coding: utf-8 -*-
"""Find every word in finished takes that must be swapped, and write them as swap jobs (fs_swap_jobs / fisabil_swap.yml).

moaz Dec 17: "these type of errors keep occurring again and again ... generalize these rules for future work" and
"only resolve these in this video without missing something else". A finished take can be wrong in two ways:

  DRIFT  the rules changed after it was voiced: the word's verified target (LEX + ctx_spell + construct -it), its
         FIRST_MODE or its ALTS differ between the rules the take was voiced with (--old SHA) and the rules now.
         The word was voiced in a spelling moaz has since corrected -> swap it, and only it.
  HARD   the gate's own HARD sound flag is still on the take (heavy/light, qaf, geem): the best of K takes still
         failed that word -> swap it with more donors.

Every other word is left alone (only change what is wrong).

  python -I fs_sweep.py --dir gpu_takes_d16 --old SHA [--ref origin/BRANCH] [--codes FS-A16,...] [--out swap_jobs.json]

Reads the takes from the branch tip (works outside the sparse checkout) and the old rules from SHA, both with git.
Analysis only: heavy audio modules are stubbed (nothing is voiced here).
"""
import argparse, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
HARD = ("heavy_light", "light_heavy", "qaf_hard", "qaf_soft", "geem")

DUMP = r'''
import sys, types, json, importlib.abc, importlib.machinery
HEAVY = {"torchaudio","torch","transformers","soundfile","librosa","parselmouth","faster_whisper","pyloudnorm","soxr",
         "huggingface_hub","scipy","sklearn","ctranslate2","omnivoice","peft","pydub","camel_tools","numba","voicetut_tts",
         "cairo","PIL","cv2","moviepy","matplotlib","imageio","skimage"}
class Stub(types.ModuleType):
    __path__ = []
    def __getattr__(self, k):
        if k.startswith("__"): raise AttributeError(k)
        return Stub(self.__name__ + "." + k)
    def __call__(self, *a, **k): return Stub("x")
class F(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path, target=None):
        if name.split(".")[0] in HEAVY: return importlib.machinery.ModuleSpec(name, self)
    def create_module(self, spec): return Stub(spec.name)
    def exec_module(self, m): pass
sys.meta_path.insert(0, F())
src, codes = sys.argv[1], sys.argv[2].split(",")
sys.path.insert(0, src)
import os; os.chdir(src)
from fisabil_eps import EPS
import fisabil_tts as T, eg_lexicon as EL
out = {}
for c in codes:
    if c not in EPS: continue
    rows = []
    for who, text, _ in EPS[c]["lines"]:
        btext = text.replace(":", "،")
        raw = T.TOK.findall(btext)
        try:
            toks, tg, cons, _b = T.line_targets(btext)
        except Exception as e:
            rows.append({"raw": raw, "sig": None, "tg": None}); continue
        sig = []
        for t, g in zip(toks, tg):
            k = T.lex_key(t)
            sig.append([g, EL.FIRST_MODE.get(k), list(EL.ALTS.get(k, []) or [])])
        rows.append({"raw": raw, "sig": sig, "tg": tg})
    out[c] = rows
json.dump(out, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False)   # stdout may carry import chatter
'''


def git(*a, cwd=HERE):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, check=True).stdout


def dump(src, codes):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(DUMP)
    res = f.name + ".json"
    r = subprocess.run([sys.executable, "-I", f.name, src, ",".join(codes), res], capture_output=True, text=True)
    os.unlink(f.name)
    if r.returncode:
        sys.exit("target dump failed in " + src + ":\n" + r.stderr[-3000:])
    out = json.load(open(res, encoding="utf-8")); os.unlink(res)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)                 # takes dir under fisabil/, e.g. gpu_takes_d16
    ap.add_argument("--old", required=True)                 # commit whose rules the takes were voiced with
    ap.add_argument("--ref", default="FETCH_HEAD")          # where the finished takes live
    ap.add_argument("--codes", default="")
    ap.add_argument("--out", default="")
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--k_hard", type=int, default=8)
    a = ap.parse_args()

    names = git("ls-tree", "--full-tree", "--name-only", f"{a.ref}:fisabil/{a.dir}").decode().split()
    done = sorted(n for n in names if not n.endswith(".log")
                  and subprocess.run(["git", "cat-file", "-e", f"{a.ref}:fisabil/{a.dir}/{n}/FIXED"], cwd=HERE).returncode == 0)
    if a.codes:
        done = [c for c in done if c in a.codes.split(",")]

    old = tempfile.mkdtemp(prefix="fs_old_rules_")
    # the old rules = fisabil/ code + small data at the old commit (pathspecs are cwd-relative; no audio fetched)
    tar = git("archive", a.old, "--", ":(glob)*.py", ":(glob)*.json", ":(glob)eps/*.py", ":(glob)native/*.json")
    subprocess.run(["tar", "-x", "-C", old], input=tar, check=True)
    new_t, old_t = dump(HERE, done), dump(old, done)

    jobs, report = [], []
    for c in done:
        base = f"{a.dir}/{c}"
        for i, row in enumerate(new_t.get(c, [])):
            orow = (old_t.get(c) or [None] * (i + 1))[i] if i < len(old_t.get(c, [])) else None
            want = {}                                          # script-token index -> reason
            if orow and orow["sig"] and row["sig"] and len(orow["sig"]) == len(row["sig"]):
                for j, (o, n) in enumerate(zip(orow["sig"], row["sig"])):
                    if o != n:
                        want[j] = f"drift {o[0]}->{n[0]}"
            try:
                tj = json.loads(git("show", f"{a.ref}:fisabil/{base}/L{i:02d}.json"))
            except subprocess.CalledProcessError:
                continue
            import hashlib
            rp = os.path.join("reuse", hashlib.md5(tj.get("text", "").encode()).hexdigest())
            if c.startswith("FS-P") and os.path.exists(os.path.join(HERE, rp + ".json")):
                if not tj.get("reused_from"):      # identical sentence with an approved take: use it whole
                    report.append(f"{c} L{i:02d} [whole line] -> approved take {rp}")
                    jobs.append({"code": c, "base": base, "line": i, "words": "", "reuse": rp, "why": "approved take"})
                continue
            # words already swapped in from a clean donor no longer carry the take's old flags
            fixed = {w for sw in tj.get("swaps", []) if sw.get("donor_flags", 0) in (0, None) for w in sw.get("words", [])}
            # Dec 17: a heavy/light flag of the phone listener that the vowel measure (F2) does not confirm, and that came
            # back on clean donors from other takes, is listener noise: recorded in the take as f2_cleared, never re-swapped
            fixed |= {x["word"] for x in tj.get("f2_cleared", [])}
            for w, kind, msg in tj.get("sound", []):
                if kind not in HARD:
                    continue
                hit = [j for j, g in enumerate(row["tg"] or []) if g == w and row["raw"][j] not in fixed]
                if not hit and any(g == w for g in (row["tg"] or [])):
                    continue
                if not hit:
                    report.append(f"{c} L{i:02d} HARD {w} ({kind}) not found in targets"); continue
                for j in hit:
                    want.setdefault(j, f"hard {kind} {msg}")
            for j in sorted(want):
                word = row["raw"][j]
                if want[j].startswith("drift") and word in fixed:    # already swapped from a donor voiced with the new rules
                    continue
                report.append(f"{c} L{i:02d} [{word}] {want[j]}")
                jobs.append({"code": c, "base": base, "line": i, "words": word,
                             "k": a.k_hard if want[j].startswith("hard") else a.k, "why": want[j]})
    print("\n".join(report) or "nothing to swap")
    print(f"{len(jobs)} swaps in {len({(j['code'], j['line']) for j in jobs})} lines of {len({j['code'] for j in jobs})} episodes "
          f"({len(done)} finished episodes checked)")
    if a.out:
        json.dump({"_comment": f"fs_sweep --dir {a.dir} --old {a.old}: rule drift + remaining HARD flags",
                   "jobs": jobs}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
