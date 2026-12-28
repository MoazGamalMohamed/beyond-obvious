# L25 plan: sources and limits
Sources: Boltzmann machines and temperature (Ackley, Hinton, Sejnowski 1985), typical set (Shannon 1948; Cover and Thomas 2006, chapter 3), top-k (Fan et al. 2018), repetition feedback and nucleus sampling (Holtzman et al. 2020), locally typical sampling (Meister et al. 2023), min-p (Nguyen et al. 2025, notes only).

## Do not claim
- that top-p is the best way in general (one small model, four measures);
- that repetition has only this one cause (the script says that Holtzman et al. measured the feedback);
- that successive letters are independent: the law of large numbers is proved for independent tosses; for text it is only measured (1.93 against 0.55 bits per letter);
- that a high share of correct words means a text with a meaning (line 502);
- that the smallest test loss at tau = 1 holds for every model (training decreased this loss at tau = 1; Lecture 28 measures calibration).
