"""cards.py: the pieces of papers and the photographs that Lecture 25 shows. OUT.json = argument. PDFs lie in $PDFS (default /home/user/work/dl/), photographs in $PHOTOS.
Free papers (CC BY 4.0): Vlaic et al. 2017 (Nature Communications 8, 14549), Dvir et al. 2023 (arXiv:2206.08045, Nature 614, 445). Public domain: portrait of Ettore Majorana (Mondadori collection, 1930s) and his last letter (1938), both from Wikimedia Commons.
The others: title and reference set in type; what we show of their results is told in our own words or computed again by us."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('cooT', 12, 'Physical Review 104, 1189', '1956', '', 'Leon N. Cooper', 'Bound Electron Pairs in a Degenerate Fermi Gas', ['Bound Electron Pairs'])
quote('majT', 12, 'Il Nuovo Cimento 14, 171', '1937', '', 'Ettore Majorana', "Teoria simmetrica dell'elettrone e del positrone", ['Teoria simmetrica'])
quote('kitT', 12, 'Physics-Uspekhi 44, 131', '2001', '', 'A. Yu. Kitaev', 'Unpaired Majorana fermions in quantum wires', ['Unpaired Majorana fermions'])
quote('vlaT', 12, 'Nature Communications 8, 14549', '2017', '', "Sergio Vlaic, St\u00e9phane Pons, Tianzhen Zhang, Alexandre Assouline, Alexandre Zimmers et al.", 'Superconducting parity effect across the Anderson limit', ['parity effect'])
quote('dviT', 12, 'Nature 614, 445', '2023', '', 'Tom Dvir, Guanzhong Wang, Nick van Loo, Chun-Xiao Liu, Grzegorz P. Mazur et al.', 'Realization of a minimal Kitaev chain in coupled quantum dots', ['minimal Kitaev chain'])
quote('vloT', 12, 'Nature 650, 334', '2026', '', 'Nick van Loo, Francesco Zatelli, Gorm O. Steffensen, Bart Roovers, Guanzhong Wang et al.', 'Single-shot parity readout of a minimal Kitaev chain', ['Single-shot parity readout'])
quote('tenT', 12, 'Nature 641, 890', '2025', '', 'Sebastiaan L. D. ten Haaf, Yining Zhang, Qingzhen Wang, Alberto Bordin, Chun-Xiao Liu et al.', 'Observation of edge and bulk states in a three-site Kitaev chain', ['three-site Kitaev chain'])
quote('mouT', 12, 'Science 336, 1003', '2012', '', 'V. Mourik, K. Zuo, S. M. Frolov, S. R. Plissard, E. P. A. M. Bakkers, L. P. Kouwenhoven', 'Signatures of Majorana Fermions in Hybrid Superconductor-Semiconductor Nanowire Devices', ['Signatures of Majorana Fermions'])
quote('retT', 12, 'Nature 591, E30', '2021', '', 'Hao Zhang, Chun-Xiao Liu, Sasa Gazibegovic, Di Xu, John A. Logan et al.', 'Retraction Note: Quantized Majorana conductance', ['Retraction Note'])
quote('micT', 12, 'Nature 638, 651', '2025', '', 'Microsoft Azure Quantum', 'Interferometric single-shot parity measurement in InAs--Al hybrid devices', ['single-shot parity measurement'])
quote('legT', 12, 'Nature 654, E22', '2026', '', 'Henry F. Legg', 'On the robustness of topological gap detection via transport', ['On the robustness'])
quote('lutT', 12, 'Physical Review Letters 105, 077001', '2010', '', 'Roman M. Lutchyn, Jay D. Sau, S. Das Sarma', 'Majorana Fermions and a Topological Phase Transition in Semiconductor-Superconductor Heterostructures', ['Majorana Fermions'])
quote('oreT', 12, 'Physical Review Letters 105, 177002', '2010', '', 'Yuval Oreg, Gil Refael, Felix von Oppen', 'Helical Liquids and Majorana Bound States in Quantum Wires', ['Majorana Bound States'])
cut('dev', '2206.08045.pdf', 3, (.1437, .311, .502, .4125), [], 420)                                                                                # Fig. 1(g): the device under the electron microscope, colours of the authors
cut('dmap', '2206.08045.pdf', 3, (.532, .287, .868, .431), [], 420, [(0, 0, .018, .3)])                                                              # Fig. 1(h): two measured maps
cut('dlin', '2206.08045.pdf', 9, (.336, .2585, .884, .3925), [], 420, [(0, 0, .028, .2)])                                                           # Fig. 3(b): the conductance at both ends for three settings
P = os.environ.get('PHOTOS', '/home/user/work/photos/'); V = os.environ['PDFS'] + 'vl/'
save('grain', Image.open(V + 'v-002.png').convert('RGB')); save('many', Image.open(V + 'v-000.png').convert('RGB'))                                  # Vlaic et al., Fig. 1(c) and 1(a): one lead crystal, and many of them on indium arsenide
save('ettore', Image.open(P + 'majorana.jpg').convert('RGB').resize((552, 706))); save('letter', Image.open(P + 'maj_letter.jpg').convert('RGB'))
finish()
