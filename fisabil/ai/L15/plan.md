# Lecture 15: convolution, a neuron whose input is a small patch
Message: what you know about the world, put it into the network; symmetry imposes the shared weights.
Order: puzzle (Hubel and Wiesel's cat) - an edge, two weights = derivative, the filter at every place, its maps, names - symmetry on a ring: WT = TW, twelve free weights, waves - a five in noise, matched filter, gravitational waves, the price of many places - max pooling (simple and complex cells), learning, the network, moved digits - limits: arrangement; a wrong symmetry; 69 times more products; layers - board.
Debt paid: a neuron that does not care about the place (L13). Open: a network that knows how the pieces fit together (L16).

## Sources, with the exact part
- Hubel, Nobel Lecture 1981 (nobelprize.org): the slide's edge; "The response had nothing to do with the black dot."; "For 3 or 4 hours we got absolutely nowhere."; the complex cell: the line "works anywhere in the receptive field".
- LIGO and Virgo, PRL 116, 061102 (2016), abstract: "matched-filter signal-to-noise ratio of 24".
- Fukushima, Biol. Cybern. 36, 193 (1980); LeCun et al., Neural Comput. 1, 541 (1989): title and year; Fukushima abstract: S-cells similar to simple cells, C-cells similar to complex cells.

## Do not claim
- that symmetry makes the patch small: symmetry gives equal weights, locality is a second choice (notes, section 2).
- that the noise in the page is like the noise of LIGO's detectors: theirs is coloured and is levelled first. The wave on the board is a drawing, and says so.
- that the five is always found above sqrt(2 ln M) and never below: it is a slope, not a step (figure 3).
- that fewer parameters mean less computing: 69 times more products (problem 2).
- that convolution alone gives invariance: it moves with the picture; the maximum gives invariance.
- that LeCun's or Fukushima's network is this one: theirs have layers, and neither took the maximum over the whole page.
- 1.5 % was measured on the test envelope once; nothing was chosen with it. The moved digits use its first 2000 pictures (1.0 %).
