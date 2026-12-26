"""cards.py: the pieces of papers that Lecture 15 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/).
Free paper (CC BY 4.0): Mittal et al., arXiv:2603.22173. The others: title and reference, set in type."""
import sys, os, json, base64; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

S = 'l15/2603.22173.pdf'
cut('mitb', S, 8, (.075, .243, .42, .42), [], 460, [(0, 0, .075, .135)])                          # Fig. 6(b): the measured number against the knob, half where it jumps
quote('wal', 12, 'Physical Review 71, 622', '1947', '', 'P. R. Wallace', 'The Band Theory of Graphite', ['Band Theory of Graphite'])
quote('tar', 12, 'Nature 483, 302', '2012', '', 'L. Tarruell, D. Greif, T. Uehlinger, G. Jotzu, T. Esslinger', 'Creating, moving and merging Dirac points with a Fermi gas in a tunable honeycomb lattice', ['moving and merging Dirac points'])
quote('kle', 12, 'Zeitschrift für Physik 53, 157', '1929', '', 'O. Klein', 'Die Reflexion von Elektronen an einem Potentialsprung nach der relativistischen Dynamik von Dirac', ['Potentialsprung'])
quote('nov', 12, 'Nature 438, 197', '2005', '', 'K. S. Novoselov, A. K. Geim, S. V. Morozov et al.', 'Two-dimensional gas of massless Dirac fermions in graphene', ['massless Dirac fermions'])
quote('zha', 12, 'Nature 438, 201', '2005', '', 'Y. Zhang, Y.-W. Tan, H. L. Stormer, P. Kim', "Experimental observation of the quantum Hall effect and Berry's phase in graphene", ["Berry's phase"])
quote('sem', 12, 'Physical Review Letters 53, 2449', '1984', '', 'G. W. Semenoff', 'Condensed-Matter Simulation of a Three-Dimensional Anomaly', ['Three-Dimensional Anomaly'])
quote('nai', 12, 'Science 320, 1308', '2008', '', 'R. R. Nair, P. Blake, A. N. Grigorenko et al.', 'Fine Structure Constant Defines Visual Transparency of Graphene', ['Fine Structure Constant'])
quote('mog', 12, 'Nature Physics 18, 390', '2022', '', 'M. Mogi, Y. Okamura, M. Kawamura et al.', 'Experimental signature of the parity anomaly in a semi-magnetic topological insulator', ['parity anomaly'])
quote('mit', 12, 'arXiv:2603.22173', '2026', '', 'N. Mittal, T. Villain, M. Demouchy et al.', 'A two-dimensional realization of the parity anomaly', ['parity anomaly'])
F = os.environ.get('L7CARDS', '/home/user/work/eng/l7/cards.json')                                                  # Dirac in 1933 (Nobel Foundation, public domain): the portrait cut out by Lecture 7
if os.path.exists(F): out['face_dirac'] = json.load(open(F))['face_dirac']; open(f'{JPG}/face_dirac.jpg', 'wb').write(base64.b64decode(out['face_dirac']['src'].split(',')[1]))
finish()
