"""Fi Sabil Al-Ilm: one calendar for all 5 platforms, at most 3 Shorts a day (moaz, Dec 21 2026).

  python3 fs_cadence.py            # dry run: print what would move
  python3 fs_cadence.py --write    # rewrite publishAt in schedule_fisabil.json
  python3 fs_cadence.py --check    # exit 1 if any day from START holds more than 3

Run it after adding or releasing any Fi Sabil row. TikTok, Instagram, Threads and Facebook read
schedule_fisabil.json; YouTube is then set to the same dates (autopost/fs_yt_calendar.py).

Rules (moaz): 3 Shorts a day, the same ones on every platform. Ultra-shorts (FS-U) and long films are on
top of the 3 and never move. A day keeps one proton Short (A/B), one Physics of Danger (P) and one Short
from another line: the day's pick (fs_cadence_picks.json), else T, H/Q, V, L in that order. While no P or
proton is ready, other lines fill its place.
One Short of the 3 goes out in the morning (moaz, Dec 22): 08:00 UTC = 2 AM CST = 10 AM Cairo. It is the P when
the day has one, else the non-proton Short whose usual slot is earliest. The other two keep their usual slots.
A second proton or P goes to the next day without one. Everything else that does not fit goes to the
first day from OVERFLOW with a free place. Days before today + FREEZE days are never changed, because
TikTok's queue already holds them.
"""
import collections
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHED = os.path.join(HERE, "schedule_fisabil.json")
PICKS = os.path.join(HERE, "fs_cadence_picks.json")
MAX = 3
START = "2026-12-24"
OVERFLOW = "2027-05-01"
FREEZE = 2
HOUR = {"P": "13:00", "L": "15:00", "A": "17:00", "T": "18:30", "V": "19:00", "B": "20:00", "H": "21:00", "Q": "21:00"}
SLOTS = ["13:00", "15:00", "17:00", "18:30", "19:00", "20:00", "21:00"]
MORNING = "08:00"
RANK = {"A": 1, "B": 1, "P": 2, "T": 3, "H": 4, "Q": 4, "V": 5, "L": 6}
SOLO = {"A": "proton", "B": "proton", "P": "danger"}      # at most one of each a day


def line(code):
    return code[3]


def shift(day, n):
    return (datetime.date.fromisoformat(day) + datetime.timedelta(days=n)).isoformat()


def rebalance(items, picks, today):
    """Returns {episode: new publishAt} for the rows that have to move."""
    first = max(START, shift(today, FREEZE))
    days = collections.defaultdict(list)
    for it in items:
        c = it["episode"]
        if line(c) in RANK and it["publishAt"][:10] >= first:
            days[it["publishAt"][:10]].append(c)
    home = {c: d for d, cs in days.items() for c in cs}

    def order(d):                       # a pick is a code (FS-T109) or a line letter (T, or HQ for either)
        want = picks.get(d, [])
        return lambda c: (line(c) not in SOLO, c not in want, not any(line(c) in w for w in want if len(w) < 3), RANK[line(c)], int(c[4:]), c)

    spill, d, last = [], first, max(days, default=first)
    carry = {"proton": [], "danger": []}
    while d <= last or any(carry.values()):
        cs, keep, solo = sorted(days.get(d, []), key=order(d)), [], set()
        for c in cs:
            k = SOLO.get(line(c))
            if k and k in solo:
                carry[k].append(c)
                continue
            solo.add(k)
            keep.append(c)
        for k in carry:
            if carry[k] and k not in solo:
                keep.append(carry[k].pop(0))
        keep.sort(key=order(d))
        spill += [c for c in keep[MAX:]]
        days[d] = keep[:MAX]
        d = shift(d, 1)
    d = max(OVERFLOW, first)
    for c in spill:
        while len(days.get(d, [])) >= MAX:
            d = shift(d, 1)
        days[d].append(c)

    at = {it["episode"]: it["publishAt"] for it in items}
    out = {}
    for d, cs in days.items():
        cand = [c for c in cs if line(c) not in "AB"] if len(cs) > 1 else []
        early = min(cand, key=lambda c: (HOUR[line(c)], int(c[4:]), c), default=None)
        stay = {c for c in cs if c != early and home.get(c) == d and at[c][11:16] != MORNING}
        used = {at[c][11:16] for c in stay}
        for c in cs:
            if c in stay:
                continue
            h = MORNING if c == early else HOUR[line(c)]
            if h in used:
                h = next(s for s in SLOTS if s not in used)
            used.add(h)
            new = "%sT%s:00Z" % (d, h)
            if new != at[c]:
                out[c] = new
    return out


def over(items):
    n = collections.Counter(i["publishAt"][:10] for i in items if line(i["episode"]) in RANK)
    return {d: k for d, k in sorted(n.items()) if d >= START and k > MAX}


def main():
    sched = json.load(open(SCHED, encoding="utf-8"))
    if "--check" in sys.argv:
        bad = over(sched["items"])
        print("days over %d: %s" % (MAX, bad or "none"))
        sys.exit(1 if bad else 0)
    picks = json.load(open(PICKS, encoding="utf-8"))["days"] if os.path.exists(PICKS) else {}
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    moves = rebalance(sched["items"], picks, today)
    for it in sched["items"]:
        new = moves.get(it["episode"])
        if new:
            print(it["episode"], it["publishAt"], "->", new)
            it["publishAt"] = new
            it["local_time_note"] = datetime.date.fromisoformat(new[:10]).strftime("%a %b %d") + " " + new[11:16] + " UTC"
    print("%d moved" % len(moves))
    if "--write" in sys.argv:
        sched["items"].sort(key=lambda i: i["publishAt"])
        json.dump(sched, open(SCHED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("over %d a day after the change: %s" % (MAX, over(sched["items"]) or "none"))


if __name__ == "__main__":
    main()
