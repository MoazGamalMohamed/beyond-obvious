# -*- coding: utf-8 -*-
"""Sweep FINISHED takes against moaz's family rules without audio (moaz Dec 17 17:52Z: "don't repeat mistakes"):
each take JSON keeps the phones the gate heard, so the rules of fs_word_rules (hundreds damma, بدو, موجة, غرّق,
ماراثون) and the construct -it of the hundreds are re-judged on them, and a script line whose wording changed since
the take (e.g. the و after the hundreds) is reported as TEXT (whole line to re-voice: swap job words "*").
  python -I fs_rule_sweep.py DIR [--jobs OUT.json]     DIR = gpu_takes_d16 (or any folder of FS-XXX take dirs)"""
import sys, os, json, glob, re, types
sys.modules["cairo"] = types.ModuleType("cairo")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fisabil_tts as FT, fs_gate, fs_word_rules as WR, importlib.util
def script(code):
    """spoken lines of eps/FS_XXX.py, read with ast (no import: A/B episodes import the cartoon engine)"""
    import ast
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "eps", code.replace("-", "_") + ".py")
    for node in ast.walk(ast.parse(open(f).read())):
        if isinstance(node, ast.keyword) and node.arg == "lines":
            v = node.value; elts = v.elts if isinstance(v, (ast.List, ast.Tuple)) else v.args if isinstance(v, ast.Call) else []
            return [ast.literal_eval(e.elts[1]) for e in elts if isinstance(e, ast.Tuple) and len(e.elts) >= 2]
    raise ValueError("no lines")
out = []
for d in sorted(glob.glob(sys.argv[1] + "/FS-*")):
    code = os.path.basename(d)
    try: lines = script(code)
    except Exception as e: continue
    for jf in sorted(glob.glob(d + "/L??.json")):
        L = int(jf[-7:-5]); j = json.load(open(jf))
        if L >= len(lines): continue
        new = lines[L].replace(":", "،"); old = (j.get("text") or "").replace(":", "،")
        if FT.bare(new) != FT.bare(old):
            out.append((code, L, "TEXT", "")); continue
        try: toks, tg, cons, brk = FT.line_targets(new)
        except Exception as e: out.append((code, L, "LEX", str(e))); continue
        per, _ = fs_gate.split_words(tg, (j.get("phones") or "").split())
        for k, t in enumerate(toks):
            if k >= len(per): break
            for p in WR.check(t, tg[k], per[k], k in brk): out.append((code, L, FT.bare(t), p + " | " + " ".join(per[k])))
            if FT.bare(tg[k]).endswith("ت") and (k in cons or (FT.bare(tg[k]).endswith("ميت") and (WR.HUND.match(FT.bare(t)) or FT.bare(t) in ("مية", "بمية", "ومية")))) and per[k] and "t" not in per[k] and "T" not in per[k]:
                out.append((code, L, FT.bare(t), "construct t missing | " + " ".join(per[k])))
for o in out: print(*o)
print(len(out), "findings", file=sys.stderr)
if "--jobs" in sys.argv:
    jobs, seen = [], set()
    for code, L, w, why in out:
        if w == "LEX": continue
        key = (code, L, "*" if w == "TEXT" else w)
        if key in seen or (code, L, "*") in seen: continue
        seen.add(key)
        jobs.append({"code": code, "base": os.path.join(os.path.basename(os.path.normpath(sys.argv[1])), code), "line": L,
                     "words": "*" if w == "TEXT" else w, "k": 8 if w == "TEXT" else 12, "strict_pace": w == "TEXT",
                     "why": "script line changed since the take" if w == "TEXT" else why})
    json.dump({"jobs": jobs, "shards": min(18, len({(j["base"], j["line"]) for j in jobs}) or 1)},
              open(sys.argv[sys.argv.index("--jobs") + 1], "w"), ensure_ascii=False, indent=1)
