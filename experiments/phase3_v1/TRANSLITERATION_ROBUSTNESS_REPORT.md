# Controlled spelling perturbations

| model | changed | flips | flip_rate | changed_f1 | shifted_changed_f1 | mean_abs_score_shift |
|---|---|---|---|---|---|---|
| word_lr | 680 | 24 | 0.0353 | 0.7029 | 0.6970 | 0.0208 |
| char_lr | 680 | 9 | 0.0132 | 0.7147 | 0.7162 | 0.0080 |
| combined_lr | 680 | 14 | 0.0206 | 0.7073 | 0.7132 | 0.0111 |
| normalized_lr | 680 | 0 | 0.0000 | 0.7088 | 0.7088 | 0.0021 |
| dual_lr | 680 | 5 | 0.0074 | 0.7073 | 0.7147 | 0.0067 |
| hybrid | 680 | 15 | 0.0221 | 0.7088 | 0.7161 | 0.0098 |
| minilm_original | 680 | 21 | 0.0309 | 0.6691 | 0.6676 | 0.0149 |
| minilm_normalized | 680 | 0 | 0.0000 | 0.6691 | 0.6691 | 0.0000 |
| minilm_dual | 680 | 8 | 0.0118 | 0.6691 | 0.6721 | 0.0074 |
| minilm_char_hybrid | 680 | 26 | 0.0382 | 0.7059 | 0.7146 | 0.0141 |
| minilm_augmented | 680 | 20 | 0.0294 | 0.6706 | 0.6704 | 0.0132 |
| muril_original | 680 | 58 | 0.0853 | 0.6476 | 0.6304 | 0.0003 |
| muril_normalized | 680 | 8 | 0.0118 | 0.6476 | 0.6509 | 0.0000 |
| muril_dual | 680 | 27 | 0.0397 | 0.6476 | 0.6476 | 0.0001 |
| muril_char_hybrid | 680 | 7 | 0.0103 | 0.7191 | 0.7176 | 0.0062 |
| muril_augmented | 680 | 54 | 0.0794 | 0.6390 | 0.6372 | 0.0003 |
| xlmr_original | 680 | 32 | 0.0471 | 0.5696 | 0.5726 | 0.0000 |
| xlmr_normalized | 680 | 8 | 0.0118 | 0.5696 | 0.5661 | 0.0000 |
| xlmr_dual | 680 | 21 | 0.0309 | 0.5696 | 0.5674 | 0.0000 |
| xlmr_char_hybrid | 680 | 9 | 0.0132 | 0.7176 | 0.7191 | 0.0065 |
| xlmr_augmented | 680 | 33 | 0.0485 | 0.5686 | 0.5757 | 0.0000 |

Rates use 680 changed reviews. The 300 untouched reviews are excluded from the denominator. Zero decision flips establishes stability on the prescribed swaps only. Mean absolute score shift measures probabilistic consistency.
