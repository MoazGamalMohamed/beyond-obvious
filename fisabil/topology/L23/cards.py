"""cards.py: the pieces of papers that Lecture 23 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers: Belopolski et al., arXiv:2411.04179 and D. Li et al., arXiv:2606.17395 (both CC BY 4.0).
The others: title and reference, or a few words, set in type; what we show of their measurements is drawn again by us from their numbers."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('luT', 12, 'Science 349, 622', '2015', '', 'Ling Lu, Zhiyu Wang, Dexin Ye, Lixin Ran, Liang Fu, John D. Joannopoulos, Marin Soljačić', 'Experimental observation of Weyl points', ['Weyl points'])
quote('xuT', 12, 'Science 349, 613', '2015', '', 'Su-Yang Xu, Ilya Belopolski, Nasser Alidoust, Madhab Neupane, Guang Bian et al.', 'Discovery of a Weyl fermion semimetal and topological Fermi arcs', ['topological Fermi arcs'])
quote('lvT', 12, 'Physical Review X 5, 031013', '2015', '', 'B. Q. Lv, H. M. Weng, B. B. Fu, X. P. Wang, H. Miao et al.', 'Experimental discovery of Weyl semimetal TaAs', ['Weyl semimetal TaAs'])
quote('wengT', 12, 'Physical Review X 5, 011029', '2015', '', 'Hongming Weng, Chen Fang, Zhong Fang, B. Andrei Bernevig, Xi Dai', 'Weyl semimetal phase in noncentrosymmetric transition-metal monophosphides', ['noncentrosymmetric'])
quote('weyl', 12, 'Proceedings of the National Academy of Sciences 15, 323', '1929', '', 'Hermann Weyl', 'Gravitation and the Electron', ['the Electron'])
quote('her', 12, 'Physical Review 52, 365', '1937', '', 'Conyers Herring', 'Accidental Degeneracy in the Energy Bands of Crystals', ['Accidental Degeneracy'])
quote('nn', 12, 'Nuclear Physics B 185, 20', '1981', '', 'H. B. Nielsen, M. Ninomiya', 'Absence of neutrinos on a lattice', ['Absence of neutrinos'])
quote('alv', 12, 'Science 167, 701', '1970', '', 'Luis W. Alvarez, Philippe H. Eberhard, Ronald R. Ross, Robert D. Watt', 'Search for Magnetic Monopoles in the Lunar Sample', ['Magnetic Monopoles'])
quote('wan', 12, 'Physical Review B 83, 205101', '2011', '', 'Xiangang Wan, Ari M. Turner, Ashvin Vishwanath, Sergey Y. Savrasov', 'Topological semimetal and Fermi-arc surface states in the electronic structure of pyrochlore iridates', ['Fermi-arc surface states'])
quote('bb', 12, 'Physical Review Letters 107, 127205', '2011', '', 'A. A. Burkov, Leon Balents', 'Weyl Semimetal in a Topological Insulator Multilayer', ['Multilayer'])
quote('potT', 12, 'Nature Communications 5, 5161', '2014', '', 'Andrew C. Potter, Itamar Kimchi, Ashvin Vishwanath', 'Quantum oscillations from surface Fermi arcs in Weyl and Dirac semimetals', ['surface Fermi arcs'])
quote('mollT', 12, 'Nature 535, 266', '2016', '', 'Philip J. W. Moll, Nityan L. Nair, Toni Helm, Andrew C. Potter, Itamar Kimchi et al.', 'Transport evidence for Fermi-arc-mediated chirality transfer in the Dirac semimetal Cd$_3$As$_2$', ['chirality transfer'])
quote('belT', 12, 'Nature 637, 1078', '2025', '', 'Ilya Belopolski, Ryota Watanabe, Yuki Sato, Ryutaro Yoshimi, Minoru Kawamura et al.', 'Synthesis of a semimetallic Weyl ferromagnet with point Fermi surface', ['Weyl ferromagnet'])
quote('crsb', 12, 'Communications Physics 8, 311', '2025', '', 'Cong Li, Mengli Hu, Zhilin Li, Yang Wang, Wanyu Chen et al.', 'Topological Weyl altermagnetism in CrSb', ['Weyl altermagnetism'])
quote('lidT', 12, 'arXiv:2606.17395', '2026', '', 'Dong Li, Yuki M. Itahashi, Ying-Ming Xie, Menghu Zhou, Yukako Fujishiro et al.', 'Surface-switchable nonreciprocity protected by Fermi arcs in Weyl semimetal TaAs', ['Surface-switchable'])
short('lvQ', 13, 'can only cross an arbitrary k-loop in surface BZ an even number of times', ['an even number of times'])                    # Lv et al., page 6
cut('bel', '2411.04179.pdf', 16, (.232, .344, .768, .634), [], 420, [(0, 0, .035, .06)])                                      # Fig. 1(d): Hall conductance of the film of 100 nm; right axis = distance of the two points
cut('lid', '2606.17395.pdf', 10, (.118, .078, .500, .3195), [], 420, [(0, 0, .105, .16)])                                    # Fig. 2(a): second harmonic of the resistance on the two faces
finish()
