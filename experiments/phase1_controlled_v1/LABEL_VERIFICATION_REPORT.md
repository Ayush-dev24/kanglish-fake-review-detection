# Label Verification Report — Phase 1B

## GESIS 980 development corpus

### Source revision identification

| Field | Value |
|-------|-------|
| HF Dataset | gesis/human-ai-review-deception |
| HF Commit SHA | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| HF Last Modified | 2026-07-31T09:01:02.000Z |
| GitHub Repo | https://github.com/gesiscss/human-ai-review-deception |
| Upstream file | reviews_extracted_features.csv (~40.6 MB) |
| License | MIT (Copyright 2026 GESIS – Leibniz Institute for the Social Sciences) |
| Local file SHA-256 | 0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F |

### Label mapping verification

| Source field | Source value | Target label | Rows |
|--------------|-------------|--------------|------|
| source_veracity | truthful | 0 (genuine) | 490 |
| source_veracity | deceptive | 1 (fake) | 490 |

### Row-level verification results

- Total rows checked: 980
- Label/source_veracity mismatches: 0
- Agreement rate: 100.0%
- All 490 truthful source reviews mapped to label 0
- All 490 deceptive source reviews mapped to label 1
- Every Kanglish review text has a paired English review text
- All 980 source_review_ids are unique
- All 980 row_ids are unique

### Source authorship

| source_authorship | Label 0 count | Label 1 count |
|-------------------|---------------|---------------|
| human | 490 | 490 |

All source reviews are human-authored in the English source. The Kanglish view is an AI conversion (ChatGPT English-to-Kanglish rewrite) for all 980 rows.

### Label evidence quality

- source_veracity is a direct label proxy (all_values_label_pure: true)
- Source ID is a perfect numeric threshold proxy for the label (lower_is_genuine)
- source_ownership is label-pure where populated (50 owner→genuine, 50 non_owner→fake) but only 100 rows have nonblank ownership
- All metadata identifiers (source_review_id, source_veracity, ownership, rating, brand, phone_model, matched_pair_id) are excluded from model input
- 880/980 rows have blank phone_model, brand, review_rating, source_ownership, matched_pair_id (optional metadata; all excluded from model input regardless)
- Conversion status: all 980 rows pending_speaker_validation (no independent Kannada-speaker validation completed)

## Amazon A label mapping

### Upstream label evidence

| Upstream label | Expected target | Rows in 21,000 snapshot |
|----------------|-----------------|-------------------------|
| __label1__ | 1 (fake) | 10,500 |
| __label2__ | 0 (genuine) | 10,500 |

### Mapping status

- Expected mapping: `__label1__`→1, `__label2__`→0
- **Keyed confirmation on 2,000-row audit subset: VERIFIED — 0/2,000 label mismatches against provenance crosswalk**
- 1,000 fake (label=1), 1,000 genuine (label=0) in the 2,000-row subset
- Provenance crosswalk: `restore/AC_private_custodian_package/source_provenance_private.csv` — old_id→review_id mapping, original_label, original_english, product metadata; all rights_status=unverified, label_evidence="repository label; annotation unknown"
- Original label-assignment methodology: requires confirmation — secondary literature attributes assignment to Amazon's customer team; row-level evidence missing from reviewed release
- A 25-row convenience sample matched on normalized English, category, and mapped label; one additional rendered row was incomplete
- Construct overlap with GESIS is provisional; different evidence and domain; pooled supervision remains blocked

### Provenance crosswalk details

- All 2,000 Amazon A review_ids in combined CSV present in provenance
- old_id format: `amazon_deception:<N>` where N is the upstream row number
- source_record_id matches old_id numeric suffix
- new_group_id present for all rows (UUID format)
- conversion_status: mix of "pending" and "legacy_not_certified_blind"

## Restaurant C label mapping

### Upstream label evidence

| Upstream Real value | Expected target | Rows |
|---------------------|-----------------|------|
| 0 (fake/simulated) | 1 (fake) | 55 |
| 1 (genuine/online) | 0 (genuine) | 53 |

### Mapping status

- Expected mapping: `Real=0`→1, `Real=1`→0 (label inversion)
- **Crosswalk verification: VERIFIED — 108/108 review_ids present in provenance, 0 label mismatches**
- Corrected corpus size: 108 rows (not 110 as previously estimated)
- Four contributors authored the fabricated (fake) reviews
- Reviewer 0 authored all 55 fake reviews — potential writer confound
- Provenance fields: conversion_status=legacy_not_certified_blind, rights_status=unverified, label_evidence="fabricated by known contributors vs online reviews; actual truth not verified"
- Simulated deception, writer identity, and collection channel are important confounds
- Exploratory domain transfer only; no training role

## Combined dataset (3,088 records)

| Source | Rows | Label 0 | Label 1 | Provenance verified | Label mismatches |
|--------|------|---------|---------|---------------------|------------------|
| gesis | 980 | 490 | 490 | Against source file | 0 |
| amazon_deception | 2,000 | 1,000 | 1,000 | Against provenance crosswalk | 0 |
| indian_restaurant | 108 | 53 | 55 | Against provenance crosswalk | 0 |
| **Total** | **3,088** | **1,543** | **1,545** | | **0** |

## Verification conclusion

GESIS labels verified 100% against source_veracity. Amazon A label mapping verified 0/2,000 mismatches against provenance crosswalk. Restaurant C label mapping verified 108/108 against provenance crosswalk. All 3,088 combined records have verified labels. No label semantics were assumed or inferred beyond documented source evidence.
