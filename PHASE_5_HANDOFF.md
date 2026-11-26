# Phase 5 Handoff — Linguistic Validation and Dataset Expansion Readiness

## Summary

Phase 5 prepares infrastructure for linguistic validation and dataset expansion. No model training, fine-tuning, or architecture experiments are executed. No human judgments are auto-populated. The reserved GESIS 100 holdout remains locked.

## Phase 4 results carried forward

| Candidate | Macro F1 | ROC-AUC | Notes |
|-----------|----------|---------|-------|
| Character LR (A) | 0.7000 | 0.7734 | Working reference |
| MuRIL–character hybrid (D) | 0.7010 | 0.7740 | +0.0010, CI includes zero |
| XLM-R–character hybrid | 0.7000 | 0.7734 | Equal to Character LR |
| Normalization pipeline | n/a | n/a | 16/980 reviews changed, candidate-1 unvalidated |

- Normalization changed 16 of 980 reviews (1.63%), 18 of 4,214 Kannada tokens (0.43%)
- 71.22% of tokens (21,258/29,849) remain unclassified
- No statistically established normalization benefit
- Independent linguistic validation: 0/980 rows validated

## Phase 5 deliverables (all in project root, copies in temp2/)

| File | Purpose |
|------|---------|
| MODEL_CANDIDATE_SELECTION.md | Documents Character LR as working reference; preserves all 5 candidates |
| HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv | 112-item validation package: 24 normalization edits, 7 dictionary rules, 16 ambiguous, 12 unclassified, 7 protected, 20 candidate variants, 3 held-out perturbations, 1 sensitivity probe |
| REVIEWER_INSTRUCTIONS.md | Instructions for native Kannada speakers (no technical knowledge required) |
| DATASET_EXPANSION_PLAN.md | 6 training configurations (GESIS-only, Amazon A-only, combined, source-balanced, cross-source, learning curve) — not executed |
| LEARNING_CURVE_EXPERIMENT_PLAN.md | Dataset sizes 200–980, nested group-aware protocol, group-bootstrap CI |
| STAR_IL_INTEGRATION_READINESS.md | Isolated linguistic pipeline; STAR-IL never used as deception labels |
| NATURAL_KANGLISH_EVALUATION_PROTOCOL.md | Two tracks: natural-language quality + deception-label validation (separate) |
| HUMAN_ACTION_CHECKLIST.md | All blocking human actions with sign-off table |
| PHASE_5_HANDOFF.md | This document |

## Human dependencies (all blocking, none automated)

1. **Linguistic validation**: Native Kannada speakers complete HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv (all reviewer fields blank — must not be auto-populated)
2. **Amazon A authorization**: License verification, label-assignment methodology, construct equivalence assessment
3. **Reserved holdout custodian**: Separate custodian for GESIS 100 (never opened, never hashed)
4. **STAR-IL licensing**: License terms + custodian authorization before any STAR-IL use
5. **Natural Kanglish data**: Independently authored reviews with independent ground truth (not model predictions)

## Preserved artifacts (not modified by Phase 5)

- `experiments/phase2_v1/run_gesis_v2/` — GESIS training reference
- `experiments/phase3_v1/muril/`, `experiments/phase3_v1/xlmr/` — frozen embedding experiments
- `experiments/phase4_v1/` — Phase 4 model results, normalization rules, change log
- `checkpoints/muril-base-cased/`, `checkpoints/xlm-roberta-base/` — local checkpoints
- `temp2/` and `temp2/phase3_v1/` — copied artifacts

## Prohibited in Phase 5

- No additional model architecture experiments
- No transformer fine-tuning
- No auto-population of human judgment fields
- No use of STAR-IL as fake/genuine labels
- No access to reserved GESIS 100 holdout
- No assumption that additional data improves performance
- No labeling of natural Kanglish as genuine or AI-written as fake

## Next steps (require human action)

1. Complete linguistic validation → revise KANGLISH_NORMALIZATION_RULES.json based on reviewer judgments
2. Obtain Amazon A authorization → execute DATASET_EXPANSION_PLAN.md configurations
3. Obtain STAR-IL licensing → build isolated linguistic pipeline
4. Collect natural Kanglish data → execute NATURAL_KANGLISH_EVALUATION_PROTOCOL.md
