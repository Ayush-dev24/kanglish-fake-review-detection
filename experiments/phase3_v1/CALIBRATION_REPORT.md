# Calibration and selective screening

| model | brier | ece_10 | coverage | selective_accuracy |
|---|---|---|---|---|
| multinomial_nb | 0.1956 | 0.0394 | 0.0816 | 0.9000 |
| nested_selected | 0.1968 | 0.0431 | 0.0663 | 0.8615 |
| char_lr | 0.1933 | 0.0381 | 0.1796 | 0.9148 |
| dual_lr | 0.1929 | 0.0402 | 0.1755 | 0.9128 |
| minilm_original | 0.2122 | 0.0261 | 0.0582 | 0.9298 |
| minilm_normalized | 0.2122 | 0.0261 | 0.0582 | 0.9298 |
| minilm_dual | 0.2122 | 0.0261 | 0.0582 | 0.9298 |
| minilm_char_hybrid | 0.1938 | 0.0375 | 0.1357 | 0.9398 |
| minilm_augmented | 0.2121 | 0.0240 | 0.0643 | 0.9206 |
| muril_original | 0.2497 | 0.1400 | 0.0000 | — |
| muril_normalized | 0.2497 | 0.1400 | 0.0000 | — |
| muril_dual | 0.2497 | 0.1400 | 0.0000 | — |
| muril_char_hybrid | 0.1977 | 0.0613 | 0.1102 | 0.9074 |
| muril_augmented | 0.2497 | 0.1308 | 0.0000 | — |
| xlmr_original | 0.2500 | 0.0784 | 0.0000 | — |
| xlmr_normalized | 0.2500 | 0.0784 | 0.0000 | — |
| xlmr_dual | 0.2500 | 0.0784 | 0.0000 | — |
| xlmr_char_hybrid | 0.1979 | 0.0594 | 0.1102 | 0.9074 |
| xlmr_augmented | 0.2500 | 0.0774 | 0.0000 | — |

Acceptance uses max(p,1−p) ≥ 0.80. ECE uses ten equal-width probability bins. Blank selective accuracy indicates zero accepted reviews. Phase 2 uses sklearn sigmoid calibration. Phase 3 uses regularized logistic calibration on the inner validation margins, then averages three probabilities. Differences can reflect the calibrator as well as the representation.
