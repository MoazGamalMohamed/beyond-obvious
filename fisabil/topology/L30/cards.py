"""cards.py: the papers that Lecture 30 shows. OUT.json = argument. PDFs lie in $PDFS.
Free papers (CC BY 4.0), of which figures are shown: Satzinger et al. (arXiv:2104.01180, Science 2021), Mishra et al. (arXiv:2105.09102, Nature 2021). The others: title and reference set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('werT', 12, 'Science 388, 730', '2025', '', 'Thomas Werkmeister, James R. Ehrets, Marie E. Wesson and others', 'Anyon braiding and telegraph noise in a graphene interferometer', ['Anyon braiding'])
quote('wilT', 12, 'Physical Review Letters 49, 957', '1982', '', 'Frank Wilczek', 'Quantum Mechanics of Fractional-Spin Particles', ['Fractional-Spin Particles'])
quote('aroT', 12, 'Physical Review Letters 53, 722', '1984', '', 'Daniel Arovas, J. R. Schrieffer, Frank Wilczek', 'Fractional Statistics and the Quantum Hall Effect', ['Fractional Statistics'])
quote('nakT', 12, 'Nature Physics 16, 931', '2020', '', 'J. Nakamura, S. Liang, G. C. Gardner, M. J. Manfra', r'Direct observation of anyonic braiding statistics', ['anyonic braiding statistics'])
quote('barT', 12, 'Science 368, 173', '2020', '', 'H. Bartolomei, M. Kumar, R. Bisognin and others', 'Fractional statistics in anyon collisions', ['anyon collisions'])
quote('wenT', 12, 'International Journal of Modern Physics B 4, 239', '1990', '', 'X. G. Wen', 'Topological orders in rigid states', ['Topological orders'])
quote('kitT', 12, 'Annals of Physics 303, 2', '2003', '', 'A. Yu. Kitaev', 'Fault-tolerant quantum computation by anyons', ['by anyons'])
quote('satT', 12, 'Science 374, 1237', '2021', '', 'K. J. Satzinger, Y. Liu, A. Smith, C. Knapp and others', 'Realizing topologically ordered states on a quantum processor', ['topologically ordered states'])
quote('misT', 12, 'Nature 598, 287', '2021', '', 'Shantanu Mishra, Gon\u00e7alo Catarina, Fupeng Wu, Ricardo Ortiz and others', 'Observation of fractional edge excitations in nanographene spin chains', ['fractional edge excitations'])
quote('xuT', 12, 'Nature Physics 20, 1469', '2024', '', 'Shibo Xu, Zheng-Zhi Sun, Ke Wang, Hekang Li and others', 'Non-Abelian braiding of Fibonacci anyons with a superconducting processor', ['Fibonacci anyons'])
cut('sat', '2104.01180.pdf', 3, (.115, .070, .437, .272), [], 400, [(0, 0, .06, .07)])                                                          # Fig. 1(A): the measured value of every rule on 31 qubits
cut('satD', '2104.01180.pdf', 3, (.648, .505, .795, .690), [], 400)
import subprocess, tempfile
from PIL import Image
d = tempfile.mkdtemp(); subprocess.run(['pdfimages', '-j', '-f', '3', '-l', '3', os.path.join(os.environ.get('PDFS', '/home/user/work/dl/'), '2105.09102.pdf'), d + '/m'], check=True)
im = Image.open(d + '/m-000.jpg').convert('RGB'); W, H = im.size; save('misE', im.crop((int(.0 * W), int(.838 * H), int(.303 * W), int(.985 * H))))     # Fig. 1(e): a chain of triangulene molecules, seen with a tunnelling microscope
save('misF', im.crop((int(.343 * W), int(.262 * H), int(.539 * W), int(.688 * H))))                                                               # Fig. 1(f): an open chain of 16 molecules
finish()
