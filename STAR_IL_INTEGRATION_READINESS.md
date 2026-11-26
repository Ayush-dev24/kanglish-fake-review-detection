# STAR-IL Integration Readiness — Phase 5

## Status

STAR-IL is kept independent of classifier training. No STAR-IL content has been accessed, processed, or used as a fake/genuine labelled dataset. This document prepares an isolated integration pipeline for potential future use after licensing clearance.

## Isolated pipeline design

The STAR-IL integration pipeline is strictly separated from all training, evaluation, and deception-labeling code. It operates only on linguistic resources and produces no deception labels.

### Permitted applications (after licensing clearance only)

| Application | Description | Input | Output |
|-------------|-------------|-------|--------|
| Kannada vocabulary analysis | Identify Kannada tokens in Kanglish text | Kanglish sentences | Token list with language tag |
| Romanization | Convert Kannada script to Roman script / vice versa | Kannada or Roman text | Romanized text |
| Linguistic normalization support | Suggest normalization variants for unclassified tokens | Unclassified tokens | Candidate normalizations |
| Kannada-English token identification | Separate Kannada tokens from English tokens in mixed text | Kanglish sentences | Bilingual token segmentation |
| Spelling-equivalence candidate extraction | Extract candidate spelling pairs for normalization dictionary | Kanglish corpus | (original, candidate) pairs |
| Independent translation quality assessment | Assess whether Kanglish translations preserve original meaning | Source English + Kanglish translation | Quality judgment |

### Strictly prohibited

- Using STAR-IL as a fake/genuine labelled dataset
- Using STAR-IL labels to train or fine-tune any classifier
- Accessing STAR-IL content without licensing clearance
- Mixing STAR-IL data with GESIS, Amazon A, Restaurant C, or any training partition
- Using STAR-IL output as deception labels

## Pipeline architecture (not implemented)

```
[STAR-IL source] → [Isolated linguistic module] → [Normalization candidates] → [Human validation]
                                                      ↓
                                              [KANGLISH_NORMALIZATION_RULES.json update]
```

The pipeline consumes STAR-IL as a read-only linguistic reference. Its output (candidate normalizations, token identifications) enters `HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv` for independent human review before any rule is promoted to the normalization dictionary.

## Gate conditions (all must be satisfied before any STAR-IL use)

1. **Licensing clearance**: Explicit STAR-IL license terms obtained and recorded
2. **Custodian authorization**: Designated custodian approves activity-specific use
3. **Isolation verification**: Confirmed no STAR-IL data enters training/evaluation code paths
4. **Human validation**: All STAR-IL-derived normalization candidates pass independent Kannada-speaker review
5. **No label contamination**: Confirmed STAR-IL is never used as a deception label source

## Current state

- STAR-IL content: not accessed, not processed
- Integration code: not written
- License status: unknown (independent of GESIS MIT)
- Human validation: 0/980 rows completed (normalization validation pending independently)

## Deliverable (when authorized)

- `experiments/phase5_star_il/` — isolated pipeline module (read-only linguistic analysis)
- STAR-IL-derived candidate normalizations in `HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv`
- Licensing and custodian clearance record
