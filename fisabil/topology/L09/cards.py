"""cards.py OUT.json : the cuttings shown on the board of Lecture 9 (card.js).
Real cuttings from two open articles (CC BY 4.0): Meier, An, Gadway, Nat. Commun. 7, 13986 (2016), and Kiczynski et al., Nature 606, 694 (2022). Papers without a free PDF: the title or one sentence, word for word,
set in type with its full reference. The pictures are not kept in the repository; put the PDFs in $PDFS/l9 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

M, S = 'l9/meier16.pdf', 'l9/kic22.pdf'
cut('end', M, 5, (.6790, .0658, .918, .1660), [], 520)                    # Fig. 4b: the state at the end, calculated and measured
cut('sign', M, 5, (.0830, .1995, .4705, .2803), [], 420, [(0, 0, .03, .10)])                  # Fig. 3c: opposite hands stay, equal hands run away
cut('middle', M, 5, (.536, .1861, .919, .2884), [], 420)                  # Fig. 4c: the boundary in the middle
cut('twinA', S, 2, (.083, .3405, .4898, .4042), [], 420)                  # Fig. 1e: ten dots, every dot has a partner
cut('twinB', S, 2, (.083, .4321, .4898, .4947), [], 420)                  # Fig. 1f: one lonely dot at each end
cut('flowA', S, 5, (.3793, .0717, .6375, .2429), [], 420)                 # Fig. 3b: no current in the middle
cut('flowB', S, 5, (.6626, .2455, .9236, .3481), [], 420)                 # Fig. 3f: a current in the middle, two peaks
passage('meier', M, (1, 'Observation of the topological soliton', 'Su–Schrieffer–Heeger model'), ['topological soliton state'])
passage('sydney', S, (1, 'Engineering topological states in', 'semiconductor quantum dots'), ['Engineering topological states'])
quote('jr', 11, 'Phys. Rev. D 13, 3398', '15 June 1976', '', 'R. Jackiw and C. Rebbi', 'Solitons with fermion number 1/2', ['fermion number 1/2'])
quote('ssh80', 12, 'Phys. Rev. B 22, 2099', '1980', 'Soliton excitations in polyacetylene', 'W. P. Su, J. R. Schrieffer and A. J. Heeger', 'The neutral soliton has spin one-half while the charged solitons have spin zero.', ['neutral soliton has spin one-half', 'charged solitons have spin zero'])
quote('esr', 11, 'Phys. Rev. B 20, 223', '1979', '', 'B. R. Weinberger, J. Kaufer, A. J. Heeger, A. Pron and A. G. MacDiarmid', 'Magnetic susceptibility of doped polyacetylene', ['doped polyacetylene'])
finish()
