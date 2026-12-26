"""cards.py OUT.json : the cuttings shown on the board of Lecture 9 (card.js).
nasa.pdf  Report of the Presidential Commission on the Space Shuttle Challenger Accident, vol. 1, Washington 1986, pp. 145-146 (NASA technical reports server 19860015255, public domain)
Put it in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
cut('six', 'nasa.pdf', 153, (.07, .085, .83, .425), [], 300)
cut('seven', 'nasa.pdf', 153, (.07, .43, .83, .805), [], 300)
cut('words', 'nasa.pdf', 152, (.49, .19, .935, .312), [], 400)
finish()
