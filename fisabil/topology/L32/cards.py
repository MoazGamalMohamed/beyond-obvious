"""cards.py: the papers and pictures that Lecture 32 shows. OUT.json = argument. PDFs and pictures lie in $PDFS.
The sea level map: NASA/JPL-Caltech (free of copyright). Free paper (CC BY 4.0) of which a figure is shown: Xu, Zhu, Marston and others (arXiv:2306.12191). The others: title and reference set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('delT', 12, 'Science 358, 1075', '2017', '', 'Pierre Delplace, J. B. Marston, Antoine Venaille', 'Topological origin of equatorial waves', ['Topological origin'])
quote('halT', 12, 'Physical Review Letters 100, 013904', '2008', '', 'F. D. M. Haldane, S. Raghu', 'Possible realization of directional optical waveguides in photonic crystals with broken time-reversal symmetry', ['broken time-reversal symmetry'])
quote('wanT', 12, 'Nature 461, 772', '2009', '', r"Zheng Wang, Yidong Chong, J. D. Joannopoulos, Marin Solja\v{c}i\'c", 'Observation of unidirectional backscattering-immune topological electromagnetic states', ['backscattering-immune'])
quote('onoT', 12, 'Science 329, 297', '2010', '', 'Y. Onose, T. Ideue, H. Katsura, Y. Shiomi, N. Nagaosa, Y. Tokura', 'Observation of the magnon Hall effect', ['magnon Hall effect'])
quote('mntT', 12, 'Physical Review Letters 133, 156702', '2024', '', 'Zheyuan Liu, Makoto Ozeki, Shinichiro Asai, Shinichi Itoh, Takatsugu Masuda', 'Chiral split magnon in altermagnetic MnTe', ['Chiral split magnon'])
quote('ochT', 12, 'Nature Physics 20, 395', '2024', '', r'Kyrylo Ochkan, Raghav Chaturvedi, Viktor K\"onye and others', 'Non-Hermitian topology in a multi-terminal quantum Hall device', ['Non-Hermitian topology'])
save('kelF', Image.open(D + 'kelvin.jpg'))                                    # sea level on 24 April 2023: the warm wave is the band of high water along the equator
finish()
