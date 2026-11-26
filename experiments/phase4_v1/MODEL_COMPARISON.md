# GESIS model comparison

A original character LR; B normalized character LR; C original + normalized character TF-IDF; D original character + original MuRIL; E normalized character + normalized MuRIL; F original + normalized MuRIL; G both character views + normalized MuRIL; H fixed agreement-sensitive pooling of A and E.

| model | macro_f1 | roc_auc | brier | flip_rate | coverage |
|---|---|---|---|---|---|
| A | 0.7000 | 0.7734 | 0.1979 | 0.0274 | 0.1102 |
| B | 0.6990 | 0.7739 | 0.1978 | 0.0290 | 0.1102 |
| C | 0.6959 | 0.7765 | 0.1953 | 0.0274 | 0.1255 |
| D | 0.7010 | 0.7740 | 0.1977 | 0.0242 | 0.1102 |
| E | 0.7010 | 0.7711 | 0.2002 | 0.0258 | 0.0939 |
| F | 0.6378 | 0.6808 | 0.2488 | 0.0694 | 0.0000 |
| G | 0.6939 | 0.7767 | 0.1951 | 0.0274 | 0.1255 |
| H | 0.7000 | 0.7727 | 0.1989 | 0.0274 | 0.0980 |
| nested_selected | 0.7000 | 0.7751 | 0.1961 | 0.0258 | 0.1214 |

Verified historical references:

| model | macro_f1 | roc_auc |
|---|---|---|
| char_lr | 0.6979579256889866 | 0.7762723865056227 |
| multinomial_nb | 0.6999987505154124 | 0.7734443981674302 |
| muril_char_hybrid | 0.7010176063707385 | 0.7740108288213244 |
| muril_original | 0.639878901764276 | 0.6784964598084131 |
| xlmr_char_hybrid | 0.6999987505154124 | 0.7733652644731361 |
| xlmr_original | 0.5776809703925916 | 0.59820074968763 |

Highest observed Phase 4 fixed configuration: D (macro F1 0.7010). The exploratory fixed-cell maximum is selection-biased. Original and normalized views differ on only 16 reviews. Retain original character LR as the low-cost reference pending independently validated broader variation and independent evaluation.
