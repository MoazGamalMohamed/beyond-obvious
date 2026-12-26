"""cards.py: the pieces of papers that Lecture 19 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers (CC BY 4.0): Zhao et al., Physical Review X 11, 041034 (2021), arXiv:2010.09986; Meyer et al., arXiv:2607.19051 (Physical Review B 114, 305302).
The others: title and reference, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('wu', 12, 'Science 359, 76', '2018', '', 'Sanfeng Wu, Valla Fatemi, Quinn D. Gibson, Kenji Watanabe, Takashi Taniguchi et al.', 'Observation of the quantum spin Hall effect up to 100 kelvin in a monolayer crystal', ['up to 100 kelvin'])
quote('kram', 12, 'Proceedings of the Royal Academy, Amsterdam 33, 959', '1930', '', 'H. A. Kramers', "Th\\'eorie g\\'en\\'erale de la rotation paramagn\\'etique dans les cristaux", ['dans les cristaux'])
quote('kmone', 12, 'Physical Review Letters 95, 226801', '2005', '', 'C. L. Kane, E. J. Mele', 'Quantum Spin Hall Effect in Graphene', ['Quantum Spin Hall Effect'])
quote('kmtwo', 12, 'Physical Review Letters 95, 146802', '2005', '', 'C. L. Kane, E. J. Mele', '$Z_2$ Topological Order and the Quantum Spin Hall Effect', ['Topological Order'])
quote('sich', 12, 'Physical Review Letters 122, 046403', '2019', '', 'J. Sichau, M. Prada, T. Anlauf, T. J. Lyon, B. Bosnjak et al.', 'Resonance Microwave Measurements of an Intrinsic Spin-Orbit Coupling Gap in Graphene: A Possible Indication of a Topological State', ['Spin-Orbit Coupling Gap'])
quote('zhaq', 12, 'Physical Review X 11, 041034', '2021', '', 'Wenjin Zhao, Elliott Runburg, Zaiyao Fei, Joshua Mutch, Paul Malinowski et al.', 'Determination of the Spin Axis in Quantum Spin Hall Insulator Candidate Monolayer WTe$_2$', ['Spin Axis'])
quote('bamp', 12, 'Physical Review Letters 130, 196401', '2023', '', 'Pantelis Bampoulis, Carolien Castenmiller, Dennis J. Klaassen, Jelle van Mil, Yichen Liu et al.', 'Quantum Spin Hall States and Topological Phase Transition in Germanene', ['Topological Phase Transition'])
quote('meyr', 12, 'Physical Review B 114, 305302', '2026', '', 'Manuel Meyer, Tobias F\\"ahndrich, Sebastian Schmid, Justus Walter, Martin Kamp et al.', 'Electrostatic control enables robust helical edge-channel transport in III-V quantum spin Hall insulators', ['robust helical edge-channel transport'])
cut('axis', '2010.09986.pdf', 3, (.607, .200, .835, .348), [], 500, [])                              # Fig. 2(d), lower part: conductance of four edges against the direction of the magnet
cut('plat', '2607.19051.pdf', 11, (.130, .134, .815, .472), [], 400, [])                             # Fig. 4: the resistance of edges 3 and 3.5 micrometres long
finish()
