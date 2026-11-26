# GESIS calibration and coverage

| model | brier | ece_10 | coverage | selective_accuracy |
|---|---|---|---|---|
| multinomial_nb | 0.1956 | 0.0394 | 0.0816 | 0.9000 |
| nested_selected | 0.1968 | 0.0431 | 0.0663 | 0.8615 |
| char_lr | 0.1933 | 0.0381 | 0.1796 | 0.9148 |
| dual_lr | 0.1929 | 0.0402 | 0.1755 | 0.9128 |
| word_lr | 0.2004 | 0.0407 | 0.1306 | 0.8750 |

Acceptance uses max(p,1−p) ≥ 0.80. ECE uses ten equal-width probability bins. Blank selective accuracy indicates zero accepted reviews. Phase 2 uses sklearn sigmoid calibration. Phase 3 uses regularized logistic calibration on the inner validation margins, then averages three probabilities. Differences can reflect the calibrator as well as the representation.
