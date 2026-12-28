"""cards.py: the papers that Lecture 29 shows. OUT.json = argument. PDFs lie in $PDFS.
Free paper (CC BY 4.0), of which a figure is shown: Di Luca et al. (arXiv:2509.04209, Nature Physics 2026). The others: title and reference set in type; the measured points of 1997 were read off the figure and are drawn again by us."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('tsuT', 12, 'Physical Review Letters 48, 1559', '1982', '', 'D. C. Tsui, H. L. Stormer, A. C. Gossard', 'Two-Dimensional Magnetotransport in the Extreme Quantum Limit', ['Extreme Quantum Limit'])
quote('lauT', 12, 'Physical Review Letters 50, 1395', '1983', '', 'R. B. Laughlin', 'Anomalous Quantum Hall Effect: An Incompressible Quantum Fluid with Fractionally Charged Excitations', ['Fractionally Charged Excitations'])
quote('halT', 12, 'Physical Review Letters 51, 605', '1983', '', 'F. D. M. Haldane', 'Fractional Quantization of the Hall Effect: A Hierarchy of Incompressible Quantum Fluid States', ['Fractional Quantization'])
quote('samT', 12, 'Physical Review Letters 79, 2526', '1997', '', 'L. Saminadayar, D. C. Glattli, Y. Jin, B. Etienne', r'Observation of the $e/3$ Fractionally Charged Laughlin Quasiparticle', ['Fractionally Charged'])
quote('jaiT', 12, 'Physical Review Letters 63, 199', '1989', '', 'J. K. Jain', 'Composite-fermion approach for the fractional quantum Hall effect', ['Composite-fermion approach'])
quote('hlrT', 12, 'Physical Review B 47, 7312', '1993', '', 'B. I. Halperin, P. A. Lee, N. Read', 'Theory of the half-filled Landau level', ['half-filled Landau level'])
quote('lucT', 12, 'Nature Physics', '2026', '', 'Mario Di Luca, Emily Hajigeorgiou, Zekang Zhou, Tev\u017e Lotri\u010d and others', 'Quantum Hall antidot as a fractional coulombmeter', ['fractional coulombmeter'])
cut('luc', '2509.04209.pdf', 6, (.086, .5045, .478, .640), [], 400, [(0, 0, .04, .12)])                                                            # Fig. 4(e): charge of the quasiparticle against the filling factor
finish()
