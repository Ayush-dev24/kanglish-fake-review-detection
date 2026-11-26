# Dataset Expansion Plan — Phase 5

This plan prepares dataset expansion infrastructure for future execution. Nothing is executed without explicit authorization. Do not assume additional data improves performance.

## Existing authorized development data

| Source | Rows | License status | Authorized use |
|--------|------|----------------|----------------|
| GESIS development (human-authored English→Kanglish conversions) | 980 | MIT (GESIS, commit bd37e90) | Local academic training — AUTHORIZED |
| Reserved GESIS 100 holdout | 100 | Locked | Never opened, never hashed, never used |
| Amazon A | 2,000 | Unverified | BLOCKED — license unverified |
| Restaurant C | 108 | Unverified | EXPLORATORY ONLY — no training role |
| Dataset D | — | Excluded | Task instruction: exclude from all intake, similarity pass, fit, evaluation |
| STAR-IL | — | Independent | Keep independent of classifier training |

## Planned training configurations (not executed)

### 1. GESIS-only training
- **Data**: 980 GESIS development reviews (already trained in Phase 2)
- **Purpose**: Baseline reference; already completed (Character LR macro F1 0.7000)
- **Infrastructure**: Reuse `experiments/phase2_v1/train.py gesis`
- **Authorization**: Already authorized under MIT license

### 2. Amazon A-only training
- **Data**: Amazon A reviews (2,000 rows, provenance crosswalked)
- **Purpose**: Test whether Amazon A labels are construct-equivalent to GESIS veracity
- **Blocker**: No explicit dataset license identified; original label-assignment methodology unconfirmed; rights_status=unverified for all 2,000 rows
- **Required before execution**: License verification, label-assignment methodology documentation, construct equivalence assessment vs GESIS veracity

### 3. Combined GESIS + Amazon A training
- **Data**: 980 GESIS + Amazon A subset (if authorized)
- **Purpose**: Test whether combining sources improves generalization
- **Blocker**: Amazon A license unverified; construct equivalence unconfirmed
- **Required before execution**: Amazon A authorization + GESIS-Amazon label construct mapping

### 4. Source-balanced training
- **Data**: Equal-sized subsets from GESIS and Amazon A (if Amazon A authorized)
- **Purpose**: Prevent source dominance; test source-invariant features
- **Blocker**: Amazon A authorization required
- **Design**: Downsample the larger source to match the smaller; stratified group-aware folds by source

### 5. Cross-source generalization
- **Design**: Train on GESIS only, evaluate on Amazon A (and vice versa, if authorized)
- **Purpose**: Measure whether deception signals transfer across sources or are source-specific
- **Blocker**: Amazon A authorization required
- **Metric**: Macro F1 on held-out source vs within-source macro F1

### 6. Learning-curve analysis at multiple dataset sizes
- **Design**: Train on subsets of GESIS development data at sizes: 200, 400, 600, 800, 980
- **Purpose**: Determine whether performance plateaus or continues to improve with more data
- **Procedure**:
  1. Stratified random sampling by label within each size
  2. Same nested group-aware protocol as Phase 2
  3. Character LR and MuRIL–character hybrid candidates
  4. Report macro F1 with group-bootstrap CI at each size
- **Authorization**: GESIS-only — already authorized
- **Expected**: Diminishing returns; possible plateau before 980

## Reuse of existing infrastructure

- `experiments/phase2_v1/train.py` — training entry point (modes: fixture, gesis)
- `experiments/phase2_v1/TRAINING_CONFIGURATION.yaml` — seed, folds, cells, hyperparameters
- `experiments/phase2_v1/run_gesis_v2/` — reference outputs and manifest
- `experiments/phase1_controlled_v1/TRAINING_GATE_STATUS.json` — gate status (AUTHORIZED_FOR_LOCAL_TRAINING)
- `fake_review_detection/research_package/kanglish_fake_genuine_980.csv` — GESIS metadata
- `restore/kanglish_combined_3088.csv` — combined dataset export (SHA-256 verified)

## Human dependencies before any expansion

1. Amazon A license verification (custodian certification)
2. Amazon A label-assignment methodology documentation
3. Construct equivalence assessment: Amazon A labels vs GESIS veracity
4. Independent Kannada-speaker validation of normalization rules (0/980 completed)
5. Separate custodian for reserved GESIS 100 holdout

## Output artifacts (when executed)

- `experiments/phase5_dataset_expansion/run_<config>_v1/` per configuration
- `BASELINE_RESULTS.csv`, `fold_metrics.csv`, `predictions.csv`, `partitions.csv`, `manifest.json`
- Learning-curve summary: macro F1 vs dataset size with 95% CI
- Cross-source generalization matrix
