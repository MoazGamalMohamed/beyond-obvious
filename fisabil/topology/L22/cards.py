"""cards.py: the pieces of papers that Lecture 22 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free papers: Zhu et al., New J. Phys. 15, 103011 (2013) (CC BY 3.0); Hu et al., Nature Communications 17, 1305 (2026) and Dziom et al., Nature Communications 8, 15197 (2017) (CC BY 4.0).
The others: title and reference, or a few words, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('fkm', 12, 'Physical Review Letters 98, 106803', '2007', '', 'Liang Fu, C. L. Kane, E. J. Mele', 'Topological Insulators in Three Dimensions', ['Three Dimensions'])
quote('hsieh', 12, 'Nature 452, 970', '2008', '', 'D. Hsieh, D. Qian, L. Wray, Y. Xia, Y. S. Hor, R. J. Cava, M. Z. Hasan', 'A topological Dirac insulator in a quantum spin Hall phase', ['topological Dirac insulator'])
quote('xia', 12, 'Nature Physics 5, 398', '2009', '', 'Y. Xia, D. Qian, D. Hsieh, L. Wray, A. Pal et al.', 'Observation of a large-gap topological-insulator class with a single Dirac cone on the surface', ['a single Dirac cone'])
quote('qhz', 12, 'Physical Review B 78, 195424', '2008', '', 'Xiao-Liang Qi, Taylor L. Hughes, Shou-Cheng Zhang', 'Topological field theory of time-reversal invariant insulators', ['Topological field theory'])
quote('zhuT', 12, 'New Journal of Physics 15, 103011', '2013', '', 'Xie-Gang Zhu, Malthe Stensgaard, Lucas Barreto, Wendell Simoes e Silva, Søren Ulstrup et al.', 'Three Dirac points on the (110) surface of the topological insulator Bi$_{1-x}$Sb$_x$', ['Three Dirac points'])
quote('huT', 12, 'Nature Communications 17, 1305', '2026', '', 'Jiayuan Hu, Binbin Wang, Humian Zhou, Tongtong Jia, Zheng Sun et al.', 'Half-quantized layer hall effect as a probe of quantized axion field', ['Half-quantized layer hall effect'])
quote('dzT', 12, 'Nature Communications 8, 15197', '2017', '', 'V. Dziom, A. Shuvaev, A. Pimenov, G. V. Astakhov, C. Ames et al.', 'Observation of the universal magnetoelectric effect in a 3D topological insulator', ['universal magnetoelectric effect'])
quote('qiu', 12, 'Nature 641, 62', '2025', '', 'Jian-Xiang Qiu, Barun Ghosh, Jan Schütte-Engel, Tiema Qian, Michael Smith et al.', 'Observation of the axion quasiparticle in 2D MnBi$_2$Te$_4$', ['axion quasiparticle'])
quote('liq', 12, 'arXiv:2509.08701', '2025', '', 'Yuanze Li, Jiahao Chen, Renfei Wang, Yifan Zhang, Yingdong Deng et al.', 'Observation of Quantized Charge Accumulation in a Quantum Anomalous Hall System', ['Quantized Charge Accumulation'])
short('wil', 13, 'I named them after a laundry detergent, since they clean up a problem', ['laundry detergent'])                 # F. Wilczek, Nobel lecture, 8 December 2004 (hep-ph/0502113)
cut('zhu', 'njp.pdf', 7, (.437, .3175, .884, .4535), [], 520, [(0, .05, .058, .24), (.572, .05, .618, .24)])                                                            # Fig. 2(e), (f): photoemission at the Fermi level, and the counted contours
cut('hu', 'hu/PMC12868628.1.pdf', 3, (.4850, .0600, .6895, .2160), [], 520, [(0, 0, .16, .09)])                           # Fig. 2(b): Hall conductance of the two faces against the voltage of the lower face
cut('dz', 'dz/PMC5440727.1.pdf', 6, (.2130, .0640, .4960, .3930), [], 420, [(0, 0, .075, .05)])                           # Fig. 4(a): Faraday rotation against the field
finish()
