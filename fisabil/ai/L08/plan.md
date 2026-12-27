# Lecture 8: a mountain in the fog (gradient descent)
Message: the slope says where, the curvature says how far. The wall of the step is 2 / (largest curvature); a real network walks along that wall.
Order: puzzle (0.49 arrives, 0.50 explodes on Hubble's loss) - one parameter, factor 1 - eta lambda, wall, guarantee for smooth mountains - two parameters, eigenvalues, the wall found, condition number, units, scaling - heavy ball, Newton, critical damping, root of kappa - one example by lot, small batch, tremble, cooling - saddles, edge of stability - board.
Debts paid: big step and hidden valleys (L4), limit of eta in many valleys (L5), .046 (problem video 2), no formula for the bottom (L7). Open: why the square (L9), a step for every parameter (deep networks, Adam).

## Sources, with the exact part
- J. Cohen et al., ICLR 2021, arXiv:2103.00065v3: title and Figure 1, p. 1; names "progressive sharpening", "Edge of Stability".
- A. Damian, E. Nichani, J. D. Lee, arXiv:2209.15594 (ICLR 2023): why it does not explode (the cubic term pushes towards smaller curvature). J. Cohen et al., arXiv:2410.24206 (ICLR 2025): averaged motion at the edge.
- B. T. Polyak (1964), heavy ball. H. Robbins, S. Monro (1951), the two conditions; the modern form of its conditions.
- Y. Dauphin et al., arXiv:1406.2572: saddles in high dimension.
- Digits: MADBase.

## Numbers and the program that makes them
descent.py: 4.07, .39, .4918, 960, 421 steps to 1e12, -1.847, 36, 155, 10, 45, 3454, 204. dice.py: 43.1, .046, .24, .85, .99, .70, .13, 375, 83 and 84. saddle.py: 50 %, 15 %, 4 in a million (85 of 20 million). edge.py: 5.02, 2.51, 25450 parameters.

## Do not claim
- that small batches always win: on 12000 pictures seen once, with eta = 1 / lambda_max for the full step and a quarter of it for the batch.
- that the ball always needs the root of kappa: with the best eta and beta, on a bowl.
- that the mountain of a network is random: near a deep bottom upward directions are far more common than in the toy.
- that descent never ends at a saddle: from almost every start it does not (Lee et al. 2016); it can take long.
- that 2 / eta holds for small batches: the sharpness is then lower and has no sharp limit (Cohen et al., section 6).
- that every network reaches the edge: with a small step (.2 here) it had not reached it after 6000 steps.
- that lower curvature means better answers on new pictures.
