# Problem session 2: in the workshop of the amusement park (code)

One command makes every number, every figure and the written solutions:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and solutions from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

`sim/workshop.py` holds ten separate tests, one for each problem. The numbers of a problem stand at the beginning of its test. No test uses the formula that it tests; the comparison comes in the last line (`near(...)` stops the program if they disagree).

| Test | How the computer finds the answer | Result | Formula |
|---|---|---|---|
| 1 lift | balance of forces and torques in every joint of every bar | F/W = 17.0 at 10 deg | 3/tan(alpha) |
| 2 mirror | Newton's law for a bead on a turning wire; rays reflected at the surface | rests at every place, 8.0 s for f = 8 m | z = Omega^2 x^2/2g, f = g/2 Omega^2 |
| 3 chairs | Newton's law for a body on a stiff chain with a little friction, until it settles | 45 deg at 1.31 rad/s | tan(theta) = Omega^2 (d + l sin(theta))/g |
| 4 pulley | stiff spring for the rope | 15 N, 3.00 kg | 2 m1 m2 g/(m1+m2) |
| 5 ladder | wall and floor push with stiff springs and never pull | leaves at 0.667 of the height | 2/3 |
| 6 loop | track that pushes and never pulls, friction at the contact | 2.50 R sliding, 2.70 R rolling | 5/2 and 27/10 |
| 7 reel | friction at the floor, rolling is not put in | turns round at 60.0 deg | cos(alpha) = r/R |
| 8 balls | moment of inertia from random points, race with friction | 0.667 and 0.400, gap 0.32 m | 2/3 and 2/5 |
| 9 truck | small steps of the two velocities | 0.202 m and 0.050 m | d^2/4 rho |
| 10 ball | many small turns about the point of contact | 120 deg | rotation by a third of a turn |
