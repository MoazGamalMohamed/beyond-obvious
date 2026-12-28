"""cards.py: the pieces of papers and the photograph that Lecture 27 shows. OUT.json = argument. Photographs lie in $PHOTOS.
Public domain: portrait of Dmitri Mendeleev (1890s, Wikimedia Commons). Free paper (CC BY 4.0): Bunkov and Gazizulin 2020 (Scientific Reports 10, 20120); its measured points are read off its Fig. 4 and drawn again by us on the board.
The others: title and reference set in type; what we show of their results is told in our own words or computed again by us."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('dysT', 12, 'Journal of Mathematical Physics 3, 1199', '1962', '', 'Freeman J. Dyson', 'The Threefold Way. Algebraic Structure of Symmetry Groups and Ensembles in Quantum Mechanics', ['The Threefold Way'])
quote('altT', 12, 'Physical Review B 55, 1142', '1997', '', 'Alexander Altland, Martin R. Zirnbauer', 'Nonstandard symmetry classes in mesoscopic normal-superconducting hybrid structures', ['Nonstandard symmetry classes'])
quote('schT', 12, 'Physical Review B 78, 195125', '2008', '', 'Andreas P. Schnyder, Shinsei Ryu, Akira Furusaki, Andreas W. W. Ludwig', 'Classification of topological insulators and superconductors in three spatial dimensions', ['Classification of topological insulators and superconductors'])
quote('kitT', 12, 'AIP Conference Proceedings 1134, 22', '2009', '', 'Alexei Kitaev', 'Periodic table for topological insulators and superconductors', ['Periodic table'])
quote('fidT', 12, 'Physical Review B 81, 134509', '2010', '', 'Lukasz Fidkowski, Alexei Kitaev', 'Effects of interactions on the topological classification of free fermion systems', ['Effects of interactions'])
quote('bunT', 12, 'Scientific Reports 10, 20120', '2020', '', 'Y. M. Bunkov, R. R. Gazizulin', r'Direct observation of the specific heat of Majorana quasiparticles in superfluid $^3$He-B', ['specific heat of Majorana quasiparticles'])
quote('krbT', 12, 'Journal of Physics A 33, L229', '2000', '', u'Milan Krb\u00e1lek, Petr \u0160eba', 'The statistical properties of the city transport in Cuernavaca (Mexico) and random matrix ensembles', ['city transport in Cuernavaca'])
quote('lohT', 12, 'Nature 553, 55', '2018', '', 'Michael Lohse, Christian Schweizer, Hannah M. Price, Oded Zilberberg, Immanuel Bloch', 'Exploring 4D quantum Hall physics with a 2D topological charge pump', ['4D quantum Hall physics'])
quote('zilT', 12, 'Nature 553, 59', '2018', '', 'Oded Zilberberg, Sheng Huang, Jonathan Guglielmon, Mohan Wang, Kevin P. Chen et al.', 'Photonic topological boundary pumping as a probe of 4D quantum Hall physics', ['4D quantum Hall physics'])
P = os.environ.get('PHOTOS', '/home/user/work/photos/')
save('mend', Image.open(P + 'l27/mendeleev.jpg').convert('RGB').resize((560, 712)))
finish()
