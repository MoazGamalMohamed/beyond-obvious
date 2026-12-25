"""cards.py OUT.json : the cuttings shown on the board of Lecture 3 (card.js).
Real cuttings from the arXiv versions: Neubauer et al. 2009 (0902.1933), Muehlbauer et al. 2009 (0902.1968), Ritz et al. 2013 (1404.3734), Pham et al. 2024 (2404.13017), Jin et al. 2024 (2407.03959) and the
comment on it, Bechler and Masell 2026 (2610.22486). Papers without a free PDF: the sentence itself, word for word, set in type with its full reference. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDFs in $PDFS/l3 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards as C


def column(k, pdf, parts, phrases, lo, hi, **o):                         # a passage in one column of a page: only the words between lo and hi (shares of the width)
    w = C.words; C.words = lambda f, p: [x for x in w(f, p) if lo < x[1] < hi]; passage(k, pdf, parts, phrases, **o); C.words = w


HALF = lambda f, p, ph: (0, .5) if lines_of(words(f'l3/{f}.pdf', p), ph)[0][0] < .5 else (.5, 1)      # the column in which a sentence begins
quote('ktnot', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      'This type of phase transition cannot occur in a superconductor nor in a Heisenberg ferromagnet.', ['nor in a Heisenberg ferromagnet'])
quote('skyrme', 13, 'Nuclear Physics 31, 556', '1962', '', 'T. H. R. Skyrme', 'A Unified Field Theory of Mesons and Baryons', ['Mesons and Baryons'])
quote('bp', 11, 'JETP Letters 22, 245', '1975', '', 'A. A. Belavin and A. M. Polyakov', 'Metastable States of Two-Dimensional Isotropic Ferromagnets', ['Two-Dimensional Isotropic Ferromagnets'])
cut('six', 'l3/0902.1968.pdf', 16, (.272, .433, .502, .563), [], 400)
passage('cone', 'l3/0902.1968.pdf', (8, 'One also has to take into account', 'always has the lowest energy'), ['this conical phase always has the lowest energy'])
YU = ('Nature 465, 901', '17 June 2010', 'Real-space observation of a two-dimensional skyrmion crystal', 'X. Z. Yu, Y. Onose, N. Kanazawa, J. H. Park, J. H. Han, Y. Matsui, N. Nagaosa and Y. Tokura')
quote('yu', 13, *YU, 'With a magnetic field of 50--70 mT applied normal to the film, we observe skyrmions in the form of a hexagonal arrangement of swirling spin textures, with a lattice spacing of 90 nm.', ['we observe skyrmions', 'a lattice spacing of 90 nm'])
quote('yu2', 13, *YU, 'In this two-dimensional case, the skyrmion crystal seems very stable and appears over a wide range of the phase diagram, including near zero temperature.', ['appears over a wide range of the phase diagram'])
column('hallsign', 'l3/0902.1933.pdf', (3, 'The key features of', 'opposite to the normal Hall effect'), ['the sign of the signal is opposite to the normal Hall effect'], *HALF('0902.1933', 3, 'The key features of'))
column('ritz', 'l3/1404.3734.pdf', (4, 'We note that the same expression', 'was stated in this'), ['due to an unfortunate calculational mistake', ('a five times', 'smaller value for'), '2.5 T'], *HALF('1404.3734', 4, 'We note that the same expression'))
column('ritz13', 'l3/1404.3734.pdf', (4, 'and one obtains for MnSi', 'to the physical magnetic field'), ['13.15 T', 'antiparallel to the physical magnetic field'], *HALF('1404.3734', 4, 'and one obtains for MnSi'))
cut('bumps', 'l3/0902.1933.pdf', 2, (.552, .2285, .885, .408), [], 400)
cut('map', 'l3/0902.1933.pdf', 3, (.556, .068, .885, .272), [], 400)
column('noextra', 'l3/0902.1933.pdf', (3, 'We note, that the magnetization', 'the additional anomalous contribution'), ['does not show an additional ferromagnetic contribution'], *HALF('0902.1933', 3, 'We note, that the magnetization'))
passage('pham', 'l3/2404.13017.pdf', (1, 'Here we show that skyrmions', 'vanishing skyrmion Hall effect'), ['a velocity up to 900 m/s', 'cancellation of the net topological charge'])
quote('milde', 13, 'Science 340, 1076', '31 May 2013', 'Unwinding of a skyrmion lattice by magnetic monopoles', 'P. Milde et al.', 'Our study revealed that skyrmions vanish by a coalescence, forming elongated structures. Numerical simulations showed that changes of topology are controlled by singular magnetic point defects.', ['vanish by a coalescence', 'singular magnetic point defects'])
column('jin', 'l3/2407.03959.pdf', (1, 'In this work, we predict', 'zero skyrmion charge'), ['we predict the skyrmion Hall effect in emerging altermagnets', 'zero skyrmion charge'], 0, 1)
X, Y, X1, Y1 = .083, .2295, .494, .3315                                   # the lines of the comment around its equation (1)
cut('edge', 'l3/2610.22486.pdf', 1, (X, Y, X1, Y1), [[(a - X) / (X1 - X), (b - Y) / (Y1 - Y), (c - X) / (X1 - X), (d - Y) / (Y1 - Y)] for a, b, c, d in [(.390, .2315, .491, .2440), (.086, .2455, .117, .2580), (.086, .3170, .491, .3300)]], 400)
column('comment', 'l3/2610.22486.pdf', (1, 'the numerically observed SkHE', 'a discretization artefact'), ['merely a discretization artefact'], *HALF('2610.22486', 1, 'In this Comment, we substantiate'))
finish()
