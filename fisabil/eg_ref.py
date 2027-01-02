# -*- coding: utf-8 -*-
"""Reference check of the lexicon against NATIVE EGYPTIAN SPEECH (moaz, Dec 7: "compare with the known Egyptian
Arabic ... any free source to double check anything you feel in doubt").

egref_index.json.gz = every vocalized word form in ~81k utterances of native Egyptian speech (HF dataset
Rabe3/egyptian-arabic-tts-diacritized: speech-conditioned tashkeel, so the vowels follow what the speaker SAID;
lahgtna + mostafa rows, the non-commercial masri rows left out), with counts. Built by fs_ref_audit.py.

disagree(key, diac): positions where our vowel differs from what native speakers clearly say
(>= 3 vocalized occurrences, >= 60 % agree on another vowel, ours <= 25 %). The word-final vowel and long
vowels are not compared (pausal forms vary). fs_make check FAILS on any such word unless it is in REVIEWED
(a hand decision with its reason: different word/sense, gender form, the corpus tagger leaning MSA, ...).
moaz's own entries are never second-guessed.
"""
import gzip, json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
H = re.compile("[ً-ْٰـ]")
VN = {"َ": "a", "ِ": "i", "ُ": "u", "ْ": "0"}
_IDX = {}

# kept after review (Dec 7). word key -> why our form stays
REVIEWED = {
    "كفِّك": "said to Mariam: kaffik (Cairo «-ik» to a woman); the natives in the count speak to men",
    "هيموّت": "transitive: will KILL someone (A21), not هيموت will die",
    "بتشرق": "the sun rises, A23 (Jan 2): bitišraʔ / bituš-; the take is heard right by all three listeners",
    "يتكسرش": "moaz reads it yitkisirsh (Dec 12 recording), not the corpus yitkassarsh",
    # J02/J03 (Dec 12)
    "سرعته": "Egyptian construct -it + -u (surʕitu); the corpus tagger writes MSA surʕatuhu",
    "ضم": "imperative ḍumm (put your feet together); the corpus has the past/noun ḍamm",
    "ونط": "imperative w-nuṭṭ (and jump); the corpus has the past naṭṭ",
    # J01 car in water (Dec 12)
    "هتعملها": "Egyptian ti3mil (hatiʕmilha); the corpus tagger writes the MSA taʕmal",
    "فك": "imperative fukk (undo the belt); the corpus has the noun/past fakk",
    # homographs: the corpus mostly has the other sense (moaz, Dec 8: بيعدي = contagious, not passes)
    "معدي": "muʕdi = contagious (the corpus's maʕaddi = passing is the other sense)",
    # Egyptian -it / -ik / ʕand- forms; the corpus tagger writes the MSA -at / -ak
    "دخلت": "Egyptian fem. past -it (daxalit)", "عملت": "Egyptian -it", "كانت": "Egyptian kānit",
    "وحصلت": "Egyptian -it", "ووصلت": "Egyptian -it", "طلعت": "Egyptian ṭilʕit", "غيرت": "Egyptian -it",
    "واتفتحت": "Egyptian -it", "عندك": "fem. form (P talks to E)",
    "قلبك": "fem. -ik", "عمرك": "fem. -ik", "جسمك": "fem. -ik", "ودنك": "fem. -ik", "مكانك": "fem. -ik",
    "رجلك": "fem. -ik", "بقك": "fem. -ik", "بيوصلك": "fem. -ik", "مخك": "fem. -ik", "جيبك": "fem. -ik",
    "بتعلي": "transitive bitʕalli = turns up (the corpus's bitiʕla = rises is the intransitive verb)",
    # different word or sense in our line
    "والجزر": "ebb tide (gazr), not islands", "هيروحوا": "rawwaḥ = go home", "بيعلى": "yiʕla rises (not yiʕalli)",
    "عالم": "ʕālim = scientist (A14)", "وأقف": "and I stand (not wāʔif)", "الضعف": "iḍ-ḍiʕf = double",
    "لونها": "lawwinha = colour it", "شعرة": "a hair (not his hair)", "قريبه": "ʔarību = his relative (A43)",
    "تقرب": "tiʔrab = approach (B41)", "عقلة": "knuckle", "يقدم": "yiʔdam", "سنته": "his year",
    "الزهرة": "Venus (iz-zuhara)", "بتغرق": "bitiɣraʔ = sinks", "بيقفل": "biyʔaffil", "بقي": "my mouth (buʔʔi)",
    "ولف": "imperative liff", "وحط": "imperative ḥuṭṭ", "الصدفة": "shell (iṣ-ṣadafa, B30)", "نية": "raw (nayya)",
    "نفسي": "AMBIG nafsi/nifsi, written with tashkeel", "مية": "AMBIG water/hundred", "المية": "AMBIG water/percent",
    "بتتقطع": "form itʔaṭaʕ", "بتتكسر": "Egyptian bititkisir", "بيتعدي": "Egyptian biyitʕiddi", "بتترسم": "Egyptian bititrisim",
    "أشد": "ʔašidd = I pull (A41)", "استني": "fem. imperative istanni", "كريم": "cream (ays krīm)",
    "مركب": "boat", "قليلة": "diminutive ʔulayyila",
    # genuine Egyptian variants the voice already says right; the corpus leans to the other/MSA variant
    "بعيد": "Cairene biʕīd", "بعيدة": "Cairene biʕīda", "أربعين": "Cairene arbiʕīn", "دقيقة": "Cairene diʔīʔa",
    "الدقيقة": "Cairene id-diʔīʔa", "تجربة": "Cairene tagruba", "قريب": "Cairene ʔurayyib", "فلوس": "Cairene filūs",
    "بقع": "buʔaʕ", "جنيه": "Cairene ginēh", "اشمعنى": "išmiʕna", "تكون": "tikūn", "بقيت": "biʔīt",
    "تقيلة": "tiʔīla", "بطنها": "baṭnaha", "يسرع": "yisarraʕ", "مرتين": "Cairene marritēn", "دايناصور": "dināṣōr",
    "ديناصور": "dināṣōr", "وصل": "Egyptian wiṣil", "ونجح": "nigiḥ", "ونسيت": "nisīt", "خلص": "Egyptian xiliṣ",
    "قريبة": "Cairene ʔurayyiba", "حر": "ḥarr = heat (not ḥurr free)", "رجعت": "Cairene rigʕit",
    # January films (Dec 9): Egyptian forms the MSA-leaning tagger writes otherwise
    "بإيدين": "dual -ēn (house style ين)", "ميتين": "mitēn = 200, not mayyitīn (dead)", "وعندنا": "Egyptian ʕandina",
    "إننا": "Egyptian innina", "بنفسهم": "binafsuhum (also said)", "اتبنت": "Egyptian -it", "حصلت": "Egyptian -it",
    "بيقولك": "fem. -ik (P talks to E)", "نفسك": "fem. -ik", "وقلبك": "fem. -ik", "اسمك": "fem. -ik", "كإنك": "fem. -ik",
    "وجسمك": "fem. -ik", "بنفسك": "fem. -ik", "تصحي": "fem. tiṣḥi (P talks to E)",
    "هيكمل": "intransitive hayikmal (won't be completed), not haykammil", "بيخلص": "intransitive biyixlaṣ (it ends)",
    "نادى": "nāda = called (verb), not nādi (club)", "أأمن": "aʔman = safer, not aʔammin", "أحس": "aḥass = more sensitive, not aḥiss",
    "فهمها": "Egyptian fihimha", "بيتحرق": "Egyptian biyitḥiriʔ", "متأكدة": "Egyptian mitʔakkida",
    "مِيت": "mīt = hundred before a noun, not mayyit (dead)", "زبالة": "final -a (tagger writes ـه)", "عيلة": "final -a; construct decided in eg_context", "بتاعة": "final -a; construct decided in eg_context",
}


def _load():
    if "f" not in _IDX:
        p = os.path.join(HERE, "egref_index.json.gz")
        _IDX["f"] = json.load(gzip.open(p, "rt", encoding="utf-8"))["forms"] if os.path.exists(p) else {}
    return _IDX["f"]


def norm_letters(w):
    return re.sub("[أإآ]", "ا", w).replace("ى", "ي").replace("ة", "ه").replace("ـ", "")


def marks(w):
    out = []
    for c in norm_letters(w):
        if c in VN:
            if out:
                out[-1][1] = VN[c]
        elif c == "ّ":
            if out:
                out[-1][2] = True
        elif "ء" <= c <= "ي":
            out.append([c, "", False])
    return out


def disagree(key, diac):
    """-> [(letter, ours, native, n_native, n_total)] (empty when the corpus agrees or has too little)."""
    forms = _load().get(norm_letters(H.sub("", key)))
    if not forms:
        return []
    mine = marks(diac)
    votes = collections.defaultdict(collections.Counter)
    for form, c in forms.items():
        m = marks(form)
        if len(m) != len(mine):
            continue
        for p, (_l, v, _s) in enumerate(m):
            if v in ("a", "i", "u"):
                votes[p][v] += c
    out = []
    for p, (l, v, _s) in enumerate(mine):
        if p == len(mine) - 1 or v not in ("a", "i", "u") or l in "اوي" or not votes.get(p):
            continue
        cnt = votes[p]; tot = sum(cnt.values()); top, tc = cnt.most_common(1)[0]
        if top != v and tot >= 3 and tc / tot >= 0.6 and cnt[v] / tot <= 0.25:
            out.append((l, v, top, tc, tot))
    return out


def examples(key, k=3):
    forms = _load().get(norm_letters(H.sub("", key))) or {}
    return sorted(forms.items(), key=lambda kv: -kv[1])[:k]


def check_words(keys, lex):
    """problems for fs_make check: [(key, our form, native forms, diffs)] for unreviewed disagreements."""
    probs = []
    for k in keys:
        if k not in lex or lex[k][2] == "moaz":
            continue
        b = H.sub("", k)
        if b in REVIEWED or k in REVIEWED:
            continue
        d = disagree(k, lex[k][0])
        if d:
            probs.append((k, lex[k][0], examples(k), d))
    return probs
