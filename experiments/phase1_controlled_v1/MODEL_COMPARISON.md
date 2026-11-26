# Model comparison

The new executable benchmark ran word TF-IDF + LR, character TF-IDF + LR, combined TF-IDF + LR, combined TF-IDF + linear SVM, Multinomial NB, normalized and dual LR, plus length-only and sentiment-only diagnostics. It recorded nested family selection and source transfer across three synthetic fixture sources. The results CSV labels the smoke run and the historical evidence explicitly. Synthetic accuracy is implementation evidence only.

| Real historical evidence | Rows | Macro F1 | ROC-AUC | Interpretation |
|---|---:|---:|---:|---|
| Frozen legacy char LR | 100 | 0.579832 | 0.589200 | Pilot overlaps with GESIS 980. Independent validation is pending. |
| Frozen legacy length diagnostic | 100 | 0.5600 | | Descriptive comparison from root REPORT.md. |
| Frozen 980-row nested selection | 980 | 0.687734 | 0.770287 | GESIS development estimate on translated reviews. |
| Historical 980-row char-LR reconstruction | 980 | 0.694882 | 0.776068 | Stored best-effort aggregate replication; original folds and settings unavailable. |

The frozen artifacts were checked by SHA-256 and the 100-row pilot and 980-row nested estimate were recalculated from saved OOF predictions. No real NB, new sentiment-only, source-transfer or augment-vs-GESIS results exist for this phase. Fit timing and process memory in the CSV describe the fixture runs only. New production or generalization claims remain outside the evidence.
