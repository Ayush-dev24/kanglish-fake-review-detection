# Transliteration ablation on GESIS

| model | accuracy | macro_f1 | roc_auc | delta_low | delta_high |
|---|---|---|---|---|---|
| word_lr | 0.6857 | 0.6857 | 0.7606 | -0.0343 | 0.0101 |
| char_lr | 0.6980 | 0.6980 | 0.7763 | 0.0000 | 0.0000 |
| combined_lr | 0.6918 | 0.6918 | 0.7760 | -0.0212 | 0.0094 |
| normalized_lr | 0.6908 | 0.6908 | 0.7752 | -0.0235 | 0.0093 |
| dual_lr | 0.6918 | 0.6918 | 0.7778 | -0.0223 | 0.0105 |
| hybrid | 0.6939 | 0.6939 | 0.7766 | -0.0179 | 0.0105 |

Highest observed fixed-cell accuracy belongs to Multinomial NB (686/980). Nested selection achieved 685/980. It chose settings and family by mean inner grouped-fold macro F1 with registered-order tie breaking. Outer accuracy did not choose the family. Intervals are paired differences against character LR.
