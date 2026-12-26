"""cards.py OUT.json : the cuttings shown on the board of Lecture 11 (card.js).
Real cuttings from one open article (CC BY 4.0): Deng et al., arXiv:2606.25036 (2026). Hall 1879 and Maxwell 1873 are in the public domain: their sentences, word for word, set in type.
Papers without a free PDF: the title, with the full reference. The pictures are not kept in the repository; put the PDF in $PDFS/l11 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

W = 'l11/deng2026.pdf'
cut('cornell', W, 1, (.105, .078, .935, .196), [], 300)                   # title and authors
for m, y in ((0, .3730), (1, .2652), (2, .1576)): cut(f'seat{m}', W, 16, (.6594 - .0404, y - .0312, .6594 + .0404, y + .0312), [], 700)      # Fig. 2b: the photographed seats m = 0, 1, 2
quote('maxwell', 12, 'A Treatise on Electricity and Magnetism, vol. II, p. 144', '1873', '', 'James Clerk Maxwell', '… the mechanical force which urges a conductor carrying a current across the lines of magnetic force, acts, not on the electric current, but on the conductor which carries it.', ['not on the electric current'])
quote('hall', 12, 'American Journal of Mathematics 2, 287', '1879', 'On a New Action of the Magnet on Electric Currents', 'E. H. Hall', '… just such as we should expect to see if the electric current were pressed, but not moved, toward one side of the conductor.', ['the electric current were pressed'])
quote('rough', 11, 'American Journal of Mathematics 2, 287', '1879', '', 'E. H. Hall', 'The experiments were hastily and roughly made …', ['hastily and roughly'])
quote('landau', 11, 'Zeitschrift für Physik 64, 629', '1930', '', 'L. Landau', 'Diamagnetismus der Metalle', ['Diamagnetismus'])
quote('sdh', 12, 'Nature 126, 500', '1930', '', 'L. Schubnikow and W. J. de Haas', 'A New Phenomenon in the Change of Resistance in a Magnetic Field of Single Crystals of Bismuth', ['Bismuth'])
quote('klitzing', 12, 'Phys. Rev. Lett. 45, 494', '1980', '', 'K. v. Klitzing, G. Dorda and M. Pepper', 'New Method for High-Accuracy Determination of the Fine-Structure Constant Based on Quantized Hall Resistance', ['Quantized Hall Resistance'])
quote('mit', 11, 'Science 372, 1318', '2021', '', 'R. J. Fletcher, A. Shaffer, C. C. Wilson et al.', 'Geometric squeezing into the lowest Landau level', ['lowest Landau level'])
finish()
