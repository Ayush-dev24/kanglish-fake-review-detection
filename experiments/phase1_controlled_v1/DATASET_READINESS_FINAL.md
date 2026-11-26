# Dataset Readiness Final — Phase 1B

## Summary of findings

| Item | Finding |
|------|---------|
| GESIS development file located | `fake_review_detection/research_package/kanglish_fake_genuine_980.csv` — 980 rows, 490/490 balanced |
| Label vs source_veracity agreement | 100% — zero mismatches across all 980 rows |
| Blank metadata fields | phone_model (880), brand (880), review_rating (880), source_ownership (880), matched_pair_id (880); all other metadata fields populated for all 980 rows |
| Unique source_review_ids | 980 of 980 |
| kanglish_combined_3088.csv | FOUND at `restore/kanglish_combined_3088.csv` — SHA-256 `63f7804c18e1032cd6257d184983a7154391b863aa717135c606558c99afc45d` VERIFIED against `audit_inputs.py` MERGED_HASH — 3,088 rows (gesis:980, amazon_deception:2000, indian_restaurant:108) |
| Amazon A upstream located | `restore/amazon_A_2000.csv` — 2,000-row audit subset of 21,000 upstream; provenance crosswalk at `restore/AC_private_custodian_package/source_provenance_private.csv` |
| Amazon A conversion output located | `restore/kanglish_A_complete/amazon_new_1780.csv` — 1,780 Kanglish-only rows |
| Restaurant C upstream located | `restore/AC_private_custodian_package/source_provenance_private.csv` — 108 rows (53 genuine, 55 fake) |
| Dataset D | Excluded per task instructions |
| STAR-IL | Excluded per task instructions |
| Reserved GESIS 100 holdout | NOT accessed — source-body file not opened or hashed |

## Verification of every development record

### GESIS 980 (kanglish_fake_genuine_980.csv)

All 980 GESIS development records verified row-by-row against `source_veracity`:
- Label mapping: truthful→0, deceptive→1
- Zero mismatches between `label` and `source_veracity`
- Every English review text paired with its Kanglish conversion
- All 980 source_review_ids are unique
- All 980 row_ids are unique
- 880 rows have blank phone_model, brand, review_rating, source_ownership, matched_pair_id (metadata fields optional for model input; all excluded from model input regardless)
- Conversion method: ChatGPT English-to-Kanglish rewrite (all 980 rows)
- Source authorship: human (all 980 rows)
- Conversion status: all variants end in `pending_speaker_validation` — no independent speaker validation completed (0/980)

### Amazon A 2000 (restore/amazon_A_2000.csv + provenance crosswalk)

All 2,000 Amazon A rows verified against `source_provenance_private.csv`:
- 2,000/2,000 review_ids present in provenance
- 0 label mismatches between combined CSV and provenance original_label (__label1__→1, __label2__→0)
- 1,000 fake (label=1), 1,000 genuine (label=0)
- 30 categories × ~67 rows each in the 2,000-row audit subset
- All provenance fields: rights_status=unverified, label_evidence="repository label; annotation unknown", conversion_status=pending or legacy_not_certified_blind

### Restaurant C 108 (provenance crosswalk)

All 108 Restaurant C rows verified against `source_provenance_private.csv`:
- 108/108 review_ids present in provenance
- Label mapping: Real=0→1 (fake), Real=1→0 (genuine) — 55 fake, 53 genuine
- Reviewer 0 authored all 55 fake reviews (writer confound)
- conversion_status=legacy_not_certified_blind, rights_status=unverified

### Combined 3,088 (restore/kanglish_combined_3088.csv)

- All 3,088 records have non-empty kanglish_review, label, english_review, source_dataset, category, group_id
- 0 missing English reviews, 0 missing group_ids
- All Amazon A (2000) and Restaurant C (108) review_ids cross-reference to provenance
- All 980 GESIS review_ids verified against GESIS source file
- SHA-256 matches `MERGED_HASH` in `audit_inputs.py`

## Duplicate, near-duplicate and group leakage checks

Already completed by the veracity_research module (audit artifacts `dataset_audit.json`, `group_assignments.csv`, `near_duplicates.csv`):

| Check | Result |
|-------|--------|
| Exact normalized Kanglish duplicates | 0 |
| Conflicting exact duplicate groups | 0 |
| Near-duplicate candidates at cosine >= 0.85 | 0 |
| Leakage groups | 930 (50 pairs + 880 singletons) |
| Largest leakage group | 2 |
| Development/reserved source-ID overlap | 0 (enforced by loader) |
| Frozen-pilot/source-ID overlap | 100 (pilot fully contained in development) |
| AC provenance near_duplicate_candidates.csv | Empty (0 candidates) |
| AC provenance source_ambiguities.csv | 21 items flagged requires_review |

## Source revisions and SHA-256 hashes

### GESIS — human-ai-review-deception

| Field | Value |
|-------|-------|
| HF Dataset | gesis/human-ai-review-deception |
| HF Commit SHA | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| HF Last Modified | 2026-07-31T09:01:02.000Z |
| GitHub Repo | https://github.com/gesiscss/human-ai-review-deception |
| License | MIT (Copyright 2026 GESIS – Leibniz Institute for the Social Sciences) |
| Upstream file | reviews_extracted_features.csv (~40.6 MB) |
| Upstream file SHA-256 | NOT COMPUTED (40.6 MB file not downloaded; manual download required) |
| Local file | fake_review_detection/research_package/kanglish_fake_genuine_980.csv |
| Local SHA-256 | 0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F |
| Upstream schema | review_id, strategy, source, label, veracity_label, review, scores, predictions, + linguistic features (elfen) |
| Local→upstream matching | source_review_id ↔ review_id; english_review ↔ review; source_veracity ↔ veracity_label |
| Row matching status | INCOMPLETE — 40.6 MB upstream file exceeds available download limits; manual download required for row-by-row verification |
| 980 dev record verification | 0 label/veracity mismatches; source_review_ids 249-2080, all unique; 490 truthful/490 deceptive |

Recorded in full in `SOURCE_LICENSE_REGISTER.md` and institutional review package.

## Training eligibility decisions

| Source | Eligibility | Reason |
|--------|------------|--------|
| GESIS | BLOCKED | Rights verification unresolved — exact upstream revision, redistribution rights, and derivative-model rights not certified by the custodian |
| Amazon A | BLOCKED | No explicit dataset license identified; label-assignment methodology unconfirmed; provenance rights_status=unverified for all 2,000 rows |
| Restaurant C | EXPLORATORY ONLY | No explicit license; 108-row corpus with simulated deception; reviewer 0 authored all 55 fake reviews (writer confound); no training role |
| Dataset D | EXCLUDED | Per task instructions |
| STAR-IL | EXCLUDED | Per task instructions |
| Reserved GESIS 100 | LOCKED | Not opened, not hashed, not used for training or evaluation |

## Real-data training decision

**STOPPED before real-data training.** GESIS usage rights remain unresolved. Per task 9, no real-data training is permitted until the original GESIS dataset custodian certifies:
1. The exact upstream revision and source hash
2. Activity-specific determination for local fitting, translation derivatives, retention, and publication
3. Redistribution rights for the downloaded snapshot

Existing frozen baseline model and all prior results are preserved unchanged at `fake_review_detection/veracity_research/artifacts/`.

## Human actions required

1. Ask the project guide or institutional rights reviewer to record the exact GESIS upstream revision and terms, and an activity-specific rights determination
2. Obtain equivalent exact-source permissions for Amazon A and Restaurant C if either is to be used
3. Complete blinded Kannada-speaker validation (0/980 rows completed to date)
4. Assign a separate custodian for the reserved GESIS 100 holdout
5. Restore Git metadata and create `research/fake-genuine-detection` branch for module transfer
