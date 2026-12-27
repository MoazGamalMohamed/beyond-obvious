"""cards.py: the pieces of papers that Lecture 24 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers (CC BY 4.0): Yuan et al. 2018, Arnold et al. 2016, Balduini et al. 2024 (all Nature Communications), Randle et al. 2026 (arXiv:2612.16474).
The others: title and reference set in type; what we show of their measurements is drawn again by us from points read off the printed curves."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('ninT', 12, 'Physics Letters B 130, 389', '1983', '', 'H. B. Nielsen, Masao Ninomiya', 'The Adler-Bell-Jackiw anomaly and Weyl fermions in a crystal', ['Weyl fermions in a crystal'])
quote('adlT', 12, 'Physical Review 177, 2426', '1969', '', 'Stephen L. Adler', 'Axial-Vector Vertex in Spinor Electrodynamics', ['Axial-Vector Vertex'])
quote('belT', 12, 'Il Nuovo Cimento A 60, 47', '1969', '', 'J. S. Bell, R. Jackiw', r'A PCAC puzzle: $\pi^0\to\gamma\gamma$ in the $\sigma$-model', ['puzzle'])
quote('sonT', 12, 'Physical Review B 88, 104412', '2013', '', 'D. T. Son, B. Z. Spivak', 'Chiral anomaly and classical negative magnetoresistance of Weyl metals', ['classical negative magnetoresistance'])
quote('priT', 12, 'Science 368, 506', '2020', '', 'I. Larin, Y. Zhang, A. Gasparian, L. Gan, R. Miskimen et al. (PrimEx-II)', 'Precision measurement of the neutral pion lifetime', ['neutral pion lifetime'])
quote('xioT', 12, 'Science 350, 413', '2015', '', 'Jun Xiong, Satya K. Kushwaha, Tian Liang, Jason W. Krizan, Max Hirschberger et al.', 'Evidence for the chiral anomaly in the Dirac semimetal Na$_3$Bi', ['the chiral anomaly'])
quote('liaT', 12, 'Physical Review X 8, 031002', '2018', '', 'Sihang Liang, Jingjing Lin, Satya Kushwaha, Jie Xing, Ni Ni, R. J. Cava, N. P. Ong', 'Experimental tests of the chiral anomaly magnetoresistance in the Dirac-Weyl semimetals Na$_3$Bi and GdPtBi', ['Experimental tests'])
quote('arnT', 12, 'Nature Communications 7, 11615', '2016', '', 'Frank Arnold, Chandra Shekhar, Shu-Chun Wu, Yan Sun, Ricardo Donizeth dos Reis et al.', 'Negative magnetoresistance without well-defined chirality in the Weyl semimetal TaP', ['without well-defined chirality'])
quote('balT', 12, 'Nature Communications 15, 6526', '2024', '', 'Federico Balduini, Alan Molinari, Lorenzo Rocchino, Vicky Hasse, Claudia Felser et al.', 'Intrinsic negative magnetoresistance from the chiral anomaly of multifold fermions', ['Intrinsic negative magnetoresistance'])
quote('ranT', 12, 'arXiv:2612.16474', '2026', '', 'Michael D. Randle, Omar Concepci\u00f3n, Patrick Zellekens, Marti Cabre Crawford et al.', 'Alloy Engineering of Chiral-Anomaly Transport Signatures into a Group-IV Semiconductor', ['a Group-IV Semiconductor'])
cut('yuan', 'PMC5945645/PMC5945645.pdf', 4, (.098, .236, .375, .4065), [], 420, [(0, 0, .07, .094)])                                                # Fig. 3(d): energies of the jumps against the square root of B
cut('arn', 'PMC4873626/PMC4873626.pdf', 5, (.512, .062, .668, .272), [], 420, [(0, 0, .19, .079)])                                                 # Fig. 4(c): one sample, three pairs of contacts
cut('bal', 'PMC11297145/PMC11297145.pdf', 4, (.088, .062, .389, .245), [], 420, [(0, 0, .19, .062)])                                               # Fig. 3(a): the squeeze test, spine and edge
cut('ran', '2612.16474.pdf', 8, (.070, .055, .370, .432), [], 420, [(0, 0, .09, .066), (.945, 0, 1, .87)])                                                             # Fig. 2(a): magnetoresistance along the field for four shares of carbon
finish()
