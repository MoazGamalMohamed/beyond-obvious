# L26 plan: sources and limits
Sources: in-context learning (Brown et al. 2020; Olsson et al. 2022), instruction tuning (Wei et al. 2022; Ouyang et al. 2022), loss on the question (Shi et al. 2024, notes), catastrophic forgetting (McCloskey, Cohen 1989), replay or rehearsal (Robins 1995), quadratic penalty (Kirkpatrick et al. 2017, notes), LoRA (Hu et al. 2022; forgetting in large models: Biderman et al. 2024), intrinsic dimension (Aghajanyan et al. 2021), 1000 examples (LIMA, Zhou et al. 2023), data contamination (Sainz et al. 2023).

## Do not claim
- that LoRA forgets less because it changes fewer weights: ranks 4 and 16 forget less than rank 1 here (4.55 and 4.33 bits against 5.39; each rank has its own learning rate);
- that rank one is always enough (two simple rules, one small model);
- that the harmonic approximation describes the full fine-tuning run (10.5 bits is far from the minimum; it explains the balance with replay near the old weights);
- that the model answers general questions: it answers two kinds of questions only;
- that rules always need hundreds of examples (line 509 says "in our case").
