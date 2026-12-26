"""cards.py: the pieces of papers that Lecture 14 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free paper (CC BY 4.0): Kometter et al., arXiv:2212.05068. The others: title and reference, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

S = 'l14/2212.05068.pdf'
cut('komb', S, 3, (.335, .058, .925, .2585), [], 420, [(0, 0, .034, .13)])                       # Fig. 1(B): how hard it is to put in one more hole, against filling and field
cut('kome', S, 3, (.335, .2585, .925, .4565), [], 420, [(0, 0, .034, .07)])                      # Fig. 1(E): the lines read from it, with their slopes
passage('koms', S, (2, 'Each state can be described', 'at zero magnetic flux'), ['Diophantine equation'], xr=(0, .52))
quote('hof', 12, 'Physical Review B 14, 2239', '1976', '', 'Douglas R. Hofstadter', 'Energy levels and wave functions of Bloch electrons in rational and irrational magnetic fields', ['rational and irrational'])
quote('wan', 12, 'Physica Status Solidi (b) 88, 757', '1978', '', 'G. H. Wannier', 'A Result Not Dependent on Rationality for Bloch Electrons in a Magnetic Field', ['Not Dependent on Rationality'])
quote('stre', 12, 'Journal of Physics C 15, L717', '1982', '', 'P. Středa', 'Theory of quantised Hall conductivity in two dimensions', ['quantised Hall conductivity'])
quote('dust', 12, 'Annals of Mathematics 170, 303', '2009', '', 'A. Avila, S. Jitomirskaya', 'The Ten Martini Problem', ['Ten Martini'])
quote('nuck', 12, 'Nature 639, 60', '2025', '', 'K. P. Nuckolls, M. G. Scheer, D. Wong et al.', 'Spectroscopy of the fractal Hofstadter energy spectrum', ['fractal Hofstadter energy spectrum'])
finish()
