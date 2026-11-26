# Spelling stress and meaning-sensitive control

| model | changes | flips | flip_rate | mean_abs_shift | changed_f1 | changed_shifted_f1 | robust_accuracy |
|---|---|---|---|---|---|---|---|
| A | 620 | 17 | 0.0274 | 0.0117 | 0.7239 | 0.7120 | 0.6878 |
| B | 620 | 18 | 0.0290 | 0.0117 | 0.7222 | 0.7119 | 0.6867 |
| C | 620 | 17 | 0.0274 | 0.0132 | 0.7223 | 0.7105 | 0.6837 |
| D | 620 | 15 | 0.0242 | 0.0113 | 0.7254 | 0.7169 | 0.6908 |
| E | 620 | 16 | 0.0258 | 0.0106 | 0.7254 | 0.7119 | 0.6888 |
| F | 620 | 43 | 0.0694 | 0.0007 | 0.6410 | 0.6338 | 0.6143 |
| G | 620 | 17 | 0.0274 | 0.0130 | 0.7206 | 0.7121 | 0.6827 |
| H | 620 | 17 | 0.0274 | 0.0111 | 0.7238 | 0.7152 | 0.6888 |
| nested_selected | 620 | 16 | 0.0258 | 0.0125 | 0.7239 | 0.7202 | 0.6908 |

| model | negation_probe_n | negation_probe_flips | negation_mean_abs_shift |
|---|---|---|---|
| A | 190 | 8 | 0.0087 |
| B | 190 | 7 | 0.0086 |
| C | 190 | 8 | 0.0097 |
| D | 190 | 8 | 0.0087 |
| E | 190 | 6 | 0.0081 |
| F | 190 | 2 | 0.0003 |
| G | 190 | 8 | 0.0097 |
| H | 190 | 9 | 0.0084 |
| nested_selected | 190 | 7 | 0.0096 |

Robust accuracy requires the original and perturbed decisions both to match the source label. Changed-subset accuracy and robust accuracy are in the CSV. The frozen evaluation-only replacements are tumba→tumbaa, swalpa→svalpa and beku→baeku. None is an active normalization substitution. They are unseen by the augmentation procedure because Phase 4 uses no augmentation. They may have occurred naturally in training. These are candidate sound/spelling variants, without independent validation. The separate illa→ide probe can reverse meaning: only decision and probability sensitivity are reported; it carries no accuracy target.
