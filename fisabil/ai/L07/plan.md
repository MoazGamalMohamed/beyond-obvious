# Lecture 7: linear regression: how to find the best line, and when to trust it
Message: learning finds the best parameters for the data it is given. The loss compares the predictions with the data, not with the truth, so a systematic error of the data goes into the best line and the loss does not reveal it.
Order: puzzle (1929, 2 billion years) - three elements (data, model, loss) - the choice of the loss (mean, median, springs) - two conditions, formula, one minimum (convex) - Hubble's data: 454, then 465 with the motion of the Sun by the normal equations - three tests and a warning - the systematic error of the distances - board.
Debts paid: none new. Debts made: why the square (L9), no formula for the minimum (L8).

## Sources, with the exact part
- E. Hubble, PNAS 15, 168 (1929): table 1 p. 169; equation and results p. 170; mean residuals p. 171; figure p. 172; NGC 7619 p. 173.
- W. L. Freedman et al., ApJ 553, 47 (2001), arXiv:astro-ph/0012376: table of 36 SNe Ia, slope 71 from them, 72 +- 8 combined.
- H0DN Collaboration, A&A 708, A166 (2026), doi 10.1051/0004-6361/202557993, CC BY: 73.50 +- 0.81 against 67.24 +- 0.35, 7.1 sigma.
- F. J. Anscombe, Am. Stat. 27, 17 (1973). A. M. Legendre (1805), appendix. G. Lemaitre (1927): the relation from general relativity, two years earlier (in the notes).
- Two kinds of Cepheids: W. Baade, PASP 68, 5 (1956); AIP history page "hubble-distance-double". Gas clouds taken for stars: A. Sandage, ApJ 127, 513 (1958).

## Numbers and the program that makes them
fit.py: 454, -41, 223, 465, 150, 728, 71, ages 2.1 and 13.6 billion years, distances times 7. trust.py: 337 to 584, 7.8 Mpc. data.py: tables.

## Do not claim
- that Hubble himself said the universe expands (he mentioned the de Sitter effect, with care); the script says physicists read it in the line.
- that his +-50 is our standard deviation (ours is 56, probable error 38).
- that the constant term is really positive or negative (-41 +- 83 alone, +17 +- 80 with the Sun).
- that the redshift of galaxies is exactly a Doppler effect (notes, section 1).
- that 7 is an exact factor: 454/72 = 6.3, single galaxies 2.9 to 14.9.
- the bootstrap assumes independent rows; the last four galaxies are one cluster (notes, section 5.1).
