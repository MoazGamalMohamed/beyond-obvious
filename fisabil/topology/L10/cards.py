"""cards.py OUT.json : the cuttings shown on the board of Lecture 10 (card.js).
Real cuttings from one open article (CC BY 4.0): Walter et al., Nature Physics 19, 1471 (2023). Papers without a free PDF: the title or one sentence, word for word,
set in type with its full reference. The pictures are not kept in the repository; put the PDF in $PDFS/l10 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

W = 'l10/walter23.pdf'
cut('walter', W, 1, (.055, .132, .945, .322), [], 300)                    # title and authors
cut('light', W, 2, (.390, .068, .668, .190), [], 420)                     # Fig. 1b: valleys, the short light at rest, the long light that moves
cut('cloud', W, 2, (.130, .200, .372, .372), [], 420)                     # Fig. 1d: middle of the cloud against the number of turns
cut('eff', W, 2, (.372, .200, .880, .372), [], 420)                       # Fig. 1e: houses per turn against the repulsion
cut('haste', W, 3, (.288, .210, .505, .382), [], 420)                     # Fig. 2c: houses per turn against the time of a turn
cut('paths', W, 3, (.560, .478, .748, .625), [], 420)                     # Fig. 3a: three circles
cut('again', W, 3, (.722, .628, .950, .785), [], 420)                     # Fig. 3c: the pump comes back
quote('rm', 11, 'Phys. Rev. Lett. 49, 1455', '1982', '', 'M. J. Rice and E. J. Mele', 'Elementary excitations of a linearly conjugated diatomic polymer', ['diatomic polymer'])
quote('thouless', 11, 'Phys. Rev. B 27, 6083', '15 May 1983', 'Quantization of particle transport', 'D. J. Thouless', '… it must have an integer value.', ['integer value'])
quote('ksv', 11, 'Phys. Rev. B 47, 1651', '1993', '', 'R. D. King-Smith and David Vanderbilt', 'Theory of polarization of crystalline solids', ['polarization'])
quote('munich', 12, 'Nature Physics 12, 350', '2016', '', 'M. Lohse, C. Schweizer, O. Zilberberg, M. Aidelsburger and I. Bloch', 'A Thouless quantum pump with ultracold bosonic atoms in an optical superlattice', ['Thouless quantum pump'])
quote('zurich24', 12, 'Phys. Rev. X 14, 021049', '2024', 'Interactions enable Thouless pumping in a nonsliding lattice', 'K. Viebahn, A.-S. Walter, E. Bertok et al.', '… only one atom is transferred per cycle.', ['only one atom'])
quote('jiang', 11, 'Phys. Rev. Lett. 108, 166403', '2012', '', 'L. Jiang, S. V. Levchenko and A. M. Rappe', 'Rigorous definition of oxidation states of ions in solids', ['oxidation states'])
finish()
