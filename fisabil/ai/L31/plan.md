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
