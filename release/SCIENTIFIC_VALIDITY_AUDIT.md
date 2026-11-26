# Scientific validity audit

Recomputed the metrics from the Phase 2 char_lr out-of-fold probabilities for 980 distinct review IDs. The 900 recorded groups each occurred in one of five outer folds. Source prediction digest and full-precision results appear in development_audit.json. The private predictions are excluded.

| Grouped development quantity | Verified value |
|---|---:|
| Overall accuracy | 684/980 = 69.80% |
| Balanced accuracy | 0.6980 |
| Macro F1 | 0.6980 |
| ROC-AUC | 0.7763 |
| Average precision | 0.7652 |
| Brier score | 0.1933 |
| Historical 10-bin ECE | 0.0381 |
| Confidence at least 0.80 | 176/980 = 17.96% |
| Agreement within threshold subset | 161/176 = 91.48% |
| Spelling flips on changed reviews | 9/680 = 1.32% |

Confusion matrix in genuine, fake order is [[343,147],[149,341]]. Previous application copy overstated correct fake predictions by two and attributed 24 spelling flips to this model. The selective counts measure the historical confidence threshold before runtime input guards. They do not estimate the fraction of live reviews that receive a score.

The evaluation table takes its Character LR, Multinomial NB and nested-selection entries from Phase 2. The two hybrid rows come from the Phase 3 comparison CSV. Nested selection macro F1 is 0.6990 and ROC-AUC is 0.7703. Phase 4 ablations, multilingual hybrids and later spelling probes do not evaluate the frozen binary itself. Independent superiority and a normalization benefit remain unestablished.

Each development input is an AI-assisted Kanglish conversion of an English review. The target is inherited GESIS review veracity. Grouped development estimates cannot establish authorship, fraud, natural-Kanglish accuracy or prospective calibration. Missing product and writer links limit what recorded group isolation establishes. No human validation or new model fit was performed.
