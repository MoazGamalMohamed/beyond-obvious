"""What If Lab — turn an episode script (eps_data.py) into a POP episode for wl_pop.

    python wl_auto.py list                 # air order, ids, files
    python wl_auto.py render WL-103 [...]  # render given episodes (mp4 + cover)
    python wl_auto.py render all           # render every episode whose narration is ready

Each episode gets its own palette order, background styles, transitions, camera
framings and music track (picked so neighbouring days differ), a 0.6 s
flash-forward of its reveal, a riser + boom on the reveal, and a comment CTA.
"""
import os, sys, math, random, types, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_pop as P
import wl_scenes as S
import wl_kit as K
import eps_data as D
import wl_coverframe as C
import wl_fun as F
from core import W, H

OUT = os.path.join(P.ROOT, "wl_series")
CREDIT = 'Music: "{}" Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0'
TRACKS = [  # (file, title) — upbeat CC BY 4.0 tracks; Voxel Revolution is used by the pilot
    ("Laserpack.mp3", "Laserpack"), ("Flying_Kerfuffle.mp3", "Flying Kerfuffle"), ("Realizer.mp3", "Realizer"),
    ("Brain_Dance.mp3", "Brain Dance"), ("Fantasia_Fantasia.mp3", "Fantasia Fantasia"),
    ("Digital_Lemonade.mp3", "Digital Lemonade"), ("Mischief_Maker.mp3", "Mischief Maker"),
    ("Pookatori_and_Friends.mp3", "Pookatori and Friends"), ("Special_Spotlight.mp3", "Special Spotlight"),
    ("Tech_Live.mp3", "Tech Live"), ("Wepa.mp3", "Wepa"), ("Club_Seamus.mp3", "Club Seamus"),
    ("Getting_it_Done.mp3", "Getting it Done"), ("Raving_Energy_faster.mp3", "Raving Energy (faster)"),
    ("Hot_Pursuit.mp3", "Hot Pursuit"), ("Adventures_in_Adventureland.mp3", "Adventures in Adventureland"),
    ("Raving_Energy.mp3", "Raving Energy"),
]
# v4 (from WL-167, moaz 2026-11-29: the old picks "added kind of noise"): clean, acoustic, playful
# tracks only (no bagpipes / dense synth walls). Dec episodes keep TRACKS so their credits stay right.
TRACKS_V4 = [
    ("Monkeys_Spinning_Monkeys.mp3", "Monkeys Spinning Monkeys"), ("Investigations.mp3", "Investigations"),
    ("Fluffing_a_Duck.mp3", "Fluffing a Duck"), ("Life_of_Riley.mp3", "Life of Riley"),
    ("Sneaky_Snitch.mp3", "Sneaky Snitch"), ("Carefree.mp3", "Carefree"),
    ("Quirky_Dog.mp3", "Quirky Dog"), ("Wallpaper.mp3", "Wallpaper"),
]
V4_FROM = 167


def track_for(num):
    return TRACKS[(num * 5) % len(TRACKS)] if num < V4_FROM else TRACKS_V4[(num * 3) % len(TRACKS_V4)]


WIDE = ("timeline", "split", "pair", "bars", "scale", "list")
V5_FROM = 167                                 # Jan 2027: new bar + Fizz + nudge + answer-free hook
NUDGES = ["Next experiment drops tomorrow", "Tomorrow's experiment is even weirder",
          "Same lab, new experiment tomorrow"]
START = datetime.date(2026, 11, 30)          # first day of the 2/day schedule (pilots air Nov 29)
SLOT = {"A": "15:00:00", "B": "21:00:00"}    # 9 AM and 3 PM America/Chicago


def schedule():
    """Air order: day d -> (A[d], B[d]). Numbers continue after the two pilots WL-101/102."""
    out = []
    for d, (a, b) in enumerate(zip(D.A, D.B)):
        day = START + datetime.timedelta(days=d)
        for s, e, num in (("A", a, 103 + 2 * d), ("B", b, 104 + 2 * d)):
            out.append(dict(spec=e, series=s, num=num, epid=f"WL-{num:03d}",
                            file=f"WL-{num:03d}_{e['slug']}.mp4",
                            publishAt=f"{day.isoformat()}T{SLOT[s]}Z", track=track_for(num)))
    return out


def build(item):
    sp = item["spec"]
    rng = random.Random(sp["id"])
    keys = [f'{sp["id"]}_{i}' for i in range(len(sp["lines"]))]
    peak = sp["peak"]
    hit = lambda tl: tl.word_t(keys[peak], sp["hit"])
    v5 = item["num"] >= V5_FROM
    ep = types.SimpleNamespace()
    music, title = item["track"]
    ep.META = dict(id=item["epid"], title=sp["title"], music=music, peak=keys[peak], credit=CREDIT.format(title))
    ep.SCRIPT = [("line", k, ln[0]) for k, ln in zip(keys, sp["lines"])]
    lp = [dict(ln[2], land=sp["hit"]) if (v5 and i == peak and ln[1] == "count") else ln[2]
          for i, ln in enumerate(sp["lines"])]
    ctxs = [S.LineCtx(i, k, lp[i], None) for i, k in enumerate(keys)]

    def painter(i):
        scene = S.SCENES[sp["lines"][i][1]]
        L = ctxs[i]

        wide = v5 and sp["lines"][i][1] in WIDE and sp["lines"][i][1] != "split"   # split fills the frame

        def paint(ctx, t, lt, tl):
            L.tl = tl
            if wide:                          # E2: wide layouts drawn at 88% so close-ups never crop edge labels
                ctx.save(); ctx.translate(W / 2, 900); ctx.scale(0.88, 0.88); ctx.translate(-W / 2, -900)
                scene(ctx, t, L)
                ctx.restore()
            else:
                scene(ctx, t, L)
            if L.p.get("st"):
                f, b = S.STYLES[i % len(S.STYLES)]
                ts = hit(tl) if (v5 and i == peak) else L.t0 + 0.1   # v5: the payoff stamp slams on the reveal word
                P.stamp(ctx, L.p["st"], t, ts, W / 2, 300, S.fit(ctx, L.p["st"], 122, 980), f, box=b,
                        rot=(-0.04 if i % 2 else 0.04))
            S.watt_overlay(ctx, t, L)
        return paint

    paints = [painter(i) for i in range(len(keys))]

    def flash_paint(ctx, t, lt, tl):          # 0.62 s flash-forward of the reveal, then "rewind"
        # v5 (VIRAL CRITERIA A3): preview the start of the reveal line, never the answer itself
        th = (tl.s(keys[peak]) + 0.3 + lt * 0.6) if v5 else (hit(tl) + 0.55 + lt * 0.6)
        ctxs[peak].tl = tl
        pk_scene, pk_p = sp["lines"][peak][1], sp["lines"][peak][2]
        if v5 and pk_scene in ("count", "bars", "clock", "split", "scale", "timeline"):
            # these scenes print the answer as text: preview only the hero emoji, pulsing
            e = pk_p.get("e") or pk_p.get("e2") or pk_p.get("e1") or "❓"
            S.big(ctx, th, S.LineCtx(peak, keys[peak], dict(e=e, act="pulse"), tl))
        elif v5:                                # the scene only: no answer stamp, no Watt
            q = dict(pk_p); q.pop("st", None); q.pop("w", None)
            S.SCENES[pk_scene](ctx, th, S.LineCtx(peak, keys[peak], q, tl))
        else:
            paints[peak](ctx, th, th - tl.s(keys[peak]), tl)
        P.stamp(ctx, sp["flash"], t, 0.05, W / 2, 1240, S.fit(ctx, sp["flash"], 140, 990), P.YEL, box=P.INK, rot=-0.06)

    pals = [0, 1, 2, 3, 4, 6, 7, 8]
    bgs = ["burst", "stripes", "dots", "split"]
    enters = ["whip", "wipe", "punch", "whip", "wipe"]
    shots, prev = [], dict(pal=None, bg=None, enter=None)
    pk = sp["lines"][peak][2]
    shots.append(dict(at=0.0, pal=pk.get("pal", 7), bg=pk.get("bg", "burst"), enter="punch", paint=flash_paint, z=(1.12, 1.0)))
    for i, (txt, scene, p) in enumerate(sp["lines"]):
        pal = p.get("pal", rng.choice([x for x in pals if x != prev["pal"]]))
        bg = p.get("bg", "space" if pal == 5 else rng.choice([x for x in bgs if x != prev["bg"]]))
        if i == 0:
            enter = "whip"
        elif i == peak:
            enter = "flash"
        elif i == len(keys) - 1:
            enter = "punch"
        else:
            enter = rng.choice([x for x in enters if x != prev["enter"]])
        (fx, fy), cu = S.FOCUS[scene]
        sh = dict(at=0.62 if i == 0 else keys[i], pal=pal, bg=bg, enter=enter, dir=rng.choice((-1, 1)),
                  paint=paints[i], z=rng.choice([(1.0, 1.08), (1.06, 1.0), (1.0, 1.11)]),
                  f=p.get("f", (fx, fy)), cu=p.get("cu", cu))
        if v5 and scene in WIDE:              # E2: close-ups must never crop edge labels
            sh["zmax"] = 1.05 if scene == "split" else 1.1
        if i == peak:
            sh["shake"] = [(hit, 26)]
            sh["cuts"] = [hit]
        shots.append(sh)
        prev = dict(pal=pal, bg=bg, enter=enter)
    ep.SHOTS = shots

    sfx = [(0.0, "impact", 1.0), (0.0, "whoosh", 0.7), (0.62, "rewind", 0.9), (0.75, "pop", 0.8)]
    for i, sh in enumerate(shots[2:], start=1):
        k = keys[i]
        if sh["enter"] in ("whip", "wipe"):
            sfx.append((k, "whoosh", 0.8))
        elif sh["enter"] == "punch":
            sfx.append((k, "pop", 0.9))
        elif sh["enter"] == "flash":
            sfx += [(k, "riser", 0.8), (k, "impact", 0.8), (hit, "boom", 1.0)]
    for i, (txt, scene, p) in enumerate(sp["lines"]):
        if p.get("at2") and i != len(keys) - 1:
            sfx.append(((lambda k, w: (lambda tl: tl.word_t(k, w)))(keys[i], p["at2"]), "pop", 0.6))
        if scene == "count" and i != peak:
            sfx.append(((lambda k: (lambda tl: tl.s(k) + 0.15 + min(1.9, max(0.8, (tl.s(k + "_end") - tl.s(k)) * 0.65))))(keys[i]), "ding", 0.45))
    last = sp["lines"][-1][2]
    sfx.append(((lambda k, w: (lambda tl: tl.word_t(k, w) if w else tl.s(k) + 0.5))(keys[-1], last.get("at2")), "ding", 0.7))
    # v4 fun layer: Watt quips, suspense drumroll + spotlight, confetti, reactions, glitch hits
    glitch = [sh["at"] for sh in shots[1:] if sh["enter"] in ("whip", "flash") and sh["at"] != keys[peak]]
    side = {keys[i]: ln[2].get("wx", 850 if i % 2 == 0 else 230) for i, ln in enumerate(sp["lines"]) if ln[2].get("w")}
    ep.FUN = F.Fun(item["num"], hit, keys[peak], keys[peak - 1] if peak >= 2 else None, glitch, side,
                   keys=keys if v5 else None)      # v5: Fizz the sidekick reacts beside Watt
    sfx += ep.FUN.sfx()
    ep.SFX = sfx

    def cover(ctx):
        if v5:
            return cover_v5(ctx)
        tl = P._TL
        th = hit(tl) + 1.2
        # a different colour per episode so the profile grid isn't one colour
        P.background(ctx, 0.4, (0, 1, 2, 3, 4, 6, 7, 8)[item["num"] % 8], "burst")
        L = ctxs[peak]; L.tl = tl
        q = dict(L.p); q.pop("st", None); q.pop("w", None)
        L2 = S.LineCtx(L.i, L.key, q, tl)
        ctx.save(); ctx.translate(W / 2, H / 2 + 90); ctx.scale(0.74, 0.74); ctx.translate(-W / 2, -H / 2)
        S.SCENES[sp["lines"][peak][1]](ctx, th, L2)
        ctx.restore()
        K.watt(ctx, 185, 1615, 0.85, 0.3, mouth=0.6, mood="shocked", look=(0.6, -0.6), pose="up", lit=1.0)
        l1, l2 = sp["cover"]
        P.stamp(ctx, l1, 1.0, 0.0, W / 2, 400, S.fit(ctx, l1, 140, 980), P.YEL, box=P.INK, rot=-0.04)
        P.stamp(ctx, l2, 1.0, 0.0, W / 2, 575, S.fit(ctx, l2, 120, 980), P.WHITE, box=S.PINK, rot=0.03)
        P.brand_tag(ctx)
    def cover_v5(ctx):
        """Frame 0 (A1/A3): the hook's own visual (line 0, never the answer) + a rotating cover device:
        0 = Watt mid-reaction + teasing line, 1 = red arrow + circle on the hero element,
        2 = unfinished sentence (the cover lines are written as a fragment)."""
        tl = P._TL
        style = sp.get("cov") if sp.get("cov") is not None else item["num"] % 3
        P.background(ctx, 0.4, (0, 1, 2, 3, 4, 6, 7, 8)[item["num"] % 8], "burst")
        L = ctxs[0]; L.tl = tl
        q = dict(L.p); q.pop("st", None); q.pop("w", None)
        L2 = S.LineCtx(L.i, L.key, q, tl)
        th = tl.s(keys[0]) + 1.2
        ctx.save(); ctx.translate(W / 2, H / 2 + 90); ctx.scale(0.74, 0.74); ctx.translate(-W / 2, -H / 2)
        S.SCENES[sp["lines"][0][1]](ctx, th, L2)
        ctx.restore()
        F.fizz(ctx, 905, 1700, 0.95, 0.3, "shock" if style == 1 else "skeptic", (-1.0, -0.6))
        K.watt(ctx, 185, 1615, 0.85, 0.3, mouth=0.6, mood="shocked", look=(0.6, -0.6), pose="up", lit=1.0)
        if style == 1:
            ax, ay, r = sp.get("arrow", (540, 1006, 250))
            for col, wd in (((1, 1, 1), 26), ((0.93, 0.10, 0.14), 16)):
                ctx.set_line_width(wd); ctx.set_source_rgb(*col)
                ctx.arc(ax, ay, r, 0, 2 * math.pi); ctx.stroke()
            tx, ty = ax + (r + 30) * math.cos(math.radians(40)), ay + (r + 30) * math.sin(math.radians(40))
            bx, by = tx + 200, ty + 170
            ux, uy = tx - bx, ty - by; n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
            px, py = -uy, ux
            hx, hy = tx - ux * 80, ty - uy * 80
            for col, wd, ex in (((1, 1, 1), 46, 10), ((0.93, 0.10, 0.14), 30, 0)):
                ctx.set_source_rgb(*col); ctx.set_line_width(wd); ctx.set_line_cap(1)
                ctx.move_to(bx, by); ctx.line_to(hx, hy); ctx.stroke()
                ctx.move_to(tx + ux * ex, ty + uy * ex)
                ctx.line_to(hx + px * (58 + ex), hy + py * (58 + ex)); ctx.line_to(hx - px * (58 + ex), hy - py * (58 + ex))
                ctx.close_path(); ctx.fill()
        l1, l2 = sp["cover"]
        P.stamp(ctx, l1, 1.0, 0.0, W / 2, 400, S.fit(ctx, l1, 140, 980), P.YEL, box=P.INK, rot=-0.04)
        P.stamp(ctx, l2, 1.0, 0.0, W / 2, 575, S.fit(ctx, l2, 120, 980), P.WHITE, box=S.PINK, rot=0.03)
        P.brand_tag(ctx)

    ep.cover = cover
    ep.hit = hit
    if v5:
        ep.TAIL = 0.7                       # B1: no instrumental tail; the loop restarts quickly
        ep.NUDGE = NUDGES[item["num"] % len(NUDGES)]
    return ep


def ready(item):
    sp = item["spec"]
    return all(os.path.exists(os.path.join(P.VOX, f'{sp["id"]}_{i}.wav')) for i in range(len(sp["lines"])))


def render(item, out=OUT):
    """mp4 + cover jpg; the designed cover goes on the first frames."""
    os.makedirs(out, exist_ok=True)
    ep = build(item)
    mp4 = os.path.join(out, item["file"])
    P.render(ep, mp4)
    cov = mp4.replace(".mp4", "_cover.jpg")
    P.cover(ep, 1.0, cov)
    C.apply(mp4, cov, fresh=True)          # designed cover on the first frames (TikTok/IG cover)
    return mp4


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    sch = schedule()
    if cmd == "list":
        for it in sch:
            print(it["epid"], it["series"], it["publishAt"], it["file"], it["track"][1], "READY" if ready(it) else "-")
    elif cmd == "render":
        want = sys.argv[2:]
        for it in sch:
            if "all" not in want and it["epid"] not in want:
                continue
            if os.path.exists(os.path.join(OUT, it["file"])):
                continue
            if not ready(it):
                print("narration not ready:", it["epid"]); continue
            render(it)
