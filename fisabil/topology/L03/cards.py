"""cards.py OUT.json : the cuttings shown on the board of Lecture 3 (card.js).
Free to copy (Creative Commons BY): Pham et al. 2024 (2404.13017), Jin et al. 2024 (2407.03959) and the comment on it, Bechler and Masell 2026 (2610.22486): the exact parts of the PDF pages.
Not free to copy: Muehlbauer et al. 2009, Neubauer et al. 2009, Yu et al. 2010, Ritz et al. 2013, Milde et al. 2013: a few words set in type with the full reference; the six spots and the extra Hall signal are read off the printed
figures (data/six_spots.json, data/extra_hall.json) and drawn again by us. The marked words are the ones the lecture talks about. The pictures are not kept in the repository; put the PDFs in $PDFS/l3 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards as C


def column(k, pdf, parts, phrases, lo, hi, **o):                         # a passage in one column of a page: only the words between lo and hi (shares of the width)
    w = C.words; C.words = lambda f, p: [x for x in w(f, p) if lo < x[1] < hi]; passage(k, pdf, parts, phrases, **o); C.words = w


HALF = lambda f, p, ph: (0, .5) if lines_of(words(f'l3/{f}.pdf', p), ph)[0][0] < .5 else (.5, 1)      # the column in which a sentence begins
quote('ktnot', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      'This type of phase transition cannot occur in a superconductor nor in a Heisenberg ferromagnet.', ['nor in a Heisenberg ferromagnet'])
quote('skyrme', 13, 'Nuclear Physics 31, 556', '1962', '', 'T. H. R. Skyrme', 'A Unified Field Theory of Mesons and Baryons', ['Mesons and Baryons'])
quote('bp', 11, 'JETP Letters 22, 245', '1975', '', 'A. A. Belavin and A. M. Polyakov', 'Metastable States of Two-Dimensional Isotropic Ferromagnets', ['Two-Dimensional Isotropic Ferromagnets'])


def six():                                                                  # the six spots of the neutrons: centre and height of each as read from the printed map, the shape of a spot and the colours are ours
    import numpy as np; plt = plots(); from matplotlib.colors import LinearSegmentedColormap as cmap, LogNorm; S = data('six_spots')['spots']; f = plt.figure(figsize=(7.82, 5.72)); ax = f.add_axes([.165, .155, .60, .82]); cax = f.add_axes([.79, .155, .035, .82])
    q = np.linspace(-.08, .08, 401); x, y = np.meshgrid(q, q); z = .15 + sum(c * np.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * .0036 ** 2)) for a, b, c in S); m = cmap.from_list('n', ['#071b2e', '#12395a', '#2f7fa8', '#e8b04a', '#ffe9b0', '#ffffff'])
    im = ax.imshow(z, origin='lower', extent=(-.08, .08, -.08, .08), cmap=m, norm=LogNorm(.1, 300), interpolation='bilinear'); ax.add_patch(plt.Circle((0, 0), .019, color='#030c15')); ax.add_patch(plt.Circle((0, 0), .0378, fill=False, ls=(0, (5, 4)), lw=1.6, ec='#ffffff88'))
    ax.set(xticks=[-.05, 0, .05], yticks=[-.05, 0, .05]); ax.tick_params(labelsize=22, pad=7, colors='k', length=0); ax.set_xlabel(r'$q_x$ ($\mathrm{\AA}^{-1}$)', fontsize=25, labelpad=2); ax.set_ylabel(r'$q_y$ ($\mathrm{\AA}^{-1}$)', fontsize=25, labelpad=-4)
    ax.text(.075, -.074, 'read off and drawn again', fontsize=15, color='#cfe3ee', ha='right'); b = f.colorbar(im, cax=cax, ticks=[.1, 1, 10, 100]); b.set_label('neutrons (counts)', fontsize=22); cax.tick_params(labelsize=20, length=5); drawn('six', f)


def bumps():                                                                # the extra Hall signal of MnSi at ten temperatures, read curve by curve
    import numpy as np; plt = plots(); D = data('extra_hall')['curves']; f = plt.figure(figsize=(11.33, 7.90)); ax = f.add_axes([.105, .15, .865, .835]); violet = '#7a4fa3'
    for i, (T, P) in reversed(list(enumerate(D.items()))):
        x, y = np.array(P).T; o = 4 * i; ax.fill_between(x, o, o + np.maximum(y, 0), color='white', zorder=20 - 2 * i); ax.fill_between(x, o, o + np.maximum(y, 0), color=violet, alpha=.38, lw=0, zorder=20 - 2 * i); ax.plot(x, o + y, color=violet, lw=2.2, zorder=21 - 2 * i); ax.plot([x[0], x[-1]], [o, o], color='#3c454d', lw=.9, zorder=21 - 2 * i)
        ax.text(.2445, o + .1, f'{T} K', fontsize=24, va='center')
    ax.set(xlim=(.075, .265), ylim=(-2, 40.5), xticks=[.1, .15, .2, .25], yticks=[0, 10, 20, 30, 40]); ax.tick_params(labelsize=26, pad=8, length=10, width=1.7, right=False); ax.set_xlabel(r'magnetic field $B$ (T)', fontsize=28, labelpad=4); ax.set_ylabel(r'extra Hall signal (n$\Omega\,$cm), shifted', fontsize=27, labelpad=6)
    ax.text(.079, 38.6, 'curves read off the printed figure and drawn again', fontsize=18, color='#5b6470', va='center'); drawn('bumps', f)


six(); bumps()
short('cone', 12, r"``\dots\ this conical phase\\always has the lowest energy \dots''", ['this conical phase', 'always has the lowest energy']); fit('cone', 1951 / 318)
YU = ('Nature 465, 901', '17 June 2010', 'Real-space observation of a two-dimensional skyrmion crystal', 'X. Z. Yu, Y. Onose, N. Kanazawa, J. H. Park, J. H. Han, Y. Matsui, N. Nagaosa and Y. Tokura')
quote('yu', 12, *YU, '\\ldots\\ we observe skyrmions \\ldots\\ with a lattice spacing of 90 nm.', ['we observe skyrmions', 'a lattice spacing of 90 nm']); fit('yu', 1536 / 721)
quote('yu2', 13, *YU, '\\ldots\\ appears over a wide range of the phase diagram, including near zero temperature.', ['appears over a wide range of the phase diagram']); fit('yu2', 1536 / 641)
short('hallsign', 12.6, r"``\dots\ the sign of the signal is opposite\\to the normal Hall effect \dots''", ['the sign of the signal is opposite', 'to the normal Hall effect']); fit('hallsign', 1082 / 195)
short('ritz', 13.6, r"``\dots\ due to an unfortunate calculational mistake,\\a five times smaller value for $B^{\mathrm{eff}}\approx-2.5\,\mathrm{T}$ \dots''", ['due to an unfortunate calculational mistake', 'a five times smaller value for']); fit('ritz', 1082 / 239)
short('noextra', 14.6, r"``\dots\ the magnetization in the A-phase does not show\\an additional ferromagnetic contribution \dots''", ['does not show', 'an additional ferromagnetic contribution']); fit('noextra', 1082 / 195)
passage('pham', 'l3/2404.13017.pdf', (1, 'Here we show that skyrmions', 'vanishing skyrmion Hall effect'), ['a velocity up to 900 m/s', 'cancellation of the net topological charge'])
quote('milde', 12, 'Science 340, 1076', '31 May 2013', 'Unwinding of a skyrmion lattice by magnetic monopoles', 'P. Milde et al.', '\\ldots\\ vanish by a coalescence \\ldots\\ controlled by singular magnetic point defects.', ['vanish by a coalescence', 'singular magnetic point defects']); fit('milde', 1536 / 672)
column('jin', 'l3/2407.03959.pdf', (1, 'In this work, we predict', 'zero skyrmion charge'), ['we predict the skyrmion Hall effect in emerging altermagnets', 'zero skyrmion charge'], 0, 1)
X, Y, X1, Y1 = .083, .2295, .494, .3315                                   # the lines of the comment around its equation (1)
cut('edge', 'l3/2610.22486.pdf', 1, (X, Y, X1, Y1), [[(a - X) / (X1 - X), (b - Y) / (Y1 - Y), (c - X) / (X1 - X), (d - Y) / (Y1 - Y)] for a, b, c, d in [(.390, .2315, .491, .2440), (.086, .2455, .117, .2580), (.086, .3170, .491, .3300)]], 400)
column('comment', 'l3/2610.22486.pdf', (1, 'the numerically observed SkHE', 'a discretization artefact'), ['merely a discretization artefact'], *HALF('2610.22486', 1, 'In this Comment, we substantiate'))
finish()
