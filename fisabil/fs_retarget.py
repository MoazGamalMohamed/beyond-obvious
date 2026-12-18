"""Point an approved take at a REWORDED line, so the new words can be spliced in by fs_swap.py (word mode) instead of
re-voicing the whole line (a whole-line re-voice of a long line rarely comes out with every word clean):

    python -I fs_retarget.py TAKEDIR LINE "OLD WORDS" "NEW WORDS" "NEW LINE TEXT"

OLD WORDS = the adjacent words of the take that the reword replaces (as written in its json word list), NEW WORDS = the
words that replace them (as in the new script line). Only L??.json changes: its text becomes NEW LINE TEXT and the
old words' entries become the new words, sharing the old words' time span (the audio still says the old words until
fs_swap replaces exactly that span with a donor's new words; its join checks run as for any swap). The step is
recorded under "retarget" in the json.   Example (T005 L9, «غَرَّقِت» -> «اكتسحت», donor = T006 L3's «اكتسحت»):
    python -I fs_retarget.py gpu_takes_d16/FS-T005 9 "غَرَّقِت" "اكتسحت" "تابعنا ... اكتسحت حي كامل."
then a swap job {"code": "FS-T005", "base": "gpu_takes_d16/FS-T005", "line": 9, "words": "اكتسحت",
                 "donor": "gpu_takes_d16/FS-T006/L03"}.
"""
import sys, os, json, re

D = lambda s: re.sub(r"[\u064B-\u0652\u0670\u0640]", "", s)          # drop harakat / tatweel for matching
P = lambda s: re.sub(r"[،,.:؟?!…\"«»]+$", "", s)                         # trailing punctuation


def main(d, line, old, new, text):
    f = os.path.join(d, "L%02d.json" % int(line)); j = json.load(open(f, encoding="utf-8"))
    ow, nw = old.split(), new.split()
    ws = [D(P(w[0])) for w in j["words"]]; ob = [D(P(w)) for w in ow]
    for i in range(len(ws) - len(ob) + 1):
        if ws[i:i + len(ob)] == ob:
            break
    else:
        raise SystemExit("old words %s not found in %s" % (ow, [w[0] for w in j["words"]]))
    span = j["words"][i:i + len(ob)]; t0, t1 = span[0][1], span[-1][2]
    # the listener's word stamps often start early (inside the pause or the previous word's tail): when a pause of
    # >= 30 ms begins within 60 ms before / 300 ms after the stamp, the first new word starts in the MIDDLE of that
    # pause, so fs_swap's cut lands in the silence (T004 L9: stamp 2.51 s, «وبكرة» tail to 2.55, pause to 2.68)
    try:
        import numpy as np, soundfile as sf
        a, sr = sf.read(f[:-5] + ".wav")
        if a.ndim > 1: a = a.mean(1)
        n = int(0.005 * sr); q = lambda c: np.sqrt(np.mean(a[int(c * sr):int(c * sr) + n] ** 2)) < 0.004
        st = next((c for c in np.arange(max(0, t0 - 0.06), t0 + 0.30, 0.005) if q(c)), None)
        if st is not None:
            e = st
            while e < len(a) / sr and q(e): e += 0.005
            if e - st >= 0.03 and st + (e - st) / 2 < t1:
                print("first new word moved from %.3f to the middle of the pause %.3f-%.3f" % (t0, st, e))
                t0 = round(st + (e - st) / 2, 3)
    except Exception as ex:
        print("note: pause not checked:", ex)
    tail = re.search(r"[،,.:؟?!…]+$", span[-1][0]); tail = tail.group(0) if tail else ""
    step = (t1 - t0) / len(nw)
    rep = [[w + (tail if k == len(nw) - 1 else ""), round(t0 + k * step, 3), round(t0 + (k + 1) * step, 3)]
           for k, w in enumerate(nw)]
    j.setdefault("retarget", []).append({"old_text": j["text"], "old": ow, "new": nw})
    j["words"] = j["words"][:i] + rep + j["words"][i + len(ob):]
    j["text"] = text
    # the replaced words are gone from the line: their listener / sound flags must not hold the new take (A22 L4 Dec 18:
    # «القضبان» -> «السكة» spliced clean, but the install gate still read "not heard: القضبان" from the old flags)
    _b = lambda w: re.sub(r"[\u064B-\u0652\u0640]", "", w).strip("؟!.،…")
    _gone = {_b(x) for x in ow} - {_b(x) for x in nw}
    j["ear_bad"] = [x for x in j.get("ear_bad", []) if _b(str(x)) not in _gone]
    j["sound"] = [x for x in j.get("sound", []) if _b(str(x[0])) not in _gone]
    json.dump(j, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("L%02d retargeted: %s -> %s (%.2f-%.2f s)" % (int(line), " ".join(ow), " ".join(nw), t0, t1))


if __name__ == "__main__":
    main(*sys.argv[1:6])
