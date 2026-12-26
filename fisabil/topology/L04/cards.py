"""cards.py OUT.json : the cuttings shown on the board of Lecture 4 (card.js).
Scheruebl et al. 2019 (1804.06447, Communications Physics, CC BY): the exact parts of a PDF page. Not free to copy: the two neutron papers of 1975, Roushan et al. 2014 (1407.1585) and Eckmann and Tlusty 2025 (2502.14367):
the title or a few words, set in type; the full reference stands beside the card. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDFs in $PDFS/L4 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards as C


def column(k, pdf, parts, phrases, lo, hi, **o):                         # a passage in one column of a page: only the words between lo and hi (shares of the width)
    w = C.words; C.words = lambda f, p: [x for x in w(f, p) if lo < x[1] < hi]; passage(k, pdf, parts, phrases, **o); C.words = w


HALF = lambda f, p, ph: (0, .5) if lines_of(words(f'L4/{f}.pdf', p), ph)[0][0] < .5 else (.5, 1)      # the column in which a sentence begins
quote('rauch', 13, 'Physics Letters A 54, 425', '1975', '', 'H. Rauch, A. Zeilinger, G. Badurek, A. Wilfing, W. Bauspiess and U. Bonse', 'Verification of coherent spinor rotation of fermions', ['spinor rotation'])
quote('werner', 14, 'Physical Review Letters 35, 1053', '20 October 1975', 'Observation of the phase shift of a neutron due to precession in a magnetic field', 'S. A. Werner, R. Colella, A. W. Overhauser and C. F. Eagen',
      'We have directly observed the sign reversal of the wave function of a fermion \\ldots', ['the sign reversal of the wave function']); fit('werner', 1654 / 654)
passage('roushan', 'L4/roushan.pdf', (1, 'Observation of topological transitions', 'interacting quantum circuits'), ['topological transitions'])
short('inside', 12.4, r"``\dots\ the degeneracy \dots\ lies within\\the sphere giving $\mathcal{C}h=1$ \dots\ it lies outside\\the sphere giving $\mathcal{C}h=0$.''", ['lies within', 'the sphere giving', 'it lies outside']); m = out['inside']['mark']; m[1][2] = .547; m.append([m[1][0], .665, .547, .90]); fit('inside', 1082 / 211)
column('robust', 'L4/scherubl_arxiv.pdf', (2, 'although they can move', 'they cannot suddenly disappear'), [('they cannot suddenly', 'disappear,')], *HALF('scherubl_arxiv', 2, 'although they can move'))
column('partner', 'L4/scherubl_arxiv.pdf', (2, 'a degeneracy point at', 'the same topological charge.'), [('carrying the same', 'charge.')], *HALF('scherubl_arxiv', 2, 'a degeneracy point at'))
short('twice', 13, r"``\dots\ return to the origin simply by\\traversing the walk twice in a row \dots''", ['traversing the walk twice in a row']); fit('twice', 1721 / 179)
finish()
