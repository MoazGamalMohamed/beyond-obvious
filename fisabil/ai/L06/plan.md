# Lecture 6: «الموتِّرات والاشتقاق التلقائيّ: كلّ المشتقّات في مرور واحد» (tensors and automatic differentiation)

Question: a calculation has thousands of operations. How much does each one affect the last number, and how do we find out in one pass? Three parts: what is a calculation made of, why is backward cheaper, how do we build the machine and trust it?

Steps
1. Tensor. Table with a shape; the physicist's tensor obeys a rule under rotation, ours does not; one line for a whole stack.
2. Graph. One neuron in four operations (6, 5, 4, 16); no loops; every operation knows its own derivative.
3. Backward. Impact; 1, 8, 8, 8, 16, 24; proof of the sum over the children; question 3*3; proof of the factor five; memory is the price.
4. Machine. Value, parents, rules; backward(); matrix rule and its shape; copy becomes sum; zero first.
5. Test. Checker, line by hand, price, the question of Linnainmaa on the weather of Lorenz.
6. Ball through air; three limits; page 27 of the thesis beside our line.

| Line | Said | Source |
|---|---|---|
| 1, 5 | sunny afternoon, Copenhagen park, 1970 | Griewank, Documenta Math., Extra Volume ISMP (2012), p. 389 |
| 4 | 27 thousand operations | our own program of line 508, 27200; not his |
| 7 | 63 years | 2e9 s / 3.156e7 |
| 204, 306-309 | 6, 5, 4, 16 and 1, 8, 8, 8, 16, 24 | check.py; by hand |
| 321, 506 | at most five; twice a run | proof in the notes; cost.py, ratio 1.9 at 100000 parameters |
| 502 | 42 derivatives, below 1e-9 | check.py: 3.7e-10 |
| 503 | 12000 pictures, same numbers | check.py: 1.1e-16 |
| 505 | 35 minutes; 2 hundredths of a second | cost.py: 2 P T_L from the measured T_L; .0203 s |
| 508-510 | 27200 operations; 9.3381e-6 against 9.3382e-6 | roundoff.py |
| 602-608 | ring 6 m; 3.34, .95, .32, .11 m, eighth 2 mm | ball.py |
| 609 | wings, weather | Jameson, J. Sci. Comput. 3, 233 (1988); Griewank 2012 |
| 614-616 | page 27, steps 12 and 20 | the scan of the thesis; step 20 is on page 28 |
| 617 | chemistry before, weather and networks after | Griewank 2012: Ostrovsky et al.; Werbos |

Do not claim: that Linnainmaa was the only or surely the first one; that he did it for learning machines; that the checker was run for 35 minutes (it is two runs a parameter times the measured time); that factor five holds for the clock in every program (it counts operations); that the adjoint's Arabic name «الأثر» is from a dictionary (they have القرين, المرافق); that no formula at all exists for drag (none ready for this path); that real basketball shots were measured.
