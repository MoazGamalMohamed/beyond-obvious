# Lecture 31: a machine that draws (diffusion). Facts checked on the web Dec 27 2026
- Sohl-Dickstein, Weiss, Maheswaranathan & Ganguli, ICML 2015 (arXiv:1503.03585): "systematically and slowly destroy structure in a data distribution through an iterative forward diffusion process"; idea from non-equilibrium statistical physics (Jarzynski 1997); for small steps the way back has the same form as the way out (Feller 1949).
- Ho, Jain & Abbeel, NeurIPS 2020 (arXiv:2006.11239), DDPM: T = 1000, beta from 1e-4 to 0.02; loss = E |eps - eps_theta(sqrt(abar_t) x0 + sqrt(1 - abar_t) eps, t)|^2;
  way back x_{t-1} = (x_t - beta_t/sqrt(1 - abar_t) eps_theta)/sqrt(alpha_t) + sigma_t z; U-Net, 35.7 million parameters for CIFAR10, FID 3.17; same as denoising score matching and annealed Langevin dynamics.
- Anderson 1982 (Stoch. Proc. Appl. 12, 313): the reversed diffusion has the drift f - g^2 grad log p. Song et al., ICLR 2021 (arXiv:2011.13456): SDE and probability-flow ODE.
- Tweedie's formula (Robbins 1956; Efron 2011): E[x0 | x] = x + s^2 grad log p(x) for x = x0 + s n. Vincent 2011: denoising = score matching.
- Ho & Salimans 2022 (arXiv:2207.12598), classifier-free guidance: (1 + w) s(x, c) - w s(x); label dropped with chance 0.1 to 0.2 in training; ImageNet 64: w = 0: FID 1.8, IS 54; w = 1: 12.6, 170; w = 4: 26, 260 (clearer and less varied).
- Rombach et al., CVPR 2022 (arXiv:2112.10752), latent diffusion: autoencoder with down-sampling 4 or 8, cross-attention to the text (Lecture 20), 1.45 billion parameters, LAION-400M.
- Kadkhodaie, Guth, Simoncelli & Mallat, ICLR 2024 (arXiv:2310.02557): two networks trained on two separate sets of 100 000 faces draw almost the same picture from the same noise; with 100 pictures they memorise.
- Carlini et al. 2023 (arXiv:2301.13188): 109 near copies of training pictures out of 175 million pictures drawn by Stable Diffusion (350 000 most repeated captions, 500 each); repeated pictures are the ones that come back.

## Facts checked in the sources (Dec 28)
- Carlini et al., "Extracting Training Data from Diffusion Models" (arXiv:2301.13188, USENIX Security 2023): they took the 350 000 MOST REPEATED pictures of the training set of Stable Diffusion, asked 500 times for the caption of each (175 million pictures); 94 near copies found by the program, 13 more by eye: 109. Only pictures repeated often came back (mostly 100 times or more).
- Stable Diffusion v1 (model card, Rombach et al. arXiv:2112.10752): encoder with factor f = 8, picture H x W x 3 to latent H/f x W/f x 4: 512 x 512 x 3 = 786 432 numbers to 64 x 64 x 4 = 16 384.
- Kadkhodaie, Guth, Simoncelli, Mallat (arXiv:2310.02557, ICLR 2024, oral): two networks trained on non-overlapping halves learn nearly the same score, and so nearly the same pictures, when the number of pictures is large enough; with few pictures each repeats its own lessons.
- Kamb and Ganguli (arXiv:2412.20292, ICML 2025, oral): locality and equal weights at all places keep the network away from the exact answer, which could only repeat the lessons.
- Biroli, Bonnaire, de Bortoli, Mezard, Nature Communications 2024 (arXiv:2402.18491): the choice of the class ("speciation") begins when the largest variance of the cloud, multiplied by e^{-2t}, equals 1; in our notation sigma^2 = Lambda. Raya and Ambrogioni, NeurIPS 2023 (arXiv:2305.19693): the same as spontaneous symmetry breaking.
- Sohl-Dickstein et al., ICML 2015: the first diffusion model, from the physics of systems out of equilibrium. Ho, Jain, Abbeel, NeurIPS 2020 (DDPM). Song et al., ICLR 2021 (stochastic differential equations). Song, Meng, Ermon, ICLR 2021 (DDIM). Karras et al. 2022 (arXiv:2206.00364), the form that we use. Ho and Salimans 2022 (classifier-free guidance). Anderson, Stoch. Proc. Appl. 12, 313 (1982): the reversed process.
- Einstein, Ann. Phys. 322, 549 (1905); Perrin 1909 counted Avogadro's number with it.
- AlphaFold 3 (Abramson et al., Nature 630, 493, 2024): the places of the atoms are drawn by a diffusion model.
- Largest variance of our 60 000 digits: Lambda = 92.5 (sum of all: 620.9), sqrt(Lambda) = 9.62; between the ten means 69.2.
- 28 x 28 = 784 points; black or white: 2^784 = 1.0 x 10^236 pictures.
- 60 000 pictures x 784 numbers = 4.7 x 10^7 numbers against 7.1 x 10^5 weights: the network cannot store its lessons.
