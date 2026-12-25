# Lecture 2 «الدوّامة: عيب لا يُمحى» : plan of the pictures (script.txt holds the words)

Question: can matter change suddenly although no order ever appears in it? Hero: one zero of the arrow.
Logic chain on every board page: «قفزة بلا نظام» ← «الأمواج لا تكفي» ← «ثمن الصفر: لوغاريتم» ← «الحرارة تدفعه» ← «خطّ واحد» ← «في الموصل الفائق».
Colours as in Lecture 1: gold = the integer (+1 vortex), cyan = the curve and the −1 vortex, red = the zero, green = physics, violet = field and noise, white = proof.
One name per object: السهم arrow, التدرّج gradient, الصلابة stiffness (J, measured J_s), الدوّامة vortex, الزوج pair, الثمن energy.

| Lines | Picture | Source |
|---|---|---|
| 001-002 | the ring of Lecture 1, the zero in its hole; the hole slides into the metal | s5 of Lecture 1 |
| 003-007 | 3D lab in the cold: a small cylinder on a thin rod twists left and right, wrapped foil, a film of helium on it (cut-away: atoms stuck to the wall turn with it; when cold a part slides) | new film scene |
| 008-012 | period against temperature drawn live: falls smoothly?  no, it jumps; five thicknesses, five jumps; divide: one line. Card: abstract of Bishop and Reppy with ρ_s(T_c⁻) = 8π k_B (m/h)² T_c marked; Nobel lecture of Kosterlitz, "the experimental data were obtained and plotted before the authors were aware of our theoretical prediction" | PRL 40, 1727; Nobel 2016 |
| 013-017 | arrows that never line up; the question on the board; the five steps | sim warm |
| 101-107 | 3D wheat field at sunset, every ear leans; zoom out, ears become arrows on the board; two arrows and the price curve −J cos | new film scene |
| 108-112 | ring with the wave → sheet of arrows; magnet layer; formula E = (J/2)∫|∇θ|² with every sign explained; the line stays on the board to the end | board |
| 113-118 | wind over the wheat (long waves); whisper game: a row of children, a sentence that changes; then a crowd; then a sheet | cartoon |
| 119-125 | equipartition, height² ~ 1/k², sum over waves = ln; simulated agreement against r on log axes, straight lines | corr.json |
| 126-127 | a wave is ironed flat like a shirt; a whorl is not | board |
| 201-208 | crop circle from above, the goat of Lecture 1 on her rope has trampled it; head from behind with a whorl, a comb pushes it around; walk round the centre, the arrow turns once; the centre is red | film + cartoon |
| 209-215 | ring of radius r, slope 1/r, price πJ dr/r, sum = πJ ln(L/a); rings that double: each pays the same | board |
| 216-219 | two opposite whorls; far arrows calm; the rope between them | sim |
| 220-224 | relaxed vortex on the lattice, points on the line of slope π; pause question n = 2 | vortex.json disc |
| 301-306 | grave of Boltzmann in Vienna with S = k log W (drawn); squares where the zero can stand, counted; two logarithms side by side | board |
| 307-312 | F = (πJ − 2k_BT) ln(L/a): the bracket turns from green to red; Kosterlitz and Thouless 1973, the exact lines of the paper | J. Phys. C 6, 1181 |
| 313-317 | ball room: couples hold hands, the hall heats up, hands slip; cross-fade to the Monte Carlo film with pairs joined by a thread | warm.npz |
| 318-321 | question: price ~ length, price constant, price ~ log: three balances | board |
| 401-409 | the field is twisted by its ends; one vortex crosses and wipes out one turn (same curve as the phase slip of Lecture 1); J_s against T: meets the line and falls | mc.json |
| 410-417 | bracket at the border → ρ_s/T_c = 8π k_B (m/h)²: thickness crossed out, wall crossed out; the line and the points (figure of the Nobel lecture, marked) ; π from the turn, 2 from the plane | Nobel 2016 Fig. 3 |
| 418-421 | curves for L = 8 to 128 get steeper; pause question; the ledger opens at «التيّار لا يسير في العمق» | mc.json |
| 501-509 | London on the board; the field dies in the metal; red stamp «سُدّد» | sheet.npz |
| 510-515 | vortex with field thread; far circle: j = 0, flux h/2e; the price stops at λ | vortex.json gl |
| 516-520 | the square in a rising field, vortices enter one by one and line up; MRI wire: dirt holds them | sheet.npz |
| 601-623 | whole board, three ideas with their pictures, ledger, three questions, three papers, arrow lifts out of the plane | board |

Notes: notes/notes.tex (full proofs: Mermin-Wagner by McBryan and Spencer, lower bound for a vortex, pair energy, stiffness formula, Kosterlitz flow, London with a bound for any shape, H_c1), notes/figs.py.
Open: run sim/xy.py, sim/vortex.py, sim/sheet.py; put numbers into the notes; fetch the exact lines of Kosterlitz and Thouless 1973; ask lint.py again after every change of the script.
