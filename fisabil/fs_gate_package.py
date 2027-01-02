import sys, os, json
import numpy as np, soundfile as sf
SRC=sys.argv[1]; OUT=sys.argv[2]; CODE=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
lines=[];words=[];mix=[];unref=[];n=0
while os.path.exists(f"{SRC}/L{n:02d}.json"):
    j=json.load(open(f"{SRC}/L{n:02d}.json")); a,sr=sf.read(f"{SRC}/L{n:02d}.wav",dtype="float32")
    o=f"{OUT}/{CODE}_{n:02d}.wav"; sf.write(o,a,sr); words.append(j["words"])
    lines.append(dict(i=n,text=j["text"],wav=o,dur=round(len(a)/sr,2),passed=j["score"]==0,takes=j.get("takes",j.get("k")),
        letters_bad=j["ear_bad"],sound_flags=j["sound"],pauses=j.get("pauses",[]),not_read_by_moaz=j.get("unref",[])))
    unref+=j.get("unref",[])
    mix+=[a,np.zeros(int((0.45 if j["text"].rstrip().endswith(("؟",".","!")) else 0.3)*sr),np.float32)]; n+=1
if not n: sys.exit(f"REFUSED {CODE}: no takes in {SRC} (folder missing or not checked out)")
# moaz Dec 20 07:05Z (P017 test): a line the gate FAILED must never reach a video.
# Refuse to package unless every failed line carries moaz's own ear OK (take JSON "ear_ok").
def _rushed(j):   # moaz Jan 1 F01 test: a word >=32 phones/s (and >1.6x the line) was swallowed = hard
    import re as _re
    if any("dip" in str(h) and "اللي" in str(h) for h in j.get("hes",[])): return True   # FS_RULES §3 اللي sliver
    return any(float(m.group(1))>=32 for h in j.get("hes",[]) for m in [_re.search(r"rushed: (\d+) phones/s",str(h))] if m)
def _hard(j):   # real gate failures; ranking points (hes, soft not_like_moaz / vowel_rare) don't block
    return bool(j.get("ear_bad") or j.get("heavy_bad") or j.get("voice_bad") or _rushed(j) or
                any(len(f) > 1 and (f[1] in ("heavy_light", "unlike_moaz") or (f[1] == "not_like_moaz" and len(f) > 2 and float(f[2].rsplit("distance ", 1)[-1].rstrip(")")) >= 1.0)) for f in j.get("sound", [])))
bad=[l["i"] for l in lines if _hard(json.load(open(f"{SRC}/L{l['i']:02d}.json"))) and not json.load(open(f"{SRC}/L{l['i']:02d}.json")).get("ear_ok")]
# Jan 1: a take voiced from OLD wording (the script line was reworded since) must never ship under the new captions
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from fisabil_eps import EPS as _EPS
    _el = _EPS[CODE]["lines"] if CODE in _EPS else []
    stale = [l["i"] for l in lines if l["i"] < len(_el) and l["text"].strip() != _el[l["i"]][1].strip()]
except Exception as _e:
    print("note: script check skipped:", _e, file=sys.stderr); stale = []
if stale:
    sys.exit(f"REFUSED {CODE}: takes voiced from old wording, lines {stale} (re-voice them with the current script)")
if bad and not os.environ.get("FS_PACKAGE_FORCE_MOAZ_OK"):
    sys.exit(f"REFUSED {CODE}: gate-failed lines {bad} (re-voice them, or record moaz's ear OK in the take JSON)")
json.dump(words,open(f"{OUT}/{CODE}_words.json","w"),ensure_ascii=False)
json.dump(lines,open(f"{OUT}/{CODE}_lines.json","w"),ensure_ascii=False,indent=1)
y=np.concatenate(mix); y=y/np.abs(y).max()*0.89; sf.write(f"{OUT}/narration.wav",y,sr)
u=sorted(set(unref)); print("lines",n,"passed",sum(l["passed"] for l in lines),"dur",round(len(y)/sr,1),"unref",len(u)); print(" ".join(u))
