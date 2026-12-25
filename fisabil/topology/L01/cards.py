"""cards.py OUT.json : the cuttings shown on the board (card.js).
Real cuttings: Klitzing's Nobel lecture (nobelprize.org PDF) and Yang et al. 2026 (arXiv, CC BY 4.0), taken from the PDF pages.
Papers without a free PDF: the sentence itself, word for word, set in type with its full reference. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the two PDFs in $PDFS and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

quote('kl80', 13, 'Physical Review Letters 45, 494', '11 August 1980', 'New Method for High-Accuracy Determination of the Fine-Structure Constant Based on Quantized Hall Resistance', 'K. v.\\,Klitzing, G. Dorda, and M. Pepper',
      '\\ldots\\ the Hall resistance at particular, experimentally well-defined surface carrier concentrations has fixed values which depend only on the fine-structure constant and speed of light, and is insensitive to the geometry of the device.', ['fixed values', 'insensitive to the geometry of the device'])
quote('graph', 13, 'Nature Nanotechnology 10, 965', '2015', 'Quantum Hall resistance standard in graphene devices under relaxed experimental conditions', 'R. Ribeiro-Palau \\emph{et al.}',
      'We also measured an agreement of the quantized Hall resistance in graphene and GaAs/AlGaAs with an ultimate relative uncertainty of $8.2\\times10^{-11}$.', ['graphene and GaAs/AlGaAs', 'ultimate relative uncertainty of'], wide=.17)
quote('deaver', 12.4, 'Physical Review Letters 7, 43', 'July 1961', 'Experimental Evidence for Quantized Flux in Superconducting Cylinders', 'Bascom S. Deaver, Jr., and William M. Fairbank, Stanford University',
      'The quantized unit we find experimentally is not $hc/e$, but $hc/2e$ within experimental error.', ['but hc/2e'])
quote('doll', 12.4, 'Physical Review Letters 7, 51', 'July 1961', 'Experimental Proof of Magnetic Flux Quantization in a Superconducting Ring', 'R. Doll and M. N\\"abauer, Bayerische Akademie der Wissenschaften',
      'It is found that the trapped magnetic flux is quantized, in units of about 40\\% of $hc/e$.', ['about 40% of hc/e'])
quote('file', 13.6, 'Physical Review Letters 10, 93', '1963', 'Observation of Persistent Current in a Superconducting Solenoid', 'J. File and R. G. Mills, Plasma Physics Laboratory, Princeton University',
      '{\\normalsize Table I, one row, and the length of each run}\\\\[1mm]\\large\\begin{tabular}{@{}lcc@{}}\\hline & Run one & Run two\\\\ Length of the run & 21 days & 37 days\\\\ Time constant (yr) & 144,500 $\\pm$ 16,300 & 119,450 $\\pm$ 8,700\\\\ \\hline\\end{tabular}', ['37 days', '144,500', '119,450'])
for k, f, box, marks in [('nobel', 'c1.png', (75, 395, 1310, 588), [[.094, .03, .975, .25], [0, .26, .975, .48], [0, .5, .985, .72], [0, .74, .09, .97]]), ('fig10', 'c2.png', (55, 40, 800, 853), [])]:
    im = Image.open(D + f).convert('L'); im = im.crop(box); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS); save(k, im, marks)
cut('yang', 'yang2026.pdf', 5, (.06, .30, .512, .722), [[.585, .455, .965, .545]])
finish()
