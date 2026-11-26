# Spelling robustness on GESIS

| model | changed | flips | flip_rate | changed_f1 | shifted_changed_f1 |
|---|---|---|---|---|---|
| word_lr | 680 | 24 | 0.0353 | 0.7029 | 0.6970 |
| char_lr | 680 | 9 | 0.0132 | 0.7147 | 0.7162 |
| combined_lr | 680 | 14 | 0.0206 | 0.7073 | 0.7132 |
| normalized_lr | 680 | 0 | 0.0000 | 0.7088 | 0.7088 |
| dual_lr | 680 | 5 | 0.0074 | 0.7073 | 0.7147 |
| hybrid | 680 | 15 | 0.0221 | 0.7088 | 0.7161 |

Denominator is 680 changed reviews. Results concern these specific spelling pairs.
