# Extras growth rules (moaz, Dec 8 2026) - apply to every NEW ultra-short and IZ motivational song from February 2027

Already-built clips (Dec + Jan) are not redone. Each engine keeps a switch for the old behaviour.

1. **Follow nudge right after the payoff, tied to a reason, about 1.5 s.** The clip then loops or ends as before.
   | Engine | Default text | Where / how long | Turn off / override |
   |---|---|---|---|
   | BO micro (`bo/bo_nb.py` + `bo/bo_micro_kit.py`) | "New weird fact every day" + red follow button | caption line (y 1330), last 1.5 s, tail 1.3 s | `META = dict(..., **K.NUDGE)`; `nudge="Next: ..."` |
   | WL micro (`wl/wl_micro.py` + `wl/wl_pop.py`) | "New experiment every day" | caption line (y 1520), last 1.5 s, tail 1.3 s | spec `nudge`; `legacy_loop=True` = old tight loop |
   | IZ ultra (`iz/iz_micro.py`) | "New idiom every day" | above the sung captions (y 1405), last 1.5 s of the loop, after the meaning lands | env `IZ_NUDGE="..."`, `IZ_NUDGE=""` = off |
   | IZ motivational (`iz_motivational_photo.py`) | "A new song every Sunday" / "Follow for the next one" | under the lyric/title line after the last sung line, ~1.5-2 s before the fade | film `"next": "<title>"` -> "Next Sunday: <title>" / "Follow so you don't miss it"; `"nudge": []` = off |
2. **Open loop:** where the next clip of the same brand is known, the nudge teases it ("Next: why the sea is salty", "Next Sunday: <title>"). Never promise a date that the schedule doesn't hold.
3. **First comment:** every manifest entry carries `first_comment`: a question or a tease, never a subscribe or follow link. Daily-ops posts it (and pins it where the platform allows). `extras_growth.py` has the per-brand defaults.
