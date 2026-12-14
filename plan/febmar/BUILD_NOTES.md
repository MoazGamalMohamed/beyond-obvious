# Feb–Mar build notes — CTA / follow·subscribe (moaz, Dec 14 2026)

moaz: "I would smartly add follow or subscribe to the new videos." Applies to EVERY new BO + WL Feb–Mar short (don't re-render anything already built). Make it feel natural, never tacked on. This sharpens VIRAL_PLAYBOOK D2.

## The rule, per short
1. **Payoff first.** The surprise/answer lands clean. Nothing steps on the reveal.
2. **Then a brief ~1–2 s follow nudge, tied to a reason** (the end card, placed right AFTER the payoff, cleared before the loop):
   - **Beyond Obvious** — Pip/Noodle aside: "Follow — a new *beyond obvious* every day." (reason = the daily cadence).
   - **What If Lab** — Watt flicks on: "Follow for a new *what if* every day." (reason = daily cadence).
   - Keep it one short line + the brand's + chip; no "please subscribe," no begging.
3. **Platform-aware verb** (poster/caption + the spoken endcard line where the engine allows):
   - **YouTube** → "**Subscribe** — a new one every day" (+ #shorts). 
   - **TikTok / Instagram / Facebook / Threads** → "**Follow** …".
   The engines already draw the end-card chip; the daily poster swaps the verb per platform from the schedule item (add `cta_verb` fallback: subscribe on YT, follow elsewhere).
4. **Open loop.** End card teases the next episode (slate `next_tease`): BO A→next day; WL A→same-day B, B→next-day A. The curiosity hook for the next one holds on the last frame.
5. **Pinned first comment = a question** (slate `first_comment`), inviting replies. **Never a link** (links in comments don't aid discovery and can suppress reach on TikTok/IG). Daily ops pins where the platform allows.

## Why
Reach isn't converting to followers yet (esp. TikTok For-You). Retention is what the algorithm ranks on, so the nudge stays short and sits after the payoff; the open loop + question comment do the conversion work without costing watch time.

Spec source: VIRAL_PLAYBOOK.md D2/D3 + memory [[comment-response-mandate]], the Dec 8 CTA decision, and this Dec 14 reinforcement.
