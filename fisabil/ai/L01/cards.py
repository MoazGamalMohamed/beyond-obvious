"""cards.py OUT.json : the cuttings shown on the board of Lecture 1 (card.js), all real pieces of the papers.
Olazaran 1993 (history, with the text of the New York Times of July 1958), Mohri and Rostamizadeh 2013 (arXiv:1305.0208: lemma, theorem and proof), Griffiths 2026 (Notices of the AMS 73(5)).
The pictures are not kept in the repository; put olaz.pdf, mohri.pdf and grif.pdf in $PDFS and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards as C
passage('nyt', 'olaz.pdf', (7, 'The concept of the Perceptron was', 'child learns'), ['ninety-seven times', 'thirty to forty squares'], rim=.004)
Y = lambda p, ph: lines_of(words('mohri.pdf', p), ph)
cut('thm1', 'mohri.pdf', 2, (.255, Y(2, 'Theorem 1')[0][1] - .004, .745, Y(2, 'points with')[0][3] + .008), []); cut('thm2', 'mohri.pdf', 3, (.255, Y(3, 'there exist')[0][1] - .008, .745, Y(3, 'is bounded by')[0][3] + .008), [])
a, b = Y(2, 'Lemma 1')[0][1] - .006, Y(2, 'when the current hypothesis makes')[0][3] + .008; h = b - a; cut('mid', 'mohri.pdf', 2, (.12 + .76 * .24, a + .56 * h, .12 + .76 * .605, a + .885 * h), [(.35, .37, .625, .665)], 500)
cut('grif', 'grif.pdf', 1, (.05, .05, .95, .405), [])
passage('fund', 'olaz.pdf', (51, 'First, the emergence of symbolic', 'projects'), [('the funding agencies lost', 'confidence on'), ('cut the funding for', 'projects')])
json.dump(out, open(sys.argv[1], 'w')); print({k: len(v['src']) // 1000 for k, v in out.items()})
