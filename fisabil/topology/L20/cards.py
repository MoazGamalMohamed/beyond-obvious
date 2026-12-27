"""cards.py: the pieces of papers that Lecture 20 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free paper (CC BY 4.0): Meyer et al., Science Advances 11, eadz2408 (2025), arXiv:2509.22185.
The others: title and reference, or a few words, set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('bhz', 12, 'Science 314, 1757', '2006', '', 'B. Andrei Bernevig, Taylor L. Hughes, Shou-Cheng Zhang', 'Quantum Spin Hall Effect and Topological Phase Transition in HgTe Quantum Wells', ['Topological Phase Transition'])
quote('koni', 12, 'Science 318, 766', '2007', '', 'Markus K\\"onig, Steffen Wiedmann, Christoph Br\\"une, Andreas Roth, Hartmut Buhmann et al.', 'Quantum Spin Hall Insulator State in HgTe Quantum Wells', ['HgTe Quantum Wells'])
quote('roth', 12, 'Science 325, 294', '2009', '', 'Andreas Roth, Christoph Br\\"une, Hartmut Buhmann, Laurens W. Molenkamp, Joseph Maciejko et al.', 'Nonlocal Transport in the Quantum Spin Hall State', ['Nonlocal Transport'])
quote('nowa', 12, 'Nature Materials 12, 787', '2013', '', 'Katja C. Nowack, Eric M. Spanton, Matthias Baenninger, Markus K\\"onig, John R. Kirtley et al.', 'Imaging currents in HgTe quantum wells in the quantum spin Hall regime', ['Imaging currents'])
quote('meye', 12, 'Science Advances 11, eadz2408', '2025', '', 'Manuel Meyer, Jonas Baumbach, Sergey Krishtopenko, Adriana Wolf, Monika Emmerling et al.', 'Quantum spin Hall effect in III-V semiconductors at elevated temperatures: Advancing topological electronics', ['at elevated temperatures'])
quote('kang', 12, 'Nature 628, 522', '2024', '', 'Kaifei Kang, Bowen Shen, Yichen Qiu, Yihang Zeng, Zhengchao Xia et al.', 'Evidence of the fractional quantum spin Hall effect in moir\\\'e MoTe$_2$', ['fractional quantum spin Hall effect'])
quote('buet', 12, 'Nature Physics 7, 418', '2011', '', 'B. B\\"uttner, C. X. Liu, G. Tkachov, E. G. Novik, C. Br\\"une et al.', 'Single valley Dirac fermions in zero-gap HgTe quantum wells', ['Single valley'])
quote('calv', 12, 'Angewandte Chemie Int. Ed. 52, 7583', '2013', '', 'Florent Calvo, Elke Pahl, Michael Wormit, Peter Schwerdtfeger', 'Evidence for Low-Temperature Melting of Mercury owing to Relativity', ['owing to Relativity'])
short('zero', 13, 'longitudinal resistance should vanish in the zero temperature limit', ['should vanish'])   # Bernevig, Hughes, Zhang: Science 314, 1757 (2006), arXiv:cond-mat/0611399, page 9
cut('half', '2509.22185.pdf', 8, (.150, .420, .478, .6395), [], 420, [])                             # Fig. 2(A): current from end to end, meter between neighbours on one side
cut('sixth', '2509.22185.pdf', 8, (.478, .420, .800, .6395), [], 420, [])                            # Fig. 2(B): current between neighbours, meter far away
cut('heat', '2509.22185.pdf', 14, (.080, .390, .905, .556), [], 400, [])                            # Fig. 4(D): the reading of the first kind against temperature
cut('long', '2509.22185.pdf', 8, (.150, .640, .800, .850), [], 400, [])                             # Fig. 2(C): the reading against the length of the piece
finish()
