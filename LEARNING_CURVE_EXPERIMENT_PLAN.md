# Learning Curve Experiment Plan — Phase 5

## Objective

Measure how macro F1, accuracy, ROC-AUC, and PR-AUC change as the GESIS development training size increases. Determine whether performance plateaus or continues to improve with more data. Do not assume additional data improves performance.

## Design

| Variable | Value |
|----------|-------|
| Dataset | GESIS development reviews (980 rows, human-authored Kanglish conversions) |
| Authorized use | Local academic training — MIT license |
| Candidate models | Character LR (reference), MuRIL–character hybrid |
| Evaluation protocol | Same nested group-aware 5-outer × 3-inner folds as Phase 2 |
| Partitioning | Stratified by label within each size; group-aware by product/writer link |
| Metric | Macro F1 (primary), accuracy, ROC-AUC, PR-AUC (secondary) |
| Uncertainty | Paired group-bootstrap 95% CI (2,000 replicates, seed 42) |

## Dataset sizes

| Size | Rows | Source |
|------|------|--------|
| 200 | 100 genuine + 100 fake | Stratified subset of 980 |
| 400 | 200 genuine + 200 fake | Stratified subset of 980 |
| 600 | 300 genuine + 300 fake | Stratified subset of 980 |
| 800 | 400 genuine + 400 fake | Stratified subset of 980 |
| 980 | 490 genuine + 490 fake | Full development set (already measured) |

## Procedure

1. For each size, draw a stratified random subset (fixed seed 42 for reproducibility).
2. Run the exact Phase 2 training pipeline on the subset.
3. Record macro F1, accuracy, ROC-AUC, PR-AUC, Brier, ECE-10, coverage, selective accuracy.
4. Compute group-bootstrap 95% CI for macro F1 at each size.
5. Compare adjacent sizes: is the difference within the CI?
6. Identify the plateau point where additional data no longer yields a CI-excluding improvement.

## Expected outcomes (hypotheses only, not claims)

- Performance may improve from 200 → 600 as the model sees sufficient variation.
- Performance may plateau from 600 → 980 if 980 is near the information limit.
- Character LR may plateau earlier than MuRIL–character hybrid (fewer parameters).
- The plateau point informs whether dataset expansion is worthwhile.

## Authorization

- GESIS-only: already authorized under MIT license (TRAINING_GATE_STATUS.json)
- No Amazon A, Restaurant C, Dataset D, STAR-IL, or reserved GESIS 100 data
- Reserved GESIS 100 holdout: locked, never used

## Reused infrastructure

- `experiments/phase2_v1/train.py` — training entry point
- `experiments/phase2_v1/TRAINING_CONFIGURATION.yaml` — configuration
- `restore/kanglish_combined_3088.csv` — GESIS subset extraction (filter `source_dataset == "gesis"`)
- `fake_review_detection/research_package/kanglish_fake_genuine_980.csv` — metadata for group IDs

## Deliverables (when executed)

- `experiments/phase5_learning_curve/run_size_N_v1/` per size
- Learning-curve summary table: size → macro F1 (95% CI)
- Plateau recommendation: continue expansion or stop
