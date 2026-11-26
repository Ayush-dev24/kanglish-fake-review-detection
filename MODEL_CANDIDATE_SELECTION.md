# Model Candidate Selection — Phase 5

## Preserved experimental candidates

The following trained model candidates are preserved as frozen artifacts from Phases 2–4. No additional model architecture experiments or transformer fine-tuning are initiated in Phase 5.

| Candidate | Description | Macro F1 | ROC-AUC | Source |
|-----------|-------------|----------|---------|--------|
| Character LR | Character TF-IDF + Logistic Regression (original view) | 0.7000 | 0.7734 | Phase 4 / Phase 2 run_gesis_v2 |
| Multinomial NB | Multinomial Naive Bayes on character TF-IDF | 0.7000 | 0.7734 | Phase 2 run_gesis_v2 |
| MuRIL–character hybrid | Original character TF-IDF + original MuRIL embeddings (fusion D) | 0.7010 | 0.7740 | Phase 4 |
| XLM-R–character hybrid | Character TF-IDF + XLM-R embeddings (fusion) | 0.7000 | 0.7734 | Phase 3 |
| Normalization pipeline | Kanglish normalization rules (candidate-1, unvalidated) | n/a | n/a | Phase 4 |

All candidates were trained on the same 980 GESIS development reviews using identical group-aware nested partitions. No reserved GESIS 100 holdout, Amazon A, Restaurant C, Dataset D, or STAR-IL content entered any training partition.

## Why Character LR remains the working reference

1. **Statistically indistinguishable from the best.** MuRIL–character hybrid (D) reached macro F1 0.7010 versus Character LR 0.7000 — a gain of 0.0010 with paired group-bootstrap interval [−0.0010, +0.0077], which includes zero. XLM-R–character hybrid reached exactly 0.7000. No candidate demonstrates a statistically established improvement.

2. **Zero-cost inference.** Character LR requires no encoder checkpoint, no tokenizer, no GPU/CPU embedding extraction, and no 1 GB+ model artifact. It runs entirely in scikit-learn on sparse character TF-IDF vectors.

3. **Deterministic and auditable.** Character TF-IDF vocabulary and IDF are fit only on inner-training partitions. Logistic Regression with C ∈ {0.25, 1} is fully interpretable. No frozen embedding weights or tokenizer versioning ambiguity.

4. **Strongest spelling robustness.** Character LR flip rate 0.0274 on 620 changed reviews, mean absolute score shift 0.0117, negation probe flips 8/190 — comparable to or better than all hybrid candidates.

5. **Normalization does not establish benefit.** Only 16 of 980 reviews (1.63%) were modified by normalization; 18 of 4,214 Kannada tokens changed. The normalization pipeline remains candidate-1 and unvalidated. No statistically established normalization benefit exists.

6. **Nested selection did not exceed it.** The nested selector across configurations A–G reached macro F1 0.7000, equal to Character LR.

## Working reference declaration

Character TF-IDF + Logistic Regression (candidate A) is the working reference for Phase 5 dataset expansion and linguistic validation. All future comparisons use Character LR macro F1 0.7000 as the baseline. MuRIL–character hybrid (0.7010) and XLM-R–character hybrid (0.7000) are preserved as secondary candidates pending independent validation.

## Artifact locations

- Phase 2 run: `experiments/phase2_v1/run_gesis_v2/` (model.joblib, manifest.json, predictions.csv, folds.csv, BASELINE_RESULTS.csv)
- Phase 3 run: `experiments/phase3_v1/muril/`, `experiments/phase3_v1/xlmr/`
- Phase 4 run: `experiments/phase4_v1/` (predictions.csv, PHASE4_MODEL_RESULTS.csv, embedding_cache.npz)
- Phase 4 normalization rules: `experiments/phase4_v1/KANGLISH_NORMALIZATION_RULES.json`
- Phase 4 change log: `experiments/phase4_v1/NORMALIZATION_CHANGE_LOG.csv`
- All copies in `temp2/` and `temp2/phase3_v1/`
