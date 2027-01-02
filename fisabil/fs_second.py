"""Second opinion for the one word rule that a single listener cannot carry: "ة said as -t" (Jan 2 2027).

fs_word_rules reads the Arabic phone listener (fs_gate.hear_t, called S here). S was trained on fully vowelled formal
Arabic and writes its grammar where the sound is unclear: it ends 61 of 603 of moaz's OWN readings of words in ة with a -t
he does not say. The IPA listener (stored in every take as "ipa") knows no Arabic grammar: where a word really ends in t
it hears that t in 868 of 910 takes (95%), but where S puts a -t on a plain ة it hears none in 499 of 544. So the word is
refused when the second listener hears a t/d there too, or when one of the three transcripts writes the word with ت.
moaz's own catch («شوية بشوية», Jan 1) is refused this way: both listeners have the t.
NOT used for "last consonant not heard": in B16 «أهرش؟» moaz heard the ش gone and the IPA listener had written it.

    confirmed(reason, word, per, j, ipa, heard) -> True: keep the flag; False: the second listener heard it right."""
import re

V = {"a", "i", "u", "aa", "ii", "uu", "A", "I", "U", "AA", "II", "UU"}
S = {"T": "t", "^": "t", "D": "d", "*": "d", "j": "g", "h": "h", "H": "h", "Z": "z", "S": "s", "<": "?"}
I = {"tˤ": "t", "θ": "t", "dˤ": "d", "ð": "d", "ðˤ": "d", "ɡ": "g", "ʒ": "g", "dʒ": "g", "ħ": "h", "χ": "x", "ɾ": "r", "ɹ": "r", "sˤ": "s",
     "ʃ": "$", "tʃ": "$", "ʕ": "E", "ɣ": "G", "ʁ": "G", "v": "f", "ɫ": "l", "ŋ": "n", "j": "y", "ʔ": "?", "c": "k", "ɟ": "g", "ɲ": "n"}


def cls_s(x):
    if x in V: return "V"
    if len(x) == 2 and x[0] == x[1]: x = x[0]
    return S.get(x, x)


def cls_i(x):
    y = x.rstrip("ː")
    if re.match(r"[aeiouɐɑɒæɛɪʊəɔyøœɨʉɜʌ]", y): return "V"
    return I.get(y, I.get(y[:1], y[:1]))


def align(a, b):
    n, m = len(a), len(b); D = [[0.0] * (m + 1) for _ in range(n + 1)]
    def cost(x, y): return 0 if x == y else 1.5 if (x == "V") != (y == "V") else 1
    for i in range(1, n + 1): D[i][0] = i
    for j in range(1, m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + cost(a[i-1], b[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    mp = [None] * n; i, j = n, m
    while i and j:
        if abs(D[i][j] - (D[i-1][j-1] + cost(a[i-1], b[j-1]))) < 1e-9: mp[i-1] = j - 1; i -= 1; j -= 1
        elif abs(D[i][j] - (D[i-1][j] + 1)) < 1e-9: i -= 1
        else: j -= 1
    return mp


def tail(per, wi, ipa, back=1):
    """the IPA symbols at the end of word wi: after the sound aligned to its (back+1)-th last one, up to the next word"""
    flat = [(x, w) for w, p in enumerate(per) for x in p]; mine = [k for k, (_x, w) in enumerate(flat) if w == wi]
    if not mine or not ipa: return None
    mp = align([cls_s(x) for x, _ in flat], [cls_i(x) for x in ipa]); cut = mine[-1] - back
    a = next((mp[k] for k in range(cut, -1, -1) if mp[k] is not None), -1)
    b = next((mp[k] for k in range(mine[-1] + 1, len(mp)) if mp[k] is not None), len(ipa))
    return ipa[a + 1:max(b, a + 2)]


def confirmed(reason, word, per, j, ipa, heard=None):
    bare = re.sub(r"[^\u0621-\u064a]", "", re.sub("[\u064b-\u0652]", "", word)); ipa = ipa.split() if isinstance(ipa, str) else list(ipa or [])
    if not ipa or j >= len(per) or not per[j]: return True
    if "ة read as a construct -t" in reason or "final ة said as t" in reason:
        k = 2 if per[j][-1] in V else 1                            # … a t / … a t i
        t = tail(per, j, ipa, k)
        wrote = any(bare[:-1] + "ت" in re.sub(r"[^\u0621-\u064a ]", "", str(h)).split() for h in (heard or {}).values())
        return wrote or t is None or any(cls_i(x) in ("t", "d") for x in t)
    if "said to a man" in reason:                                  # -ak for -ik: the IPA listener must hear an a there too
        flat = [(x, w) for w, p in enumerate(per) for x in p]; off = sum(len(p) for p in per[:j])
        k = next((i for i in range(len(per[j]) - 1, max(0, len(per[j]) - 3), -1) if per[j][i] in ("k", "kk")), None)
        if k is None: return False                                 # the -k itself was not heard in this word (split), so nothing shows a man
        mp = align([cls_s(x) for x, _ in flat], [cls_i(x) for x in ipa])
        m = mp[off + k] if k else None
        return not m or ipa[m - 1][:1] not in "iɪ"            # Jan 2: cadence heard B31 «رجلِك» as riglak in 8 of 8 windows where this listener wrote e: only a clear i clears it
    return True


def without_habit_t(toks, tg, syms, ipa):
    """S's phones with each final -t the second listener does not hear taken off its plain-ة word: the word-bank distance
    must not count S's grammar as a difference from moaz's reading. Used for that comparison only."""
    import fs_gate
    per, _ = fs_gate.split_words(tg, list(syms)); ipa = ipa.split() if isinstance(ipa, str) else list(ipa or []); out = []
    for j, p in enumerate(per):
        b = re.sub(r"[^\u0621-\u064a]", "", re.sub("[\u064b-\u0652]", "", toks[j])) if j < len(toks) else ""
        k = 2 if p and p[-1] in V else 1
        if len(b) > 2 and b.endswith("ة") and b[-2] not in "طت" and not re.sub(r"[\u064b-\u0652]+$", "", tg[j]).endswith("ت") and \
                len(p) > k + 1 and p[-k] in ("t", "T", "tt", "TT") and not confirmed("ة read as a construct -t", toks[j], per, j, ipa):
            p = p[:-k]
        out += p
    return out
