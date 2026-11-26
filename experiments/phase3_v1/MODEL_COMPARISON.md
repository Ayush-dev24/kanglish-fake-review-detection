# GESIS development comparison

Highest observed fixed-cell accuracy belongs to Multinomial NB (686/980). Nested selection achieved 685/980. It chose settings and family by mean inner grouped-fold macro F1 with registered-order tie breaking. Outer accuracy did not choose the family.

| model | accuracy | macro_f1 | roc_auc | pr_auc_ap | f1_ci_low | f1_ci_high |
|---|---|---|---|---|---|---|
| multinomial_nb | 0.7000 | 0.7000 | 0.7734 | 0.7671 | 0.6701 | 0.7293 |
| nested_selected | 0.6990 | 0.6990 | 0.7703 | 0.7565 | 0.6689 | 0.7282 |
| char_lr | 0.6980 | 0.6980 | 0.7763 | 0.7652 | 0.6671 | 0.7281 |
| dual_lr | 0.6918 | 0.6918 | 0.7778 | 0.7700 | 0.6605 | 0.7213 |
| minilm_original | 0.6541 | 0.6541 | 0.7252 | 0.7139 | 0.6236 | 0.6830 |
| minilm_normalized | 0.6541 | 0.6541 | 0.7252 | 0.7139 | 0.6236 | 0.6830 |
| minilm_dual | 0.6541 | 0.6541 | 0.7252 | 0.7139 | 0.6236 | 0.6830 |
| minilm_char_hybrid | 0.6939 | 0.6939 | 0.7758 | 0.7663 | 0.6620 | 0.7240 |
| minilm_augmented | 0.6541 | 0.6541 | 0.7252 | 0.7155 | 0.6231 | 0.6836 |
| muril_original | 0.6408 | 0.6399 | 0.6785 | 0.6516 | 0.6086 | 0.6691 |
| muril_normalized | 0.6408 | 0.6399 | 0.6785 | 0.6516 | 0.6086 | 0.6691 |
| muril_dual | 0.6408 | 0.6399 | 0.6785 | 0.6516 | 0.6086 | 0.6691 |
| muril_char_hybrid | 0.7010 | 0.7010 | 0.7740 | 0.7625 | 0.6701 | 0.7315 |
| muril_augmented | 0.6316 | 0.6309 | 0.6774 | 0.6463 | 0.5997 | 0.6610 |
| xlmr_original | 0.5786 | 0.5777 | 0.5982 | 0.5621 | 0.5464 | 0.6074 |
| xlmr_normalized | 0.5786 | 0.5777 | 0.5982 | 0.5621 | 0.5464 | 0.6074 |
| xlmr_dual | 0.5786 | 0.5777 | 0.5982 | 0.5621 | 0.5464 | 0.6074 |
| xlmr_char_hybrid | 0.7000 | 0.7000 | 0.7734 | 0.7620 | 0.6692 | 0.7301 |
| xlmr_augmented | 0.5776 | 0.5768 | 0.5992 | 0.5627 | 0.5448 | 0.6064 |

PR-AUC uses average precision. Each contextual configuration is a fixed family with nested C selection. There is no post-hoc contextual winner estimate.
