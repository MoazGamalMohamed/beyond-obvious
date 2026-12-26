"""cards.py: the pieces of papers that Lecture 13 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers (CC BY 4.0): Chenier et al., arXiv:2412.04347; B. Simon, Twelve Tales in Mathematical Physics, arXiv:2011.12335. The others: title and reference, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

C, S = 'l13/chenier.pdf', 'l13/s/simon12.pdf'
cut('chenier', C, 1, (.105, .056, .89, .2125), [], 300)                    # title and authors
cut('driftm', C, 6, (.3705, .213, .6405, .3485), [], 600)                   # Fig. 4(e): the drift against the colour of the laser
cut('seven', C, 6, (.6415, .213, .907, .3485), [], 600)                    # Fig. 4(f): seven measurements
passage('nevert', S, (123, 'I emphasize that Thouless', 'essentially the Chern class, from me'), ['never men- tion “topology”'])
passage('night', S, (128, 'told Berry that he thought', 'points that appeared in my paper'), ['doubted there was any connection', 'that night'])
quote('tknn', 12, 'Physical Review Letters 49, 405', '1982', '', 'D. J. Thouless, M. Kohmoto, M. P. Nightingale, M. den Nijs', 'Quantized Hall Conductance in a Two-Dimensional Periodic Potential', ['Quantized Hall Conductance'])
quote('niu', 12, 'Physical Review B 31, 3372', '1985', '', 'Q. Niu, D. J. Thouless, Y.-S. Wu', 'Quantized Hall conductance as a topological invariant', ['a topological invariant'])
quote('aidel', 12, 'Nature Physics 11, 162', '2015', '', 'M. Aidelsburger, M. Lohse, C. Schweizer et al.', 'Measuring the Chern number of Hofstadter bands with ultracold bosonic atoms', ['Chern number'])
quote('after', 12, 'Nobel Lecture', '2016', 'Topological Quantum Matter', 'F. D. M. Haldane', '… emerged as an “afterthought” while writing the paper!', ['afterthought'])
finish()
