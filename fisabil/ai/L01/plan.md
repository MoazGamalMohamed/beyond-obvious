# Lecture 1: «خليّة واحدة تتعلّم» (one cell learns)

Question: how does a machine learn what nobody wrote into it? Three parts: what is it that learns, is its success guaranteed, where does it fail?

Chain of the lecture (head of every page): العَصَبون ← خطّ يفصل ← قاعدة التعلّم ← البرهان ← الحدود

Puzzle
Washington, July 1958: the IBM 704 of the Weather Bureau is shown 100 squares, on the left or on the right, and names the side of 97 of them; nobody wrote what "left" means.
We repeat it: 94 of 100; the mistakes come early and stop; the weights are a picture of the five squares it got wrong.

Steps
1. The neuron (العصبون). Original: a nerve cell with a threshold. Balance with two pans. Two clues (rain, exam) for one question (do they play tonight?). s = w1 x1 + w2 x2 + b, answer +1 if s > 0, otherwise -1. Assumption to remember: the clues are added.
2. All it knows is a line (خطّ يفصل). s = 0 is a line. Weight arrow at a right angle to it: w.d = 0 for every step d on the line; the meaning of w.d by Pythagoras (what is missing from the right angle), nickname «توافق السهمين». Points to yes. Distance |s|/|w|. Bias = the line slides. The lamp that never sleeps: b becomes a weight.
3. The rule (قاعدة التعلّم). After a mistake w <- w + y x. y s' = y s + |x|^2: the correction helps its own example. Three evenings by hand. The weights are the sum of the mistakes. Trap: a correction can spoil other examples.
4. The proof (البرهان). Unit arrow u with y u.x >= g. A traveller: advance u.w >= M g (drift), distance |w| <= R sqrt(M) (no better than a random walk, because y w.x <= 0 at every mistake). Advance <= distance (Cauchy-Schwarz, by Pythagoras). M <= (R/g)^2. Squares: g = 0.8, R^2 = 50, at most 78. What the theorem does not say.
5. The limits (الحدود). 38 neurons learn the next letter of Kalila wa-Dimna: 36 of 100, then «قال المن، المن، المن». Lamp on the stairs: four conditions contradict each other. 1969, the promise and the headlines. Three neurons do it, with weights written by hand: how do they learn? (Lecture 12)

Debts. New: the full name of the agreement of two arrows (Lecture 3), the size of s (Lecture 9), new examples and which line of the corridor (Lecture 10), how the neurons in the middle learn (Lecture 12).

Notation: x example, x1, x2 inputs; w weights, b bias; s weighted sum; y right answer, ŷ guess (+1 or -1); d step on the line; u unit arrow of a line that separates; g margin; R length of the longest example; M number of mistakes; h1, h2 answers of the two neurons in the middle. y s = «علامة الصحّة».
Colours: yes blue, no orange, weights yellow, the arrow u violet, wrong red, right green.

## Every spoken number and its source

| Line | Said | Source |
|---|---|---|
| 001-006 | summer of 1958, 100 squares, 97 right, "thirty to forty squares" | New York Times, July 1958, quoted in Olazaran 1993, p. 341 (paper cutting on the board) |
| 007 | a psychologist who turns thirty that week | Rosenblatt, born 11 July 1928 |
| 013 | wrong at 1, 2, 3, 6, 7 | sim/leftright.py, picture run (95 of 100) |
| 014 | 400 repetitions, about 94 | leftright.py: 93.6 |
| 015, 016 | twenty runs of 200 000, never more than eleven | forever.py: 5 to 11 |
| 022 | with fixed random wires 92 | leftright.py: 91.8 (100 runs) |
| 102 | 86 billion nerve cells | Azevedo et al., J. Comp. Neurol. 513, 532 (2009) |
| 105 | 1943 | McCulloch, Pitts, Bull. Math. Biophys. 5, 115 |
| 128-130 | weights -1, -3, bias 2 | our example |
| 314-322 | the three evenings | hand.py |
| 325 | 1, 2, 0 wrong evenings | hand.py |
| 327 | sixty points, the mistakes fall and rise | converge.py, picture set |
| 418, 420 | R sqrt(M); the step never continues the old way | proof in the notes |
| 419 | 100 steps, about ten | random walk, proof in the notes; limits.py: 10.1 |
| 426 | Novikoff 1962 | Proc. Symp. Math. Theory of Automata 12, 615; proof shown from Mohri, Rostamizadeh, arXiv:1305.0208 |
| 430-434 | 1/20, 0.8, 50, 78 | (49 + 1)/0.8^2 = 78.1 |
| 436 | stopped after 25 | converge.py |
| 437, 438 | 480 sets, half below 6 % | converge.py: median 5.2 % |
| 440 | last mistake after more than 2800 squares | forever.py: 2841 |
| 503 | more than 200 000 letters | kalila.txt: 231 746 signs |
| 504 | 38 signs | letters.py |
| 507, 508 | 36 of 100; always the space: 19 | letters.py: 35.9 %, 19.4 % |
| 509 | the heaviest weights against ة: a space one or two places before | letters.py: -11.4, -11.9 |
| 511-513 | what it writes | letters.py, averaged weights |
| 520 | the weights come back every round | hand.py |
| 528 | 1969 | Minsky, Papert, Perceptrons |
| 529 | "walk, talk, see, write, reproduce itself and be conscious of its existence" | New York Times 1958, in Olazaran 1993, p. 341 |
| 530 | the funding of Rosenblatt's projects was cut | Olazaran 1993, pp. 377, 385 |
| 536 | 1986; Nobel Prize in Physics 2024 | Rumelhart, Hinton, Williams, Nature 323, 533; Hinton shares it with J. Hopfield |
| 619 | 2026, Notices of the AMS | T. Griffiths, Notices 73 (5), 395 |

Our choices, said in the film: the size of the squares (4 to 7 points) and the neuron that looks at the points themselves (Rosenblatt had fixed random wires in between: tried too).

Do not claim: a learning rate matters here (from zero it does not, problem 4); every correction lowers the number of mistakes (false, line 325); the ceiling predicts the usual number (it does not, 438); most money left the field because of the book of 1969 (the historian rejects this simple version).

Simulations: leftright.py, forever.py, converge.py, hand.py, letters.py, limits.py; see CODE_README.md.
