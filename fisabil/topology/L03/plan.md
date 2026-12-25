# Lecture 3 «السكيرميون: عقدة في مغناطيس» : plan of the pictures (script.txt holds the words)

Question: how does a magnet hide a field that only the electron feels? Hero: the ball of directions and the cloth that covers it.
Logic chain on every board page: «السهم يتحرّر» ← «كم تغطية؟» ← «ثمن التغطية: 4πJ» ← «الإلكترون يعدّ» ← «تتحرّك وتموت».
Colours as before: gold = the integer (Q), cyan = curve and English names, red = the zero and the arrow that looks down, green = physics, violet = field, orange = price, white = proof.
One name per object: السهم **m**, كرة الجهات ball of directions, الارتفاع m_z, التغطية covering, عدد التغطيات Q, العقدة the knot (skyrmion), الصلابة J, اللولب D (Dzyaloshinskii-Moriya), المجال B, المجال الناشئ B_e.

## Symbols (film, notes, code)
m unit vector of the arrow; θ in-plane angle; β angle from the vertical (m_z = cos β); r, φ place; n turns of the shadow; Q covering number; J stiffness; D screw; b = price of the field per area (b = D²/J at B = B_D, the natural field);
L_D = 2πJ/D pitch of the screw; R radius (circle with m_z = 0); Ω area on the ball; γ phase; Φ flux; B_e emergent field; R_0 normal Hall constant; P polarization; p_y sideways momentum; L_y width of the wave; V velocity of the knot;
α damping; G = ∫(∂_x m)²; F push; a lattice spacing.

| Lines | Picture | Source |
|---|---|---|
| 001-002 | the vortex of Lecture 2 with its red zero; the arrows of the core stand up; where is the 1? | board |
| 003-010 | crystal of MnSi on a cold finger, current, field; Hall balance; temperature-field map with the small pocket (own drawing after Fig. 1 of the Hall paper); extra signal at five temperatures; card: "the sign of the signal is opposite to the normal Hall effect", card: "the magnetization in the A-phase does not show an additional ferromagnetic contribution" | arXiv:0902.1933 |
| 011-013 | neutrons run through the crystal, six spots light up; next to it the vortex lattice of Lecture 2; card with the six spots, p. 16 | arXiv:0902.1968 |
| 014-015 | question, five steps | board |
| 101-107 | head from behind with one hair that stands; arrow gets the third direction; all arrows moved to one point, heads draw the ball; poles and equator | 3D |
| 108-113 | rope around the equator, goat pulls; around the pole it holds (Lecture 1), on the smooth ball it slides over the top; rim arrows rise, shadow shrinks, length stays 1 | 3D + board |
| 114-116 | ledger: promise of Lecture 2 kept; rim asked, sheet not asked | board |
| 201-205 | core down, far up; the rim goes to one point; bag with a string; the ball dressed (sheet of arrows rolls up around the ball) | 3D |
| 206-210 | small square, two moves on the skin of the ball, cross product, sign = face or back; Q = (1/4π)∫ m·(∂_x m × ∂_y m) dx dy | board |
| 211-218 | Archimedes: sphere in its cylinder, belts of equal area; area = dθ dm_z; 2π × 2 = 4π; sign: Q = −1; name; Skyrme 1961/62 | board, Cicero Tusc. V 64-66 |
| 219-225 | layers over a point: a hem would be needed; fold = +1 −1; count at the south pole; the shadow winds around it: Q = −Σ n | board |
| 226-229 | derivative under the integral: flat box, volume 0; the rest reads the rim | board |
| 230-231 | triangles on the ball; film: chaos cooled, Q in every picture | magnet.py relax |
| 232-234 | half: core up, rim in the plane; hem on the equator | board |
| 301-308 | E = (J/2)∫…; quarter turn, square ≥ 0, opened: E ≥ 4πJ|Q|; compare with the logarithm of the vortex | board |
| 3081-3082 | film: arrows from chaos with only J; the price against time next to |Q|, it rests at 4πJ × 2 and 4πJ × 1, each knot that disappears is one step down | magnet.py bound (staircase) |
| 309-312 | twice as large: slope half, square quarter, area four times; film: it shrinks and falls between four atoms; curve E(size) = 4πJ(1 − a²/6 size²) | magnet.py bound |
| 313-318 | hand and mirror hand, spiral staircase; +R, −R², tug of war with the goat; one cheapest size | board |
| 319-323 | film: cooling into the lattice; Fourier transform = six spots; card of the electron microscope (90 nm); cone against knots, thick crystal and thin film; radius against field: points on the curve of the radial equation, Q flat | magnet.py relax, profile; Yu 2010 |
| 401-407 | electron with its arrow as a compass needle; loop on the ball; pen carried over an octant turns a quarter turn; γ = Ω/2; ledger: Lecture 5 | 3D, electron.py turn |
| 408-412 | flux around a loop (Lecture 1); 2π = eΦ/ħ → Φ = h/e; B_e = (h/e)/cell = 13 T against 3 T | board |
| 413-418 | pocket = knots = field; core against the field: minus; cards: 2.5 T and its correction (−13.15 T, factor 5); flux protected, resistance not | arXiv:1404.3734 |
| 419-424 | film: wave over the knot, deflected; p_y L_y/h against Q: −2, −1, 0, 1 on one line; knot in an opposite knot: 0 | electron.py kick, look |
| 501-504 | reaction; spinning top; F = 4πQ V sideways; free kick in football; sign of Q chooses the side | cartoon, move.py |
| 505-507 | wire with an edge; two layers, straight; card of the Grenoble paper (900 m/s) | move.py, Science 384, 307 |
| 508-514 | crystal from the side: thread, cut, zero at the cut, arrows in all directions; zip on the surface | 3D, Science 340, 1076 |
| 515-517 | film: the field rises, R falls, Q flat, then one jump | magnet.py death |
| 601-623 | whole board, three ideas, ledger, three questions, four papers (the fourth with its comment and our mesh test), ball with two poles: next lecture | board, move.py mesh |

Notes: every proof with its conditions (integer by layers and by the variation, lower bound, no size without a screw, radial equation, phase = half the area by the sphere's triangles as a borrowed line with the lattice identity, kick = hQ/L_y, Thiele equation, mesh error).
