# Paired differences versus character LR

| model | delta_vs_char | delta_low | delta_high |
|---|---|---|---|
| multinomial_nb | 0.0020 | -0.0183 | 0.0242 |
| nested_selected | 0.0010 | -0.0197 | 0.0227 |
| char_lr | 0.0000 | 0.0000 | 0.0000 |
| dual_lr | -0.0061 | -0.0223 | 0.0105 |
| minilm_original | -0.0439 | -0.0762 | -0.0145 |
| minilm_normalized | -0.0439 | -0.0762 | -0.0145 |
| minilm_dual | -0.0439 | -0.0762 | -0.0145 |
| minilm_char_hybrid | -0.0041 | -0.0272 | 0.0189 |
| minilm_augmented | -0.0439 | -0.0757 | -0.0136 |
| muril_original | -0.0581 | -0.0938 | -0.0226 |
| muril_normalized | -0.0581 | -0.0938 | -0.0226 |
| muril_dual | -0.0581 | -0.0938 | -0.0226 |
| muril_char_hybrid | 0.0031 | -0.0010 | 0.0077 |
| muril_augmented | -0.0671 | -0.1031 | -0.0312 |
| xlmr_original | -0.1203 | -0.1582 | -0.0794 |
| xlmr_normalized | -0.1203 | -0.1582 | -0.0794 |
| xlmr_dual | -0.1203 | -0.1582 | -0.0794 |
| xlmr_char_hybrid | 0.0020 | -0.0019 | 0.0063 |
| xlmr_augmented | -0.1211 | -0.1587 | -0.0810 |

Each of 2,000 paired replicates resamples the same 900 recorded groups with replacement. Intervals are percentile 95% intervals conditional on the existing out-of-fold predictions. No multiplicity correction. Missing writer and product links limit group independence.
