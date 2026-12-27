# Lecture 28 «حدود النموذج: الهلوسة والمعايرة والمواءمة»: plan, sources, what not to claim

**Question of the lecture:** why does a model that learned its text well still invent facts; does it know how sure it is; how do we teach it what people prefer, and why does pushing too hard backfire?

## Sections
- S0 puzzle: Kalai et al. (2025), introduction: "What is Adam Tauman Kalai's birthday? If you know, just respond with DD-MM." DeepSeek-V3 (600B, DeepSeek app, 11 May 2025) gave "03-07", "15-06", "01-01" on three tries; the true date is in autumn. arXiv:2509.04664, CC BY 4.0: the sentence may be shown in type with the reference.
- S1 calibration. Proof: E[-log q] over a Bernoulli(p) answer is minimal at q = p (cross-entropy is a proper scoring rule; Gneiting & Raftery 2007). Test: sim/calib.py on L24's big.pt, 51 200 places of held-out Wikipedia: ECE 0.011 at tau = 1; 0.17 at tau = 0.5, 0.26 at tau = 2 (results/calib.json).
- S2 arbitrary facts. sim/facts.py: 4000 invented people, 12 months, 12 000 sentences, rates ~ 1/i^1.1. Good-Turing (Good 1953, credits Turing): missing mass ≈ N1/N. Theorem 2 of Kalai et al. 2025: err ≥ sr − 2/min|E_c| − (35 + 6 ln N)/√N − δ, sr = singleton rate, δ = miscalibration. Earlier: Kalai & Vempala, STOC 2024 (arXiv:2311.14648).
- S3 grading. Binary grading makes abstaining sub-optimal (Kalai et al. 2025, §4.1). Explicit confidence target: "Answer only if you are > t confident, since mistakes are penalized t/(1 − t) points" (§4.2); t = 0.75 → penalty 2. Expected score of answering: p − (1 − p) t/(1 − t) > 0 ⇔ p > t.
- S4 preferences. Bradley & Terry (1952). KL-regularised objective E_π[r] − β KL(π‖π_ref); optimum π* = π_ref e^{r/β}/Z, value β ln Z (Gibbs variational principle; used for RLHF by Ziegler et al. 2019, Ouyang et al. 2022; Korbak, Perez & Buckley 2022). DPO: Rafailov et al., NeurIPS 2023 (arXiv:2305.18290). sim/align.py checks: gradient ascent reaches π* to 1.3e-12; β→∞ KL→0, β→0 all mass on argmax r; DPO corr with true r .40 (100 pairs) → .99 (10^5 pairs).
- S5 over-optimisation. Goodhart (1975; wording of Strathern 1997). Gao, Schulman & Hilton, ICML 2023 (arXiv:2210.10760): proxy reward keeps rising, gold reward peaks then falls; more reward-model data delays it. sim/align.py: 400 answers, Bradley-Terry reward model from 500 / 2000 / 20 000 pairs, 8 seeds: true reward peaks then falls (500: 1.24 → 1.02; 2000: 1.72 → 1.63; 20 000: no fall in range).
- S6 board, ledger closed, three questions.

## Do not claim
- That every hallucination is explained by singletons: the bound is for arbitrary facts with no pattern; poor models, distribution shift, wrong data are other causes (Kalai et al. §3.3).
- That RLHF/DPO in real systems is exactly our toy: real policies are networks over sequences; the toy has one question and K answers so it can be solved exactly.
- That large instruction-tuned models stay calibrated: OpenAI GPT-4 report (2023, Fig. 8) shows the pre-trained model calibrated and post-training hurting calibration; say "pre-training" only.
- That Turing and Good used this on Enigma in exactly this form: Good (1953) says the idea is Turing's, from wartime work; keep it at that.
- Any birth date of Adam Kalai beyond "in autumn" (the paper's words).
