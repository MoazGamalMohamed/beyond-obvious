"""cards.py OUT.json : the cuttings shown on the board of Lecture 2 (card.js).
Real pieces of J. C. Maxwell, Trans. R. Soc. Edinburgh 21, 275 (1857), read 19 March 1855 (max.pdf = zenodo.org/record/2041790), pages 277 and 279;
the closing sentences of the abstract of J. Neitz, T. Geist, G. H. Jacobs, Visual Neuroscience 3, 119 (1989), set in type with their reference.
Put max.pdf in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards as C
W3 = words('max.pdf', 3); L = lambda ph: lines_of(W3, ph); A = L('by an experiment on the 6th March 1855')[0]; Z = L('The method of treating these')[0]; X0, X1 = A[0] - .012, max(w[3] for w in W3) + .012
cut('eq1', 'max.pdf', 3, (X0, A[1] - .004, X1, Z[1] - .004), [(.18, .42, .68, .98)], 400)
a = L('The best method of arriving at')[0]; g = L('An experiment made 5th March')[0]; z = L('That these experiments are really')[0]; H = z[1] - a[1]
cut('eq3', 'max.pdf', 3, (X0, a[1] - .004, X1, z[1] - .003), [(.0, (lines_of(W3, 'the purity of the yellow')[0][1] - a[1]) / H, .60, (lines_of(W3, 'the purity of the yellow')[0][3] - a[1] + .004) / H), (.18, (g[3] - a[1] + .006) / H, .68, .985)], 400)
passage('point', 'max.pdf', (5, 'The method which exhibits to the eye', 'elements of colour But as'), [('supposes each colour', 'elements of colour But')], rim=.006)
quote('dog', 13, 'Visual Neuroscience 3, 119--125', '1989', 'Color vision in the dog', 'Jay Neitz, Timothy Geist, Gerald H. Jacobs', 'Measurements of increment-threshold spectral sensitivity functions and direct tests of color matching indicate that the dog retina contains two classes of cone photopigment. These two pigments are computed to have spectral peaks of about 429 nm and 555 nm.', ['two classes of cone photopigment.'])
finish()
