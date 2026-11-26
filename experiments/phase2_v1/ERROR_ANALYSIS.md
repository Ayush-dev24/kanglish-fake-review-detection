# GESIS development errors

| model | tn | fp | fn | tp |
|---|---|---|---|---|
| multinomial_nb | 342 | 148 | 146 | 344 |
| nested_selected | 343 | 147 | 148 | 342 |
| char_lr | 343 | 147 | 149 | 341 |
| dual_lr | 338 | 152 | 150 | 340 |
| word_lr | 331 | 159 | 149 | 341 |

Character LR flagged 147 source-genuine reviews and missed 149 source-fake reviews. Each ID has one held-out prediction per model. The 980 translations await independent linguistic validation.
