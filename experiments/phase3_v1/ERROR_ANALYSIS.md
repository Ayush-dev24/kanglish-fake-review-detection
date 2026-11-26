# Out-of-fold errors

| model | tn | fp | fn | tp |
|---|---|---|---|---|
| multinomial_nb | 342 | 148 | 146 | 344 |
| nested_selected | 343 | 147 | 148 | 342 |
| char_lr | 343 | 147 | 149 | 341 |
| dual_lr | 338 | 152 | 150 | 340 |
| minilm_original | 322 | 168 | 171 | 319 |
| minilm_normalized | 322 | 168 | 171 | 319 |
| minilm_dual | 322 | 168 | 171 | 319 |
| minilm_char_hybrid | 337 | 153 | 147 | 343 |
| minilm_augmented | 324 | 166 | 173 | 317 |
| muril_original | 289 | 201 | 151 | 339 |
| muril_normalized | 289 | 201 | 151 | 339 |
| muril_dual | 289 | 201 | 151 | 339 |
| muril_char_hybrid | 342 | 148 | 145 | 345 |
| muril_augmented | 287 | 203 | 158 | 332 |
| xlmr_original | 306 | 184 | 229 | 261 |
| xlmr_normalized | 306 | 184 | 229 | 261 |
| xlmr_dual | 306 | 184 | 229 | 261 |
| xlmr_char_hybrid | 342 | 148 | 146 | 344 |
| xlmr_augmented | 303 | 187 | 227 | 263 |

| model | both_wrong | corrected_char_error | new_error |
|---|---|---|---|
| minilm_original | 193 | 103 | 146 |
| minilm_normalized | 193 | 103 | 146 |
| minilm_dual | 193 | 103 | 146 |
| minilm_char_hybrid | 236 | 60 | 64 |
| minilm_augmented | 194 | 102 | 145 |
| muril_original | 170 | 126 | 182 |
| muril_normalized | 170 | 126 | 182 |
| muril_dual | 170 | 126 | 182 |
| muril_char_hybrid | 292 | 4 | 1 |
| muril_augmented | 173 | 123 | 188 |
| xlmr_original | 175 | 121 | 238 |
| xlmr_normalized | 175 | 121 | 238 |
| xlmr_dual | 175 | 121 | 238 |
| xlmr_char_hybrid | 293 | 3 | 1 |
| xlmr_augmented | 176 | 120 | 238 |

Positive means source-designated fake. Each comparison uses exactly the same review IDs as character LR. These errors measure agreement with inherited English labels on converted text. Join the out-of-fold IDs to the approved local development rows for linguistic review.
