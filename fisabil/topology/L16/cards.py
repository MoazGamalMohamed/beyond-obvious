"""cards.py: the pieces of papers that Lecture 16 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers (CC BY 4.0): Zhao et al., arXiv:2207.02312; Mitra et al., Nature 628, 752. The others: title and reference, or one short sentence, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('hal', 12, 'Physical Review Letters 61, 2015', '1988', '', 'F. D. M. Haldane', "Model for a Quantum Hall Effect without Landau Levels: Condensed-Matter Realization of the ``Parity Anomaly''", ['without Landau Levels', 'Parity Anomaly'])
quote('nob', 12, 'Nobel Lecture; Rev. Mod. Phys. 89, 040502', '2017', 'Topological quantum matter', 'F. D. M. Haldane', "``the possibility that one day graphene sheets would be made then seemed like `science fiction'''", ['science fiction'])
quote('jot', 12, 'Nature 515, 237', '2014', '', 'G. Jotzu, M. Messer, R. Desbuquois, M. Lebrat, T. Uehlinger, D. Greif, T. Esslinger', 'Experimental realization of the topological Haldane model with ultracold fermions', ['topological Haldane model'])
quote('mci', 12, 'Nature Physics 16, 38', '2020', '', 'J. W. McIver, B. Schulte, F.-U. Stein, T. Matsuyama, G. Jotzu, G. Meier, A. Cavalleri', 'Light-induced anomalous Hall effect in graphene', ['Light-induced', 'Hall effect'])
quote('mit', 12, 'Nature 461, 772', '2009', '', "Z. Wang, Y. Chong, J. D. Joannopoulos, M. Solja\\v{c}i\\'c", 'Observation of unidirectional backscattering-immune topological electromagnetic states', ['unidirectional'])
quote('rag', 12, 'Physical Review Letters 100, 013904', '2008', '', 'F. D. M. Haldane, S. Raghu', 'Possible Realization of Directional Optical Waveguides in Photonic Crystals with Broken Time-Reversal Symmetry', ['Broken Time-Reversal Symmetry'])
quote('zha', 12, 'Nature Physics 20, 275', '2024', '', 'W. Zhao, K. Kang, Y. Zhang et al.', 'Realization of the Haldane Chern insulator in a moir\\\'e lattice', ['Haldane Chern insulator'])
Z, M = 'l16/2207.02312.pdf', 'l16/open/mitra2024.pdf'
cut('zhf', Z, 14, (.648, .083, .863, .318), [], 460, [(0, 0, .115, .10)])                        # Fig. 3c: the Hall resistance and the resistance along the current against the field
quote('zhs', 13, 'arXiv:2207.02312, page 4', '2022', '', 'W. Zhao, K. Kang, Y. Zhang et al.', r'The plateau value ($\approx$ 25.4 k$\Omega$) is within 2\% of the quantized Hall resistance, $h/e^2$.', ['within 2%'])      # the sentence with the plateau
cut('mih', M, 2, (.205, .1495, .80, .3985), [], 400)                                                # Fig. 1d-h: the gap in each valley against the turn of the leaf
finish()
