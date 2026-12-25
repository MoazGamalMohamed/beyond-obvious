"""cards.py OUT.json : the cuttings shown on the board of Lecture 5 (card.js).
Real cuttings from the arXiv versions: Bradlyn et al. 2017 (1703.02050), Vergniory et al. 2022 (2105.09954), Inbar et al. 2023 (2208.05492). The papers of Bloch (1980) and of Ben Dahan et al. (1996) are not free:
title and full reference are set in type, with a few words of Bloch in quotation marks. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDFs in $PDFS/L5 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
quote('pendula', 13, 'Proceedings of the Royal Society A 371, 24', '10 June 1980', 'Memories of electrons in crystals', 'F. Bloch', r"``\,\dots{} the motion of one of them was seen to `migrate' along the rod from pendulum to pendulum.''", ['from pendulum to pendulum'])
quote('filled', 13, 'Proceedings of the Royal Society A 371, 24', '10 June 1980', 'Memories of electrons in crystals', 'F. Bloch', r"``\,\dots{} closed shells have their analogue in filled bands.''", ['filled bands'])
quote('paris', 13, 'Physical Review Letters 76, 4508', '10 June 1996', '', 'Maxime Ben Dahan, Ekkehard Peik, Jakob Reichel, Yvan Castin and Christophe Salomon', 'Bloch Oscillations of Atoms in an Optical Potential', ['Bloch Oscillations of Atoms'])
passage('twist', 'L5/inbar.pdf', (1, 'The Quantum Twisting Microscope', 'The Quantum Twisting Microscope'), ['Quantum Twisting Microscope'])
passage('atomic', 'L5/bradlyn.pdf', (3, 'Definition 1 An insulator', 'breaking a symmetry'), [('it cannot be continued to', 'breaking a symmetry')])
passage('catalog', 'L5/vergniory.pdf', (1, 'All Topological Bands of', 'Stoichiometric Materials'), ['All Topological Bands'])
passage('half', 'L5/vergniory.pdf', (1, 'We find that 52.65 of', 'topological band'), ['52.65 of all materials are topological'])
finish()
