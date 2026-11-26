# Matched-fold feature ablation

A original character LR; B normalized character LR; C original + normalized character TF-IDF; D original character + original MuRIL; E normalized character + normalized MuRIL; F original + normalized MuRIL; G both character views + normalized MuRIL; H fixed agreement-sensitive pooling of A and E.

| model | accuracy | balanced_accuracy | macro_f1 | roc_auc | pr_auc_ap |
|---|---|---|---|---|---|
| A | 0.7000 | 0.7000 | 0.7000 | 0.7734 | 0.7622 |
| B | 0.6990 | 0.6990 | 0.6990 | 0.7739 | 0.7627 |
| C | 0.6959 | 0.6959 | 0.6959 | 0.7765 | 0.7663 |
| D | 0.7010 | 0.7010 | 0.7010 | 0.7740 | 0.7625 |
| E | 0.7010 | 0.7010 | 0.7010 | 0.7711 | 0.7571 |
| F | 0.6388 | 0.6388 | 0.6378 | 0.6808 | 0.6547 |
| G | 0.6939 | 0.6939 | 0.6939 | 0.7767 | 0.7664 |
| H | 0.7000 | 0.7000 | 0.7000 | 0.7727 | 0.7601 |
| nested_selected | 0.7000 | 0.7000 | 0.7000 | 0.7751 | 0.7643 |

A–G tune C on inner macro F1. H uses each branch's independently tuned posterior. The nested procedure selects among A–G inside each outer training fold. Different branch counts change the effective regularization. Observed changes cannot establish linguistic equivalence.
