# Lecture 3: «المصفوفات» (matrices)

Question: what was missing in John Dalton's eye? One row of a table of nine numbers. Three parts: what does a table do to arrows, when can we go back, how do we measure the agreement of two arrows?

Chain (head of every page): الجدول يحرّك السهام ← آلتان في صفّ ← ما لا رجعة فيه ← توافق السهمين ← عَصَبونات في جدول

Steps
1. The table moves arrows. Three sentences become nine numbers; rows compute, columns say where the simple arrows go; every linear transformation is a table (proof); stretch, rotation, reflection, shear, projection.
2. Two machines in a row. Columns of the product (proof); order, read from right to left; Cayley's sentence; row by column; the law of the sum of two angles falls out; the square root of minus one.
3. No way back. Inverse; determinant = how many times areas grow; determinants multiply; determinant zero: a lost arrow k (proof). Dalton's eye = two rows, k = (4, -5, 0); pink and bluish green are one colour; M = T^-1 D T shows it; M M = M; glasses cannot return a number that nobody measured; DNA in 1995.
4. Agreement. Two ways to the third side (proof): a.b = |a||b| cos; shadow times length; work; cosine similarity; the reader of Lecture 2 with faint ink falls from 88 to 55, the angle stays at 87.
5. Neurons in a table. Every row is a neuron, the table is a layer; ten answers at one stroke; a hundred tables are one table (proof), the bias does not help; what bends the line? (debt: Lecture 11).

| Line | Said | Source |
|---|---|---|
| 1-3 | autumn 1792, by day sky-blue, by candle light red; others pink and no change; his brother agreed | Dalton, Mem. Lit. Philos. Soc. Manchester 5, 28 (1798), read 31 Oct 1794 |
| 5, 6 | blue liquid; died 27 July 1844, eye opened the next day, clear | Hunt et al. 1995; hekint.org; Mollon |
| 103, 104 | rounded table | dalton.py: .480 .705 .065 / .086 .886 .116 / 0 .019 .787 |
| 106, 210, 313 | Cayley 1858: three equations and a table (p. 17), not commutative (p. 21), no inverse when the determinant vanishes (p. 22) | Phil. Trans. R. Soc. 148, 17 (1858); the word matrix: Sylvester 1850 (said in the notes) |
| 210 | 67 years later: 1925 | Born, Jordan, Z. Phys. 34, 858 (1925) |
| 317 | 33 and 12, the others equal | dalton.py |
| 318, 320 | pink (230, 100, 200) and bluish green (1, 180, 196), both (154, 154, 198) for Dalton | dalton.py with the table of Vienot, Brettel, Mollon, Color Res. Appl. 24, 243 (1999) |
| 324, 325 | 1995, gene of the long cone found, of the middle one not | Hunt, Dulai, Bowmaker, Mollon, Science 267, 984 (1995) |
| 415-419 | 88 to 55; 87 at every ink; no answer changed | agree.py: 88.27, 54.64, 86.59 %, 0 |
| 421 | closest ghosts 6 and 9 | agree.py: 0.822 |
| 511 | 50816 and 7840 numbers | agree.py |

Our choices, said in the film: rounded numbers; "suppose that his eye has no middle cone"; the table of words is a drawing, not a computation.

Do not claim: that we see what Dalton felt (only which colours were one for him); that coloured glasses do nothing (they change the light and may part one pair and join another); that the angle is always better than the distance; that matrices were first named by Cayley.
