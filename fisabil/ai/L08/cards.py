"""cards.py OUT.json : the cuttings shown on the board of Lecture 8 (card.js).
eos.pdf   J. Cohen, S. Kaur, Y. Li, J. Z. Kolter, A. Talwalkar, Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability, ICLR 2021, arXiv:2103.00065v3
Put it in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
cut('title', 'eos.pdf', 1, (.165, .093, .84, .1885), [], 400)
old = lambda a, b, c, d: ((.01 + a * .69) / .70, b * .219 / .224, (.01 + c * .69) / .70, d * .219 / .224)
cut('figure', 'eos.pdf', 1, (.17, .693, .87, .917), [old(.085, .757, .675, .82), old(.0, .925, .81, .985)], 450)
finish()
