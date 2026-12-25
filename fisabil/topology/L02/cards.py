"""cards.py OUT.json : the cuttings shown on the board of Lecture 2 (card.js).
Real cuttings: Kosterlitz's Nobel lecture (nobelprize.org PDF, printed pages 89, 92, 93, 94) and Sunami et al. 2023 (accepted manuscript, Oxford repository, CC BY).
Papers without a free PDF: the sentence itself, word for word, set in type with its full reference. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the two PDFs in $PDFS and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

KN = 'l2/kosterlitz_nobel.pdf'; SU = 'l2/sunami_ora.pdf'
passage('strange', KN, (5, 'This behavior seemed very strange', 'ordered phase is entered'), ['seemed very strange', 'increase continuously from zero'])
passage('berez', KN, (5, 'I should point out that similar ideas', 'we were not aware of this'), ['similar ideas had been proposed a bit earlier', ('ezinskii', 'ezinskii 18')])
passage('before', KN, (10, 'It is of interest to note', 'aware of our theoretical prediction'), ['obtained and plotted before the authors were', 'aware of our theoretical prediction'])
passage('either', KN, [(9, 'fugacity y yield an exact', 'either the experiment is wrong or'), (10, 'the whole theory is wrong', 'by Bishop and Reppy was done')], ['either the experiment is wrong or', 'the whole theory is wrong'])
passage('free', KN, (8, 'L system The free energy of such', 'free vortices David and I realized'), [('The free energy of such', 'ln(L/a) since'), ('the entropy', '/a 2')])
cut('fig3', KN, 10, (.150, .49, .752, .812), [])
quote('mw', 13, 'Physical Review Letters 17, 1133', '1966', 'Absence of Ferromagnetism or Antiferromagnetism in One- or Two-Dimensional Isotropic Heisenberg Models', 'N. D. Mermin and H. Wagner',
      'It is rigorously proved that at any nonzero temperature, a one- or two-dimensional isotropic spin-$S$ Heisenberg model with finite-range exchange interaction can be neither ferromagnetic nor antiferromagnetic.', ['any nonzero temperature', 'can be neither ferromagnetic nor antiferromagnetic'])
quote('kt', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      'A new definition of order called topological order is proposed for two-dimensional systems in which no long-range order of the conventional type exists.', ['topological order', 'no long-range order of the conventional type exists'])
quote('ktnot', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      'This type of phase transition cannot occur in a superconductor nor in a Heisenberg ferromagnet.', ['cannot occur in a superconductor', 'nor in a Heisenberg ferromagnet'])
quote('br', 13, 'Physical Review Letters 40, 1727', '26 June 1978', 'Study of the Superfluid Transition in Two-Dimensional $^4$He Films', 'D. J. Bishop and J. D. Reppy, Cornell University',
      'The value for the jump in the superfluid density at the transition given by Kosterlitz and Thouless, $\\rho_s(T_c^-)=8\\pi k_B(m/h)^2T_c$, is in good agreement with estimates from experiment.', ['jump in the superfluid density', 'in good agreement with'])
cut('split', SU, 14, (.176, .196, .50, .2295), [], 600)
cut('apart', SU, 14, (.563, .362, .79, .522), [], 600)
cut('fringe', SU, 14, (.57, .196, .80, .298), [[.695, .145, .985, .995]], 600)
finish()
