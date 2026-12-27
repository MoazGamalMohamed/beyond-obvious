"""cards.py: the pieces of papers that Lecture 21 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free paper (CC BY 4.0): Qiao et al., Chinese Physics Letters 43, 050702 (2026), arXiv:2604.16860.
The others: title and reference, or a few words, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('fk06', 12, 'Physical Review B 74, 195312', '2006', '', 'Liang Fu, C. L. Kane', 'Time reversal polarization and a $Z_2$ adiabatic spin pump', ['Time reversal polarization'])
quote('fk07', 12, 'Physical Review B 76, 045302', '2007', '', 'Liang Fu, C. L. Kane', 'Topological insulators with inversion symmetry', ['inversion symmetry'])
quote('sova', 12, 'Physical Review B 83, 235401', '2011', '', 'Alexey A. Soluyanov, David Vanderbilt', 'Computing topological invariants without inversion symmetry', ['without inversion symmetry'])
quote('feiz', 12, 'Nature Physics 13, 677', '2017', '', 'Zaiyao Fei, Tauno Palomaki, Sanfeng Wu, Wenjin Zhao, Xinghan Cai et al.', 'Edge conduction in monolayer WTe$_2$', ['Edge conduction'])
quote('qiao', 12, 'Chinese Physics Letters 43, 050702', '2026', '', 'Changcang Qiao, Chen-Chia Hsu, Tao Zhang, Zhiming Sun, Dong Qian et al.', 'Evolution of topological phases in atomically thin WTe$_2$ films', ['Evolution of topological phases'])
quote('verg', 12, 'Science 376, eabg9094', '2022', '', 'Maia G. Vergniory, Benjamin J. Wieder, Luis Elcoro, Stuart S. P. Parkin, Claudia Felser et al.', 'All topological bands of all nonmagnetic stoichiometric materials', ['All topological bands'])
quote('kang', 12, 'Nano Letters 24, 14901', '2024', '', 'Kaifei Kang, Yichen Qiu, Kenji Watanabe, Takashi Taniguchi, Jie Shan, Kin Fai Mak', 'Double Quantum Spin Hall Phase in Moir\\\'e WSe$_2$', ['Double Quantum Spin Hall Phase'])
short('layer', 13, 'does not prohibit backscattering at the bilayer edge if the electron changes layer', ['if the electron changes layer'])   # Fei et al.: Nature Physics 13, 677 (2017), arXiv:1610.07924, page 5
cut('one', '2604.16860.pdf', 15, (.116, .3855, .347, .531), [], 420, [(0, 0, .118, .05)])                              # Fig. 3(d): places of the packets, one sheet
cut('two', '2604.16860.pdf', 15, (.366, .3855, .597, .531), [], 420, [(0, 0, .118, .05)])                              # Fig. 3(e): two sheets
cut('three', '2604.16860.pdf', 15, (.619, .3855, .850, .531), [], 420, [(0, 0, .108, .05)])                            # Fig. 3(f): three sheets
finish()
