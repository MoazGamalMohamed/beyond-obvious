"""cards.py OUT.json : the cuttings shown on the board of Lecture 5 (card.js).
None of these papers is free to copy: Bradlyn et al. 2017 (1703.02050), Vergniory et al. 2022 (2105.09954), Inbar et al. 2023 (2208.05492), Bloch 1980, Ben Dahan et al. 1996. The board shows a title or a few words in quotation
marks, set in type, with the full reference. The marked words are the ones the lecture talks about. The PDFs of the first three lie in $PDFS/L5 (only the lines with the title are cut)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
quote('pendula', 13, 'Proceedings of the Royal Society A 371, 24', '10 June 1980', 'Memories of electrons in crystals', 'F. Bloch', r"``\,\dots{} seen to `migrate' along the rod\\from pendulum to pendulum.''", ['from pendulum to pendulum']); fit('pendula', 1536 / 511)
quote('filled', 13, 'Proceedings of the Royal Society A 371, 24', '10 June 1980', 'Memories of electrons in crystals', 'F. Bloch', r"``\,\dots{} closed shells have their analogue in filled bands.''", ['filled bands'])
quote('paris', 13, 'Physical Review Letters 76, 4508', '10 June 1996', '', 'Maxime Ben Dahan, Ekkehard Peik, Jakob Reichel, Yvan Castin and Christophe Salomon', 'Bloch Oscillations of Atoms in an Optical Potential', ['Bloch Oscillations of Atoms'])
passage('twist', 'L5/inbar.pdf', (1, 'The Quantum Twisting Microscope', 'The Quantum Twisting Microscope'), ['Quantum Twisting Microscope'])
short('atomic', 27.4, r"``\dots\ cannot be continued to any atomic limit without \dots\ closing a gap or breaking a symmetry.''", ['cannot be continued to any atomic limit', 'closing a gap or breaking a symmetry']); fit('atomic', 2112 / 148)
passage('catalog', 'L5/vergniory.pdf', (1, 'All Topological Bands of', 'Stoichiometric Materials'), ['All Topological Bands'])
short('half', 14, r"``\dots\ 52.65\% of all materials are topological \dots''", ['52.65% of all materials are topological']); fit('half', 1721 / 179)
finish()
