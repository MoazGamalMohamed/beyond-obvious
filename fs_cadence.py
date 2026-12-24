"""Fi Sabil Al-Ilm: one calendar for all 5 platforms, at most 3 Shorts a day, every kind spread evenly.

  python3 fs_cadence.py                       # dry run: print what would move
  python3 fs_cadence.py --write               # place new rows and rewrite schedule_fisabil.json
  python3 fs_cadence.py --check               # exit 1 if a day from START has more than 3, or two of one kind
  python3 fs_cadence.py --mix                 # how many of each kind per week
  python3 fs_cadence.py --remix FROM TO [--write]   # deal everything from FROM out again (see remix)

Run it after adding or releasing any Fi Sabil row. TikTok, Instagram, Threads and Facebook read
schedule_fisabil.json; YouTube is then set to the same dates (autopost/fs_yt_calendar.py).

Rules (moaz):
* 3 Shorts a day, the same ones on every platform (Dec 21). Ultra-shorts (FS-U), detective teasers (FS-E) and
  long films are on top of the 3 and never move.
* The kinds are spread evenly, never one kind for weeks and another jammed elsewhere (Dec 23). A kind is
  danger (P), proton (A/B), story (T), standard Arabic (H/Q), what-if (V) or lab (L). A day never has two of one kind.
* One Short of the 3 goes out in the morning (Dec 22): 08:00 UTC = 2 AM CST = 10 AM Cairo. It is the P when the
  day has one, else the non-proton kinds take turns. The other two keep their usual slots.

fs_cadence_placed.json remembers the day this tool gave each Short. A Short still on that day stays put. A new or
re-released Short goes to the first day that is at least GAP days from the others of its kind and has a free
place, or holds a filler (standard Arabic, what-if, lab) that can move to the end instead. Days before
today + FREEZE are never changed, and a Short that TikTok's queue or Facebook already holds is never pushed out.
"""
import collections
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHED = os.path.join(HERE, "schedule_fisabil.json")
PLACED = os.path.join(HERE, "fs_cadence_placed.json")
STATES = ("state_buffer_fs.json", "state_fisabil_fb.json")   # what TikTok's queue and Facebook already hold
MAX = 3
START = "2026-12-24"
FREEZE = 5
GAP = 3
HOUR = {"P": "13:00", "L": "15:00", "A": "17:00", "T": "18:30", "V": "19:00", "B": "20:00", "H": "21:00", "Q": "21:00"}
SLOTS = ["13:00", "15:00", "17:00", "18:30", "19:00", "20:00", "21:00"]
MORNING = "08:00"
KIND = {"A": "proton", "B": "proton", "P": "danger", "T": "story", "H": "arabic", "Q": "arabic", "V": "whatif", "L": "lab"}
FILLER = ("arabic", "whatif", "lab")                       # plenty of these are ready; they make room for the others


def line(code):
    return code[3]


def kind(code):
    return KIND.get(line(code))                             # None = on top of the 3 (U, E, films)


def shift(day, n):
    return (datetime.date.fromisoformat(day) + datetime.timedelta(days=n)).isoformat()


def between(a, b):
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days


def by_day(items):
    days = collections.defaultdict(list)
    for it in items:
        if kind(it["episode"]):
            days[it["publishAt"][:10]].append(it["episode"])
    return days


def nearest(days, d, k):
    """Days between d and the closest other day that has kind k (GAP is enough, so it looks no further)."""
    return next((n for n in range(GAP) if any(kind(c) == k for m in {n, -n} for c in days.get(shift(d, m), []))), GAP)


def sent():
    """Shorts already handed to TikTok's queue or to Facebook."""
    out = set()
    for f in STATES:
        p = os.path.join(HERE, f)
        posted = json.load(open(p, encoding="utf-8")).get("posted", {}) if os.path.exists(p) else {}
        out |= {k.replace(".mp4", "") for k, v in posted.items() if not (isinstance(v, dict) and v.get("withdrawn"))}
    return out


def place(days, code, first, fixed=()):
    """Put one Short on a day; returns the filler it pushed out, if any."""
    k, d = kind(code), first
    while True:
        cs = days[d]
        if nearest(days, d, k) >= GAP or (k in FILLER and all(kind(c) != k for c in cs)):
            if len(cs) < MAX:
                cs.append(code)
                return None
            spare = [c for c in cs if kind(c) in FILLER and c not in fixed] if k not in FILLER else []
            if spare:                                       # push out the kind that has shown the most around this day
                near = collections.Counter(kind(c) for n in range(-3, 4) for c in days.get(shift(d, n), []))
                out = max(spare, key=lambda c: (near[kind(c)], c))
                cs.remove(out)
                cs.append(code)
                return out
        d = shift(d, 1)


def rebalance(items, placed, today, fixed=()):
    """Returns {day: [codes]} with every new row placed."""
    first = max(START, shift(today, FREEZE))
    days, new = collections.defaultdict(list), []
    for it in sorted(items, key=lambda i: (i["publishAt"], i["episode"])):
        c, d = it["episode"], it["publishAt"][:10]
        if kind(c):
            (days[d] if d < first or placed.get(c) == d else new).append(c)
    while new:
        out = place(days, new.pop(0), first, fixed)
        if out:
            new.append(out)
    return days


def deal(codes):
    """Codes in number order; two lines of one kind (A/B, H/Q) take turns."""
    rows = collections.defaultdict(list)
    for c in sorted(codes, key=lambda c: int(c[4:])):
        rows[line(c)].append(c)
    return [c for _, _, c in sorted(((i + 0.5) / len(r), l, c) for l, r in rows.items() for i, c in enumerate(r))]


def remix(items, start, end, pins=(), ahead=()):
    """Deal out everything from `start` again: danger and proton (and stories, when ready) evenly from start to end, and
    the three filler kinds in equal shares around them. What is left goes on after `end`, two a day, so newly voiced
    Shorts find room. pins stay on their day (already handed to a platform); ahead = codes to use first."""
    days, pool = collections.defaultdict(list), collections.defaultdict(list)
    for d, cs in by_day(items).items():
        for c in cs:
            if d < start:
                days[d].append(c)
            elif c not in pins:
                pool[kind(c)].append(c)
    for c, d in dict(pins).items():
        days[d].append(c)
    pool = {k: [c for c in ahead if c in v] + [c for c in deal(v) if c not in ahead] for k, v in pool.items()}
    n = between(start, end) + 1
    for o, k in enumerate(x for x in ("danger", "proton", "story") if pool.get(x)):
        own = sum(1 for i in range(n) for c in days[shift(start, i)] if kind(c) == k)
        step = max(n / (len(pool[k]) + own), 1)
        for i in range(len(pool[k]) + own):
            d = shift(start, int(i * step + o))
            if d > end or not pool[k]:
                break
            if nearest(days, d, k) >= GAP and len(days[d]) < MAX:
                days[d].append(pool[k].pop(0))
    used, last = collections.Counter(), {}
    d = start
    while any(pool.get(k) for k in pool):
        room = MAX if d <= end else MAX - 1
        for k in ("danger", "proton", "story"):             # leftovers go on after `end`
            if d > end and pool.get(k) and len(days[d]) < room and nearest(days, d, k) >= GAP:
                days[d].append(pool[k].pop(0))
        for c in days[d]:
            used[kind(c)] += 1
        while len(days[d]) < room:
            ks = [k for k in FILLER if pool.get(k) and k not in {kind(c) for c in days[d]}]
            if not ks:
                break
            # equal shares up to `end`; after it, the kind with the most left goes first
            k = min(ks, key=lambda k: (used[k], last.get(k, "")) if d <= end else (-len(pool[k]), last.get(k, "")))
            days[d].append(pool[k].pop(0))
            used[k] += 1
            last[k] = d
        d = shift(d, 1)
    return days


def times(items, days, first):
    """{episode: publishAt} for every Short from `first`: one in the morning, the rest at their line's usual hour."""
    at = {i["episode"]: i["publishAt"] for i in items}
    out, turn = {}, {k: "" for k in set(KIND.values())}
    for d in sorted(days):
        cs = days[d]
        same = {c for c in cs if at[c][:10] == d}
        early = next((c for c in cs if at[c] == "%sT%s:00Z" % (d, MORNING)), None)
        cand = [c for c in cs if kind(c) != "proton"]
        if d >= first and len(cs) > 1 and cand and (early not in cand or len(same) < len(cs)):
            early = min(cand, key=lambda c: (kind(c) != "danger", turn[kind(c)], HOUR[line(c)]))
        if early:
            turn[kind(early)] = d
        if d < first:
            continue
        used = set()
        for c in sorted(cs, key=lambda c: (c != early, HOUR[line(c)])):
            h = MORNING if c == early else at[c][11:16] if c in same and at[c][11:16] != MORNING else HOUR[line(c)]
            if h in used:
                h = next(s for s in SLOTS if s not in used)
            used.add(h)
            out[c] = "%sT%s:00Z" % (d, h)
    return out


def problems(items):
    """{day: codes} for days from START with more than 3 Shorts or two of one kind."""
    return {d: cs for d, cs in sorted(by_day(items).items())
            if d >= START and (len(cs) > MAX or len({kind(c) for c in cs}) < len(cs))}


def mix(items):
    weeks = collections.defaultdict(collections.Counter)
    for d, cs in by_day(items).items():
        if d >= START:
            weeks[shift(START, between(START, d) // 7 * 7)].update(kind(c) for c in cs)
    ks = ["danger", "proton", "story", "arabic", "whatif", "lab"]
    print("week of     " + " ".join("%7s" % k for k in ks))
    for w in sorted(weeks):
        print(w, " ", " ".join("%7d" % weeks[w][k] for k in ks))


def main():
    sched = json.load(open(SCHED, encoding="utf-8"))
    items = sched["items"]
    if "--mix" in sys.argv:
        return mix(items)
    if "--check" in sys.argv:
        bad = problems(items)
        print("days over %d or with two of one kind: %s" % (MAX, bad or "none"))
        sys.exit(1 if bad else 0)
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    first = max(START, shift(today, FREEZE))
    if "--remix" in sys.argv:
        i = sys.argv.index("--remix")
        opt = {a.split("=")[0]: a.split("=")[1].split(",") for a in sys.argv if "=" in a}
        pins = dict(p.split("@") for p in opt.get("--pin", []))          # --pin=FS-A27@2027-01-02,...
        start = max(first, sys.argv[i + 1])
        days = remix(items, start, sys.argv[i + 2], pins, opt.get("--ahead", []))
        first = start
    else:
        placed = json.load(open(PLACED, encoding="utf-8"))["days"] if os.path.exists(PLACED) else {}
        days = rebalance(items, placed, today, sent())
    new, n = times(items, days, first), 0
    for it in items:
        t = new.get(it["episode"], it["publishAt"])
        if t != it["publishAt"]:
            n += 1
            print(it["episode"], it["publishAt"], "->", t)
            it["publishAt"] = t
            it["local_time_note"] = datetime.date.fromisoformat(t[:10]).strftime("%a %b %d") + " " + t[11:16] + " UTC"
    print("%d moved" % n)
    if "--write" in sys.argv:
        items.sort(key=lambda i: i["publishAt"])
        json.dump(sched, open(SCHED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump({"_comment": "Written by fs_cadence.py: the day it gave each Short. Do not edit by hand.",
                   "days": {c: d for d in sorted(days) if d >= START for c in sorted(days[d])}},
                  open(PLACED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("days over %d or with two of one kind: %s" % (MAX, problems(items) or "none"))
    mix(items)


if __name__ == "__main__":
    main()
