# Human Action Checklist — Phase 5

All items require human action. None are automated. No item may be bypassed.

## Linguistic validation (blocking for normalization rule promotion)

- [ ] Assign independent native Kannada speaker reviewers (reviewer IDs, not real names)
- [ ] Distribute HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv with REVIEWER_INSTRUCTIONS.md
- [ ] Complete all reviewer judgment fields: equivalent_yes_no_unsure, preserves_negation_quantity_sentiment, preferred_spelling, reviewer_id, reviewer_native_kannada_speaker, comments, meaning_preserved, normalization_appropriate, suggested_correction
- [ ] Review all 24 normalization edits (16 changed + 5 retained + 3 held-out + sensitivity probe)
- [ ] Review all 7 dictionary rule candidates (maadide, aagide, maadbeku, maadidre, aagutte, chenagide, thumba)
- [ ] Review all 16 ambiguous tokens (super, fit, Super, etc.)
- [ ] Review all 12 unclassified tokens (parvagilla, aa, ge, Smartphone, Ella, sigutte, eradu, Description, alli, helidante, photos, kuda, chennagi)
- [ ] Review all 7 protected tokens (3000mAh, 4000mAh, 000, 4GB, 13MP)
- [ ] Review aspiration, consonant length, segmentation, and vowel length candidates (20 total)
- [ ] Estimate false edits among changed tokens and missed necessary edits among retained tokens
- [ ] Record context-dependent judgments before revising KANGLISH_NORMALIZATION_RULES.json
- [ ] Do not auto-populate any human judgment field

## Dataset expansion authorization (blocking for any expansion beyond GESIS-only)

- [ ] Amazon A license verification (custodian certification of exact terms)
- [ ] Amazon A original label-assignment methodology documentation
- [ ] Amazon A construct equivalence assessment vs GESIS veracity
- [ ] Separate custodian assigned for reserved GESIS 100 holdout
- [ ] Reserved GESIS 100 holdout confirmed locked (never opened, never hashed, never used)

## Author correspondence and licensing documentation (blocking for publication/redistribution)

- [ ] Document GESIS_AUTHOR_CORRESPONDENCE.md — findings from Maximilian Maurer (licensing inheritance, non-commercial academic use, no legal guarantee, MIT request for derivatives, AI-translation warning)
- [ ] Record CC BY 4.0 upstream (OSF osf.io/29euc/) vs MIT downstream (HF/GitHub) licensing distinction
- [ ] Record original paper DOI: https://doi.org/10.1371/journal.pone.0277869
- [ ] Do not characterize author correspondence as unconditional legal authorization
- [ ] Preserve attribution requirements: original Soldner et al. dataset (CC BY 4.0) + GESIS distribution (MIT)
- [ ] MIT licensing for published derivatives as requested by author
- [ ] Document author warning: AI-assisted translation may produce unnatural Kanglish and limit real-world applicability claims

## STAR-IL licensing (blocking for any STAR-IL use)

- [ ] STAR-IL license terms obtained and recorded
- [ ] Custodian authorization for activity-specific STAR-IL use
- [ ] Isolation verification: no STAR-IL data in training/evaluation code paths
- [ ] Human validation of STAR-IL-derived normalization candidates
- [ ] Confirmation that STAR-IL is never used as deception labels

## Natural Kanglish evaluation (when natural data is available)

- [ ] Collect independently authored natural Kanglish reviews (not GESIS conversions)
- [ ] Obtain independent ground truth for deception labels (author or source attestation only)
- [ ] Assign native Kannada speaker reviewers independent of model team
- [ ] Run Track 1: natural-language quality validation
- [ ] Run Track 2: deception-label validation (only with independent ground truth)
- [ ] Report inter-reviewer agreement statistics
- [ ] Do not automatically label natural reviews as genuine or AI reviews as fake

## Model candidate selection (informational, no human action required)

- [ ] Character LR confirmed as working reference (macro F1 0.7000)
- [ ] MuRIL–character hybrid (0.7010) and XLM-R–character hybrid (0.7000) preserved as secondary candidates
- [ ] No statistically established normalization benefit confirmed
- [ ] No additional model architecture experiments or transformer fine-tuning initiated

## Artifact preservation

- [ ] Phase 2 run_gesis_v2 artifacts preserved (model.joblib, manifest.json, predictions.csv, etc.)
- [ ] Phase 3 muril/ and xlmr/ artifacts preserved
- [ ] Phase 4 artifacts preserved (predictions.csv, PHASE4_MODEL_RESULTS.csv, embedding_cache.npz, KANGLISH_NORMALIZATION_RULES.json)
- [ ] All Phase 5 deliverables written to project root and copied to temp2/
- [ ] Reserved GESIS 100 holdout: locked and untouched
- [ ] GESIS980_Research_Application_v1.0.0 release preserved byte-for-byte (app/ directory not modified)

## Sign-off

| Item | Responsible | Status | Date |
|------|-------------|--------|------|
| Linguistic validation complete | Native Kannada reviewers | Pending | |
| Amazon A authorization | Custodian | Pending | |
| Reserved holdout custodian assigned | Project lead | Pending | |
| STAR-IL licensing clearance | Custodian | Pending | |
| Natural Kanglish data collection | Project lead | Pending | |
| Author correspondence documentation | Project lead | Pending | |
| Licensing distinction (CC BY 4.0 vs MIT) recorded | Project lead | Pending | |

