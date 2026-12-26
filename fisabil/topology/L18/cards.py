"""cards.py: the pieces of papers that Lecture 18 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers (CC BY 4.0): Rosen et al., npj Quantum Materials 2, 69 (2017); Fijalkowski et al., Nature Communications 12, 5599 (2021); Patel et al., Nature Electronics 7, 1111 (2024), arXiv:2410.13365.
The others: title and reference, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('chang', 12, 'Science 340, 167', '2013', '', 'Cui-Zu Chang, Jinsong Zhang, Xiao Feng, Jie Shen, Zuocheng Zhang et al.', 'Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator', ['Quantum Anomalous Hall Effect'])
quote('hald', 12, 'Physical Review Letters 61, 2015', '1988', '', 'F. D. M. Haldane', "Model for a Quantum Hall Effect without Landau Levels: Condensed-Matter Realization of the ``Parity Anomaly''", ['without Landau Levels'])
quote('yu', 12, 'Science 329, 61', '2010', '', 'Rui Yu, Wei Zhang, Hai-Jun Zhang, Shou-Cheng Zhang, Xi Dai, Zhong Fang', 'Quantized Anomalous Hall Effect in Magnetic Topological Insulators', ['Quantized Anomalous Hall Effect'])
quote('feng', 12, 'Physical Review Letters 115, 126801', '2015', '', 'Yang Feng, Xiao Feng, Yunbo Ou, Jing Wang, Chang Liu et al.', 'Observation of the Zero Hall Plateau in a Quantum Anomalous Hall Insulator', ['Zero Hall Plateau'])
quote('vana', 12, 'Nature Materials 14, 473', '2015', '', 'Cui-Zu Chang, Weiwei Zhao, Duk Y. Kim, Haijun Zhang, Badih A. Assaf et al.', 'High-precision realization of robust quantum anomalous Hall state in a hard ferromagnetic topological insulator', ['hard ferromagnetic'])
quote('deng', 12, 'Science 367, 895', '2020', '', 'Yujun Deng, Yijun Yu, Meng Zhu Shi, Zhongxun Guo, Zihan Xu et al.', 'Quantum anomalous Hall effect in intrinsic magnetic topological insulator MnBi$_2$Te$_4$', ['intrinsic magnetic'])
quote('serlin', 12, 'Science 367, 900', '2020', '', "M. Serlin, C. L. Tschirhart, H. Polshyn, Y. Zhang, J. Zhu et al.", "Intrinsic quantized anomalous Hall effect in a moir\\'e heterostructure", ['Intrinsic quantized'])
quote('nist', 12, 'Nature Electronics 8, 663', '2025', '', 'Linsey K. Rodenbach, Jason M. Underwood, Ngoc Thanh Mai Tran, Alireza R. Panna, Molly P. Andersen et al.', 'A unified realization of electrical quantities from the quantum International System of Units', ['quantum International System of Units'])
quote('rosen', 12, 'npj Quantum Materials 2, 69', '2017', '', 'I. T. Rosen, E. J. Fox, X. Kou, L. Pan, K. L. Wang, D. Goldhaber-Gordon', 'Chiral transport along magnetic domain walls in the quantum anomalous Hall effect', ['magnetic domain walls'])
quote('fija', 12, 'Nature Communications 12, 5599', '2021', '', 'Kajetan M. Fijalkowski, Nan Liu, Pankaj Mandal, Steffen Schreyeck, Karl Brunner et al.', 'Quantum anomalous Hall edge channels survive up to the Curie temperature', ['survive up to the Curie temperature'])
quote('patel', 12, 'Nature Electronics 7, 1111', '2024', '', 'D. K. Patel, K. M. Fijalkowski, M. Kruskopf, N. Liu, M. G\\"otz et al.', 'A zero external magnetic field quantum standard of resistance at the $10^{-9}$ level', ['quantum standard of resistance'])
R, F, P = '1708.02610.pdf', 'PMC8458438.pdf', '2410.13365.pdf'
cut('umbrella', R, 2, (.341, .074, .4705, .1935), [], 500, [(0, 0, .10, .10)])                      # Fig. 1b: the cylinder of niobium keeps the lines of the field away from the film
cut('device', R, 2, (.112, .203, .312, .300), [], 500, [(0, 0, .03, .08)])                                              # Fig. 1c: the cylinder over the left half of the bar
cut('twozero', R, 2, (.525, .3185, .945, .5975), [(.165, .545, .905, .598), (.165, .600, .905, .653)], 400)        # Table I: predicted and measured
cut('jump', F, 3, (.196, .2165, .4885, .3672), [], 500, [(.10, 0, .32, .072), (.10, .915, .36, 1), (.72, .93, 1, 1)])                                             # Fig. 1c: the resistance of the inside against the temperature
cut('loop', P, 2, (.657, .428, .897, .5665), [], 500, [(0, 0, .20, .09)])                           # Fig. 1c: the loop of the Hall resistance at 34 mK
cut('bar', P, 2, (.100, .4425, .368, .5665), [], 500, [(0, 0, .12, .03)])                                               # Fig. 1a: the bar with its wires under the microscope
only('ppb', P, 2, ('the relative deviation of the', '(4.4 ± 8.7) nΩ/Ω'), ['(4.4 ± 8.7) nΩ/Ω'])
finish()
