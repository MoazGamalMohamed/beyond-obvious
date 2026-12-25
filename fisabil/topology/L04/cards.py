"""cards.py OUT.json : the cuttings shown on the board of Lecture 4 (card.js).
Real cuttings from the arXiv versions: Roushan et al. 2014 (1407.1585), Scheruebl et al. 2019 (1804.06447), Eckmann and Tlusty 2025 (2502.14367). The two neutron papers of 1975 have no free PDF: the title and the
abstract, word for word, set in type with their full reference. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDFs in $PDFS/L4 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards as C


def column(k, pdf, parts, phrases, lo, hi, **o):                         # a passage in one column of a page: only the words between lo and hi (shares of the width)
    w = C.words; C.words = lambda f, p: [x for x in w(f, p) if lo < x[1] < hi]; passage(k, pdf, parts, phrases, **o); C.words = w


HALF = lambda f, p, ph: (0, .5) if lines_of(words(f'L4/{f}.pdf', p), ph)[0][0] < .5 else (.5, 1)      # the column in which a sentence begins
quote('rauch', 13, 'Physics Letters A 54, 425', '1975', '', 'H. Rauch, A. Zeilinger, G. Badurek, A. Wilfing, W. Bauspiess and U. Bonse', 'Verification of coherent spinor rotation of fermions', ['spinor rotation'])
quote('werner', 14, 'Physical Review Letters 35, 1053', '20 October 1975', 'Observation of the phase shift of a neutron due to precession in a magnetic field', 'S. A. Werner, R. Colella, A. W. Overhauser and C. F. Eagen',
      r'We have directly observed the sign reversal of the wave function of a fermion produced by its precession of $2\pi$ radians in a magnetic field using a neutron interferometer.', ['the sign reversal of the wave function'])
passage('roushan', 'L4/roushan.pdf', (1, 'Observation of topological transitions', 'interacting quantum circuits'), ['topological transitions'])
column('inside', 'L4/roushan.pdf', (3, 'when H 0 lt H r the degeneracy', 'lies outside the sphere'), [('lies within the', 'Ch = 1,'), ('it lies outside', 'Ch = 0.')], *HALF('roushan', 3, 'when H 0 lt H r the degeneracy'))
im = Image.open(f'{C.JPG}/inside.jpg'); im.paste('white', (0, 0, im.width, 34)); save('inside', im, [[a, b + .014, c, min(d, b + .263) - .014] for a, b, c, d in out['inside']['mark']])       # without the specks of the line above; the tall script letters do not widen the marks
column('robust', 'L4/scherubl_arxiv.pdf', (2, 'although they can move', 'they cannot suddenly disappear'), [('they cannot suddenly', 'disappear,')], *HALF('scherubl_arxiv', 2, 'although they can move'))
column('partner', 'L4/scherubl_arxiv.pdf', (2, 'a degeneracy point at', 'the same topological charge.'), [('carrying the same', 'charge.')], *HALF('scherubl_arxiv', 2, 'a degeneracy point at'))
passage('twice', 'L4/tlusty.pdf', (1, 'we show that almost every walk', 'uniformly scaling all rotation angles'), ['traversing the walk twice in a row'])
finish()
