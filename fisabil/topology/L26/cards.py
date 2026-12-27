"""cards.py: the pieces of papers that Lecture 26 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers (CC BY 4.0), of which figures are shown: Han et al. (arXiv:2408.15233, Nature 643, 654 (2025)), Andersen et al. (arXiv:2210.10255, Nature 618, 264 (2023)), Zatelli et al. (arXiv:2607.09511).
The others: title and reference set in type; what we show of their results is told in our own words, drawn again by us from the numbers in the text, or computed again by us."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('reaT', 12, 'Physical Review B 61, 10267', '2000', '', 'N. Read, Dmitry Green', 'Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect', ['Paired states of fermions in two dimensions'])
quote('ivaT', 12, 'Physical Review Letters 86, 268', '2001', '', 'D. A. Ivanov', r'Non-Abelian Statistics of Half-Quantum Vortices in \textit{p}-Wave Superconductors', ['Non-Abelian Statistics'])
quote('aliT', 12, 'Nature Physics 7, 412', '2011', '', 'Jason Alicea, Yuval Oreg, Gil Refael, Felix von Oppen, Matthew P. A. Fisher', 'Non-Abelian statistics and topological quantum information processing in 1D wire networks', ['1D wire networks'])
quote('konT', 12, 'Nature Physics 15, 1181', '2019', '', 'Lingyuan Kong, Shiyu Zhu, Micha\u0142 Papaj, Hui Chen et al.', 'Half-integer level shift of vortex bound states in an iron-based superconductor', ['Half-integer level shift'])
quote('andT', 12, 'Nature 618, 264', '2023', '', 'Google Quantum AI and Collaborators', 'Non-Abelian braiding of graph vertices in a superconducting processor', ['Non-Abelian braiding'])
quote('zatT', 12, 'arXiv:2607.09511', '2026', '', 'Francesco Zatelli, Bart Roovers, Nick van Loo, Antonio Lombardi et al.', 'Coherent parity oscillations in coupled minimal Kitaev chains', ['Coherent parity oscillations'])
quote('artT', 12, 'Abh. Math. Sem. Univ. Hamburg 4, 47', '1925', '', 'Emil Artin', r'Theorie der Z\"opfe', ['Theorie der'])
quote('fukT', 12, 'Physical Review Letters 100, 096407', '2008', '', 'Liang Fu, C. L. Kane', 'Superconducting Proximity Effect and Majorana Fermions at the Surface of a Topological Insulator', ['Majorana Fermions at the Surface'])
quote('hanT', 12, 'Nature 643, 654', '2025', '', 'Tonghang Han, Zhengguang Lu, Zach Hadjri, Lihan Shi, Zhenghan Wu et al.', 'Signatures of chiral superconductivity in rhombohedral graphene', ['chiral superconductivity'])
cut('hys', '2408.15233.pdf', 7, (.3195, .4045, .5015, .4985), [], 500)                                                              # Fig. 3(j): resistance of the superconductor while the field goes up (red) and down (blue)
cut('wor', '2210.10255.pdf', 4, (.078, .062, .1665, .3445), [], 400, [(.93, 0, 1, .12), (0, 0, .12, .09)])                                                                                    # Fig. 3(a): the world lines of the braid
cut('bra', '2210.10255.pdf', 4, (.174, .062, .5855, .3445), [], 400)                                                                                   # Fig. 3(b): the twelve pictures of the braid on the processor
cut('osc', '2607.09511.pdf', 5, (.363, .1376, .62, .2525), [], 450, [(0, 0, .062, .13), (0, .985, 1, 1)])                                                                                   # Fig. 2(b): the probability against the duration of the pulse
cut('two', '2607.09511.pdf', 3, (.112, .1475, .347, .231), [], 450)                                                                                   # Fig. 1(a): two chains of two rooms, four halves
finish()
