"""cards.py: the pieces of papers that Lecture 17 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Public domain: Hall, Phil. Mag. 10, 301 (1880) and 12, 157 (1881). Free papers (CC BY 4.0): Kluczyk et al., Phys. Rev. B 110, 155201; Krempasky et al., Nature 626, 517; Amin et al., Nature 636, 348; Jiang et al., arXiv:2408.00320; Kessler et al., arXiv:2405.10820.
The others: title and reference, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

cut('table', 'z2459554.pdf', 24, (.325, .2785, .765, .3685), [(.03, .035, .90, .225), (.03, .415, .90, .605)], 500)                      # the table of 1880, page 323: iron and gold
passage('nickel', 'z2410824.pdf', (14, 'We can therefore', 'according to the German'), ['and intimate relation in nickel'], dpi=400, xr=(.1, 1))      # 1881, page 168
quote('kl', 12, 'Physical Review 95, 1154', '1954', '', 'Robert Karplus, J. M. Luttinger', 'Hall Effect in Ferromagnetics', ['Ferromagnetics'])
quote('hal', 12, 'Physical Review Letters 93, 206602', '2004', '', 'F. D. M. Haldane', 'Berry Curvature on the Fermi Surface: Anomalous Hall Effect as a Topological Fermi-Liquid Property', ['on the Fermi Surface'])
quote('yao', 12, 'Physical Review Letters 92, 037204', '2004', '', 'Y. Yao, L. Kleinman, A. H. MacDonald, J. Sinova, T. Jungwirth, D.-S. Wang, E. Wang, Q. Niu', 'First Principles Calculation of Anomalous Hall Conductivity in Ferromagnetic bcc Fe', ['First Principles Calculation'])
quote('sme', 12, 'Physical Review X 12, 031042', '2022', '', "L. \\v{S}mejkal, J. Sinova, T. Jungwirth", 'Beyond Conventional Ferromagnetism and Antiferromagnetism: A Phase with Nonrelativistic Spin and Crystal Rotation Symmetry', ['Crystal Rotation Symmetry'])
quote('gon', 12, 'Physical Review Letters 130, 036702', '2023', '', "R. D. Gonzalez Betancourt, J. Zub\\'a\\v{c}, R. Gonzalez-Hernandez et al.", 'Spontaneous Anomalous Hall Effect Arising from an Unconventional Compensated Magnetic Phase in a Semiconductor', ['Spontaneous Anomalous Hall Effect'])
K, N, A, J, R = 'old/2310.09134.pdf', 'PMC10866710.pdf', 'PMC11634770.pdf', 'x/2408.00320.pdf', 'x/2405.10820.pdf'
cut('loop', K, 3, (.525, .5865, .91, .762), [], 400)                                                # Fig. 5(b): the anomalous part of the Hall resistivity against the field, 237 K
cut('dirs', K, 5, (.09, .075, .49, .226), [], 400)                                                  # Fig. 7: calculated curvature for two directions of the arrows
cut('weak', K, 3, (.095, .282, .485, .452), [], 400)                                                # Fig. 4: the tiny total against the temperature
cut('arpes', N, 5, (.082, .252, .515, .3885), [], 400, [(0, 0, .035, .05)])                                               # Fig. 4c: one band seen as two
cut('tri', A, 3, (.405, .452, .945, .697), [], 400)                                                 # Fig. 2k, l: the arrows in two triangles
cut('v2o', J, 13, (.41, .097, .578, .262), [], 500)                                                 # Fig. 1b: the plane of vanadium and oxygen
cut('seas', J, 15, (.165, .20, .405, .516), [], 500)                                                # Fig. 2b, c: the seas of the two spins, calculated and measured
cut('muon', R, 4, (.08, .07, .47, .448), [], 400)                                                   # Fig. 2: the muon's arrow without a field and with one
finish()
