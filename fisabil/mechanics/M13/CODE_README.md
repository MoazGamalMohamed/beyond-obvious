# Lecture 13: who brought down the bridge? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/resonance.py, 1 swing | a swing of period 3 s that takes a short push every 3 s or every 3.6 s, with and without friction | period, Q, moment of the push |
| sim/resonance.py, 2 curve | 36 rhythms of the push, three frictions; amplitude A and delay delta are measured from the motion | w, Q |
| sim/resonance.py, 3 kicks | a random force: direct motion beside the sum of kicks (Green function); width of the peak times memory time | Q |
| sim/resonance.py, 4 glass | the rim of a glass at 630 Hz under three tones | f0, Q, d |
| sim/resonance.py, 5 z | the peak of the Z boson for 2, 3, 4 kinds of neutrinos, with the light that the electrons lose, beside the 25 points of OPAL | widths Gh, Gl, Gn |
| sim/resonance.py, 6 bridge | the twist of the deck; an eddy is born at the front edge each time the deck is level and drifts with v/4; growth against wind speed beside the wind tunnel | P (period), W (width of the deck), zeta (friction), c (strength of the eddy) |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: x displacement, m mass, k stiffness, gamma friction, F0 push, omega rhythm of the push, omega_0 rhythm of the body, A amplitude, delta delay, Q quality factor, tau = 2m/gamma memory time, Gamma width of the Z peak, N_nu kinds of neutrinos, theta twist, D width of the deck, v wind speed, v_c critical speed. The motion is stepped from the forces; the formulas are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| swing, Q = 15 | 5.1 pushes high in step (sum of the series 5.3), never above 1.4 out of step |
| amplitude at 36 rhythms, Q = 3, 10, 30 | the law to 0.2 percent |
| sum of kicks against direct motion | 0.3 percent |
| width times memory, Q = 5 to 40 | 2.00 every time; theory 2 |
| glass after 6 s | 3.6 thousand on the tone, 600 with an error of 0.5 Hz |
| Z boson, 25 points, nothing tuned | chi squared 20 for three kinds, about ten thousand for two or four |
| critical wind speed | 9.50 m/s; formula 4D/tau_0 = 9.52 |
| wind tunnel | sign and shape agree up to about 19 m/s with one scale factor; above that the data keep rising and the model does not |

The strength of the eddy is chosen, so the time of growth (one degree to forty-five in about four minutes) is an illustration. The critical speed does not depend on it.

Data: OPAL, G. Abbiendi et al., Eur. Phys. J. C 19, 587 (2001), table 8; wind-tunnel tests of 1941 as drawn in D. Green, W. G. Unruh, Am. J. Phys. 74, 706 (2006), figure 7.
