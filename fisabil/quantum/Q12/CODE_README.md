# Lecture 12: the whole is known, its parts are random (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/recipes.py | single measurements on qubits from four sources, on one half of a pair, and on two copies | the sources S, the angles g, the number of runs N |
| sim/bath.py | the Schroedinger equation of one qubit together with n spins around it | n, the coupling J, the field, the times T |
| sim/twins.py | the Schroedinger equation of six atoms on six sites; the hot body with the same energy; two equal rows laid side by side | J, U, the numbers of atoms N and sites L |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The programs draw their results from the squares of the amplitudes of the state of the WHOLE. The formulas for the purity, the coherence and the length of the Bloch vector are used in figs.py only, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| averages of the three mixed sources, 40000 runs | below 0.013 | 0 (statistical error 0.005) |
| first half of the pair at gamma = 30 degrees, second half measured along z / along x | 0.500 / 0.499 | cos 60 degrees = 0.5 |
| two copies of half a Bell pair: how often the state (01 - 10)/sqrt2 | 0.252 | 1/4 |
| coherence with one spin | returns completely | abs(cos g t) |
| coherence with nine spins | returns less than 0.15 | product of nine different numbers |
| states of six atoms on six sites | 462 | 11!/(5! 6!) = 462 |
| entropy of the whole row | 0 | 0 |
| temperature of the hot body | kT = 3.8 J | 3.8 J in the paper (Kaufman et al.) |
| atoms on one site, row against hot body | differ by less than 0.02 | no exact law |
| even minus odd, against the purity from the state | equal to 1e-15 | equal |

Symbols: rho density matrix, r Bloch vector, gamma angle of the pair, c coherence, g coupling, S and S_2 entropies (twins.json stores natural logarithms, figs.py turns them into bits), L number of sites of the part, m number of atoms on one site.
