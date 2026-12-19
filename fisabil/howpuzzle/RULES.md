# Line 6 (standard Arabic how-it's-built + puzzle): every error moaz caught, and what now stops it

`script_lint.py` runs first in `voice_gate.sh` and refuses a script that repeats one of these. `ear.py` (two
phoneme listeners) then checks the voice, and `noise_scan.py` checks the frames.

## Voice and grammar
| moaz's note | cause | rule now |
|---|---|---|
| "no sound or pronunciation mistakes at all" (v1) | unvowelled script, guessed readings | every word fully vowelled; reference diacritizer + two listeners |
| sound "heavy" (v2) | tempo stretch | no stretch; edge rate +6%; voice EQ |
| «يعني», «فيديو», «تشفط» not standard (v2) | colloquial words | COLLOQUIAL list in the lint |
| «ألواحًا»: hamza with fatha + tanween (v2) | voice drops mid-sentence tanween, swallows hamza | no tanween without a pause after it (lint) |
| after «من» and any preposition: kasra (v2, v3) | voice drops the last vowel before . ! ؟ … | lint checks the noun's vowel; vo.spoken() keeps kasra (comma mid-line, throw-away «، وَ» tail at line end) |
| «جافًّا», «طنًّا» need tanween (v4) | shadda + tanween is garbled («طُنَنَّا») | lint refuses shadda + tanween; reword |
| «نيويورك» worse than before (v4) | bare foreign name | names fully vowelled («نِيُويُورْكْ»), unless both listeners proved the bare spelling |
| pause inside «ثمانية… ونصف» (v4) | «...» inside one number phrase | lint refuses a pause inside one number |

## Picture
| note | cause | rule now |
|---|---|---|
| decorative specks/bubbles look like noise (v2) | random decoration | no decoration that does not explain something |
| checker strip on the counter, dashed lines in the caisson (v3) | coplanar faces (z-fighting) | offsets; cavity + specular off |
| more seams found by scan (v4) | separate objects tiling one solid (outline per object) | one object per solid (boolean cut, K.join) |

## Music
| note | rule now |
|---|---|
| not hooking / heavy / not liked (v1-v3) | bright, catchy tracks only |
| same tune the whole video (v4) | shape the music to the story |
| several tracks felt incoherent (v5): "use one music but use it smart" | ONE track per episode, shaped by `music_moves`: muffle (problem, tension, thinking time), dead stop before the reveal, back full + lifted on the payoff |

## Speed
Fixes re-voice only the changed lines; pictures render on GitHub in parallel (`fisabil_hp_render.yml`).
| picture | Dec 19 | A FAST boolean whose cutter pokes out through the cut face rendered the cutter as a solid chalk cylinder that hid the machines (Channel Tunnel section). | Use solver EXACT for cutters that cross a visible face; check one full-size still of every boolean shot. |
| picture | Dec 19 | Land top slab and land box shared their top face (z = 5) → speckled moire on the cliffs. | Never stack boxes with a shared face: offset the cap or join the pieces. |
| picture | Dec 19 | A full tunnel tube hides people when the camera is outside it. | Character shots in tunnels use the open (back-half) cut-away, camera on the open side. |
